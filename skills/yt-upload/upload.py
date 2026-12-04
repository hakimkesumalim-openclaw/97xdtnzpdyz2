#!/usr/bin/env python3
"""upload.py - upload video ke YouTube lewat YouTube Data API v3 resmi. Hanya library standar.

    python upload.py auth                          # login sekali, lewat browser
    python upload.py upload meta.json              # PRATINJAU saja, tidak mengirim apa pun
    python upload.py upload meta.json --confirm K  # upload sungguhan, K = kode dari pratinjau
    python upload.py logout                        # hapus token di laptop ini
"""
import argparse, base64, datetime, hashlib, json, os, secrets, sys, time
import urllib.error, urllib.parse, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

HOME = os.path.join(os.path.expanduser("~"), ".claude", "youtube")
CLIENT_FILE = os.path.join(HOME, "client_secret.json")
TOKEN_FILE = os.path.join(HOME, "token.json")
LOG_FILE = os.path.join(HOME, "uploads.json")

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos"
THUMB_URL = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"
SCOPE = "https://www.googleapis.com/auth/youtube.upload"

CHUNK = 8 * 1024 * 1024  # harus kelipatan 256 KB
RETRY_CODES = {500, 502, 503, 504}
MAX_RETRIES = 8
VIDEO_TYPES = {".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm",
               ".mkv": "video/x-matroska", ".avi": "video/x-msvideo"}
THUMB_TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}
KEYS = {"video", "title", "description", "tags", "categoryId", "privacy", "publishAt", "madeForKids",
        "syntheticMedia", "paidPromotion", "thumbnail", "notifySubscribers", "language"}


class Fail(Exception):
    pass


def request(method, url, headers=None, data=None, timeout=300):
    """Kembalikan (status, header huruf kecil, body). Status HTTP error tidak dilempar."""
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read()
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, e.read()


def read_json(path):
    with open(path, encoding="utf-8-sig") as fh:
        return json.load(fh)


def write_json(path, value):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as fh:
        json.dump(value, fh, indent=1, ensure_ascii=False)
    os.replace(tmp, path)


def reason(body):
    """Pesan error dari API, tanpa mencetak header atau token."""
    try:
        e = json.loads(body)["error"]
        if isinstance(e, str):
            return e
        errs = ", ".join(x.get("reason", "") for x in e.get("errors", []))
        return f"{e.get('message', '')} [{errs}]"
    except Exception:
        return body[:300].decode("utf-8", "replace")


# ---------------------------------------------------------------- login

def token_request(fields):
    status, _, body = request("POST", TOKEN_URL, {"Content-Type": "application/x-www-form-urlencoded"},
                           urllib.parse.urlencode(fields).encode())
    if status != 200:
        raise Fail(f"Google menolak permintaan token ({status}): {reason(body)}\n"
                   "Jalankan lagi: python upload.py auth")
    return json.loads(body)


def auth(client_file):
    if not os.path.exists(client_file):
        raise Fail(f"File OAuth client belum ada: {client_file}\nIkuti bagian 'Setup sekali' di SKILL.md.")
    c = read_json(client_file).get("installed")
    if not c:
        raise Fail("File itu bukan OAuth client tipe 'Desktop app'.")
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(24)
    result = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(self.path).query))
            ok = secrets.compare_digest(q.get("state", ""), state) and ("code" in q or "error" in q)
            if ok:
                result.update(q)
            self.send_response(200 if ok else 400)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(("Selesai. Tutup tab ini dan kembali ke Claude." if ok else
                              "Permintaan tidak dikenal.").encode())

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    server.timeout = 5
    redirect = f"http://127.0.0.1:{server.server_port}"
    url = AUTH_URL + "?" + urllib.parse.urlencode({
        "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code",
        "scope": SCOPE, "state": state, "code_challenge": challenge, "code_challenge_method": "S256",
        "access_type": "offline", "prompt": "consent select_account"})
    print("Browser akan terbuka. Login dan setujui sendiri di halaman Google.")
    print("Kalau tidak terbuka, buka link ini:\n" + url, flush=True)
    webbrowser.open(url)
    deadline = time.time() + 300
    while not result and time.time() < deadline:
        server.handle_request()
    server.server_close()
    if "code" not in result:
        raise Fail("Login gagal atau habis waktu: " + result.get("error", "tidak ada jawaban dalam 5 menit"))
    tok = token_request({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""),
                         "code": result["code"], "code_verifier": verifier,
                         "grant_type": "authorization_code", "redirect_uri": redirect})
    if "refresh_token" not in tok:
        raise Fail("Google tidak memberi refresh token.")
    write_json(TOKEN_FILE, {"client_id": c["client_id"], "client_secret": c.get("client_secret", ""),
                            "refresh_token": tok["refresh_token"]})
    print(f"Login berhasil. Token disimpan di {TOKEN_FILE} (jangan dibagikan).")



def access_token():
    if not os.path.exists(TOKEN_FILE):
        raise Fail("Belum login. Jalankan: python upload.py auth")
    t = read_json(TOKEN_FILE)
    return token_request({**t, "grant_type": "refresh_token"})["access_token"]


# ---------------------------------------------------------------- metadata

def load_meta(path):
    """Baca dan validasi meta.json. Path video/thumbnail relatif terhadap folder meta.json."""
    m = read_json(path)
    errors = []
    unknown = set(m) - KEYS
    if unknown:
        errors.append("field tidak dikenal: " + ", ".join(sorted(unknown)))
    base = os.path.dirname(os.path.abspath(path))

    def file_field(key, types):
        value = m.get(key)
        if not isinstance(value, str) or not value:
            errors.append(f"{key}: wajib diisi path file")
            return
        full = os.path.abspath(os.path.join(base, value))
        m[key] = full
        if not os.path.isfile(full):
            errors.append(f"{key}: file tidak ditemukan: {full}")
        elif os.path.splitext(full)[1].lower() not in types:
            errors.append(f"{key}: format harus {', '.join(types)}")
        elif os.path.getsize(full) == 0:
            errors.append(f"{key}: file kosong")

    file_field("video", VIDEO_TYPES)
    if m.get("thumbnail"):
        file_field("thumbnail", THUMB_TYPES)
        if os.path.isfile(m["thumbnail"]) and os.path.getsize(m["thumbnail"]) > 50 * 1024 * 1024:
            errors.append("thumbnail: maksimal 50 MB")

    title = m.get("title")
    if not isinstance(title, str) or not title.strip():
        errors.append("title: wajib diisi")
    elif len(title) > 100 or "<" in title or ">" in title:
        errors.append("title: maksimal 100 karakter, tanpa < atau >")
    desc = m.setdefault("description", "")
    if not isinstance(desc, str) or len(desc.encode()) > 5000 or "<" in desc or ">" in desc:
        errors.append("description: teks maksimal 5000 byte, tanpa < atau >")
    tags = m.setdefault("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
        errors.append("tags: harus daftar teks")
    elif sum(len(t) + (2 if " " in t else 0) for t in tags) + max(0, len(tags) - 1) > 500:
        errors.append("tags: total maksimal 500 karakter")
    m.setdefault("categoryId", "22")
    if not (isinstance(m["categoryId"], str) and m["categoryId"].isdigit()):
        errors.append('categoryId: teks angka, contoh "22"')

    m.setdefault("privacy", "private")
    if m["privacy"] not in ("private", "unlisted", "public"):
        errors.append("privacy: private, unlisted, atau public")
    for key in ("madeForKids", "syntheticMedia", "paidPromotion"):
        if not isinstance(m.get(key), bool):
            errors.append(f"{key}: wajib true atau false (tanyakan ke pemilik video, jangan ditebak)")
    m.setdefault("notifySubscribers", False)
    if not isinstance(m["notifySubscribers"], bool):
        errors.append("notifySubscribers: true atau false")

    if m.get("publishAt"):
        try:
            when = datetime.datetime.fromisoformat(m["publishAt"].replace("Z", "+00:00"))
            if when.tzinfo is None:
                errors.append("publishAt: sertakan zona waktu, contoh 2026-12-01T19:00:00+07:00")
            elif when <= datetime.datetime.now(datetime.timezone.utc):
                errors.append("publishAt: harus di masa depan")
        except (ValueError, AttributeError, TypeError):
            errors.append("publishAt: format ISO 8601, contoh 2026-12-01T19:00:00+07:00")
        if m["privacy"] != "private":
            errors.append('publishAt: hanya bisa dipakai kalau privacy "private"')
    if errors:
        raise Fail("meta.json belum valid:\n  - " + "\n  - ".join(errors))
    return m


def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def confirm_code(m, video_hash):
    """Berubah kalau metadata, isi video, atau isi thumbnail berubah."""
    seed = json.dumps(m, sort_keys=True) + video_hash
    if m.get("thumbnail"):
        seed += file_hash(m["thumbnail"])
    return hashlib.sha256(seed.encode()).hexdigest()[:10]


def preview(m):
    yn = lambda v: "ya" if v else "tidak"
    print("\n=== PRATINJAU UPLOAD ===")
    print(f"Video          : {m['video']} ({os.path.getsize(m['video']) / 1048576:.1f} MB)")
    print(f"Judul          : {m['title']}")
    print(f"Privasi        : {m['privacy'].upper()}")
    if m.get("publishAt"):
        print(f"Jadwal tayang  : {m['publishAt']} (otomatis jadi PUBLIC)")
    print(f"Untuk anak     : {yn(m['madeForKids'])}")
    print(f"Konten AI/ubah : {yn(m['syntheticMedia'])}")
    print(f"Promosi bayar  : {yn(m['paidPromotion'])}")
    print(f"Notif subscriber: {yn(m['notifySubscribers'])}")
    print(f"Kategori       : {m['categoryId']}")
    print(f"Bahasa         : {m.get('language') or '-'}")
    print(f"Thumbnail      : {m.get('thumbnail') or '-'}")
    print(f"Tags           : {', '.join(m['tags']) or '-'}")
    print("Deskripsi      :\n" + (m["description"] or "-"))


# ---------------------------------------------------------------- upload

def resource(m):
    snippet = {"title": m["title"], "description": m["description"], "tags": m["tags"],
               "categoryId": m["categoryId"]}
    if m.get("language"):
        snippet["defaultLanguage"] = snippet["defaultAudioLanguage"] = m["language"]
    status = {"privacyStatus": m["privacy"], "selfDeclaredMadeForKids": m["madeForKids"],
              "containsSyntheticMedia": m["syntheticMedia"]}
    if m.get("publishAt"):
        status["publishAt"] = m["publishAt"]
    return {"snippet": snippet, "status": status,
            "paidProductPlacementDetails": {"hasPaidProductPlacement": m["paidPromotion"]}}


def start_session(m, token):
    size = os.path.getsize(m["video"])
    query = urllib.parse.urlencode({"uploadType": "resumable", "part": "snippet,status,paidProductPlacementDetails",
                                    "notifySubscribers": str(m["notifySubscribers"]).lower()})
    status, headers, body = request("POST", f"{UPLOAD_URL}?{query}", {
        "Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8",
        "X-Upload-Content-Length": str(size),
        "X-Upload-Content-Type": VIDEO_TYPES[os.path.splitext(m["video"])[1].lower()],
    }, json.dumps(resource(m)).encode())
    if status != 200 or "location" not in headers:
        raise Fail(f"Gagal memulai upload ({status}): {reason(body)}")
    return headers["location"]


def next_offset(headers):
    rng = headers.get("range")
    return int(rng.rsplit("-", 1)[1]) + 1 if rng else 0


def send_video(path, session, token):
    size = os.path.getsize(path)
    ctype = VIDEO_TYPES[os.path.splitext(path)[1].lower()]
    offset, retries, ask, refreshed = 0, 0, False, False
    with open(path, "rb") as fh:
        while True:
            hdr = {"Authorization": f"Bearer {token}"}
            if ask:  # tanya server sudah menerima sampai mana
                data = b""
                hdr.update({"Content-Length": "0", "Content-Range": f"bytes */{size}"})
            else:
                fh.seek(offset)
                data = fh.read(CHUNK)
                hdr.update({"Content-Length": str(len(data)), "Content-Type": ctype,
                            "Content-Range": f"bytes {offset}-{offset + len(data) - 1}/{size}"})
            try:
                status, headers, body = request("PUT", session, hdr, data)
            except (urllib.error.URLError, OSError) as e:
                status, headers, body = 0, {}, str(e).encode()
            if status in (200, 201):
                return json.loads(body)
            if status == 308:
                new = next_offset(headers)
                if new > offset:
                    retries = 0
                elif not ask:
                    retries += 1
                offset, ask, refreshed = new, False, False
                if retries > MAX_RETRIES:
                    raise Fail("Upload tidak maju setelah berkali-kali dicoba.")
                print(f"  terkirim {offset / size * 100:.0f}%", flush=True)
            elif status == 401 and not refreshed:
                token, ask, refreshed = access_token(), True, True
            elif status == 0 or status in RETRY_CODES:
                retries += 1
                if retries > MAX_RETRIES:
                    raise Fail(f"Upload gagal setelah {MAX_RETRIES} percobaan ({status}).")
                wait = min(2 ** retries, 60)
                print(f"  gangguan ({status or 'jaringan'}), coba lagi dalam {wait} detik", flush=True)
                time.sleep(wait)
                ask = True
            else:
                raise Fail(f"Upload ditolak ({status}): {reason(body)}")


def set_thumbnail(video_id, path, token):
    with open(path, "rb") as fh:
        data = fh.read()
    return request("POST", f"{THUMB_URL}?{urllib.parse.urlencode({'videoId': video_id, 'uploadType': 'media'})}",
                {"Authorization": f"Bearer {token}",
                 "Content-Type": THUMB_TYPES[os.path.splitext(path)[1].lower()]}, data)


def upload(meta_path, confirm, allow_duplicate):
    m = load_meta(meta_path)
    video_hash = file_hash(m["video"])
    code = confirm_code(m, video_hash)
    log = read_json(LOG_FILE) if os.path.exists(LOG_FILE) else {}
    preview(m)
    old = log.get(video_hash)
    if old:
        note = (f"sudah pernah di-upload: https://youtu.be/{old['id']}" if old.get("id") else
                "pernah dicoba dan hasilnya tidak pasti. Cek YouTube Studio dulu")
        print(f"\nPERINGATAN: file video ini {note} ({old['time']}).")
    if not confirm:
        print(f"\nBelum ada yang dikirim. Kode konfirmasi: {code}")
        return
    if confirm != code:
        raise Fail("Kode konfirmasi tidak cocok. Metadata atau file berubah sejak pratinjau. Pratinjau ulang.")
    if old and not allow_duplicate:
        raise Fail("Dibatalkan supaya tidak dobel. Pakai --allow-duplicate hanya kalau pemilik memintanya.")

    token = access_token()
    session = start_session(m, token)
    stamp = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    log[video_hash] = {"title": m["title"], "time": stamp, "id": None}
    write_json(LOG_FILE, log)
    print("\nMengirim video...", flush=True)
    video = send_video(m["video"], session, token)
    vid = video["id"]
    log[video_hash]["id"] = vid
    write_json(LOG_FILE, log)

    actual = video.get("status", {}).get("privacyStatus", "tidak diketahui")
    print(f"\nUpload berhasil: https://youtu.be/{vid}")
    print(f"Studio         : https://studio.youtube.com/video/{vid}/edit")
    print(f"Privasi aktual : {actual}")
    if actual != m["privacy"]:
        print(f"PERINGATAN: diminta '{m['privacy']}' tapi YouTube melaporkan '{actual}'. Cek di Studio.")
    if m.get("thumbnail"):
        try:
            status, _, body = set_thumbnail(vid, m["thumbnail"], access_token())
            print("Thumbnail      : terpasang" if status == 200 else
                  f"Thumbnail      : GAGAL ({status}) {reason(body)}. Pasang manual di Studio.")
        except (urllib.error.URLError, OSError, Fail) as e:
            print(f"Thumbnail      : GAGAL ({e}). Pasang manual di Studio.")


def logout():
    if os.path.exists(TOKEN_FILE):
        os.remove(TOKEN_FILE)
    print("Token di laptop ini sudah dihapus. Untuk mencabut izin sepenuhnya, "
          "buka https://myaccount.google.com/permissions")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description="Upload video ke YouTube")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("auth").add_argument("--client", default=CLIENT_FILE)
    u = sub.add_parser("upload")
    u.add_argument("meta")
    u.add_argument("--confirm")
    u.add_argument("--allow-duplicate", action="store_true")
    sub.add_parser("logout")
    a = p.parse_args()
    try:
        if a.cmd == "auth":
            auth(a.client)
        elif a.cmd == "upload":
            upload(a.meta, a.confirm, a.allow_duplicate)
        else:
            logout()
    except (Fail, OSError, json.JSONDecodeError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

# Cari Skill

Situs statis berisi kumpulan skill Claude Code siap pakai (YouTube Agent Skill, 12 skill).

- `public/index.html` — halaman daftar skill, link raw + zip.
- `public/skills/<nama-skill>/` — file asli tiap skill (bisa di-fetch langsung oleh AI).
- `public/downloads/<nama-skill>.zip` — paket zip untuk dipasang manual ke `~/.claude/skills/`.

Deploy: situs statis murni, tidak perlu build step. Di Vercel, set **Output Directory** ke `public`
(sudah diatur lewat `vercel.json`).

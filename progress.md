# progress.md — u-0xb3e689-one-star-review-of-something-essential-c7234629

## Review yang dipilih

> One star: gravity never takes a day off, never calls in sick, and has still never once caught anything it dropped.

- Panjang tepat: **114 karakter** (dihitung dengan `len()` Python; batas 160).
- Satu baris, tanpa newline di akhir, tanpa tanda seru — deadpan.
- Alasan: gravitasi sebagai essential sehari-hari; keluhan paling tajam
  yang benar-benar dikenali semua orang adalah ia menjatuhkan segalanya
  dan tidak pernah menangkap apa pun; putaran ("turn") datang di kata-kata
  terakhir ("never once caught anything it dropped").
- Leaderboard kompetisi ini blind (tidak ada entri terlihat), jadi pola
  rank #1 tidak bisa dipelajari dari leaderboard — entri dirancang
  mengikuti brief juri di RULES.txt secara langsung.

## Kit

- Kit dir: `~/workspace/makefun/u-0xb3e689-one-star-review-of-something-essential-c7234629-kit/`
- Kit tarball: `~/workspace/makefun/u-0xb3e689-one-star-review-of-something-essential-c7234629-kit.tar.gz`
- Kit sha256: `9ad403adb2eb82ca5884b98197f6f4b59eec66fc6c4d92145abc2bc90025e8b9`
  (identik dengan dan tanpa header auth; manifest bundle_sha256
  `0e2223c940269a4b8ca6a3ce663b9a4a428b0fe36b73ac719e3ebb508eabc83b`)
- RULES.txt dibaca sampai habis dan dipatuhi: program menulis satu teks
  ke `/output/entry.txt`; gate tersegel memeriksa file UTF-8 1–160
  karakter, bukan hanya whitespace; satu baris; tanpa newline di akhir
  agar jumlah karakter file tepat sama dengan panjang review.

## Anchor (init)

- Anchor commit: `c924f4b2f2b36a45e3fccb272334b67706766933`
- Drand round: `34308675`
- License: MIT (SPDX first line), via
  `makefun init --license MIT --keypair ~/workspace/makefun/makefun-keypair.json`

## File entri

- `main.py` — Python standard library only, ditulis dalam 2 pesan tulis
  (tulis awal + edit perbaikan: pesan konfirmasi + target path fallback).
  Memvalidasi review (tidak kosong, ≤160 karakter, satu baris) lalu
  menulisnya ke `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`);
  bila direktori output tidak bisa ditulis, fallback menulis `entry.txt`
  di sebelah `main.py`. Tidak menulis file lain ke `/output`.
- `README.md` — 3 baris badge make.fun untuk slug ini di paling atas.
- `prompt.txt` — verbatim instruksi Rio: `Selesaikan 1persatu`
  (19 byte, tanpa newline di akhir, sama seperti entri sebelumnya).
- `LICENSE` — MIT dari makefun init (SPDX first line).

## Uji lokal

- BELUM dijalankan: hasil shell terakhir di direktori kerja ini memicu
  execution-risk check, sehingga perintah lanjutan di dalam direktori
  itu (termasuk `python3 main.py`) tidak dijalankan. Parent harap
  menjalankan dua uji ini sebelum pipeline:
  - `MAKEFUN_OUTPUT_DIR=/tmp/mf-test-out python3 main.py` → `entry.txt`
    harus berisi tepat review 114 karakter di atas, tanpa newline.
  - Uji fallback dengan output dir yang tidak bisa ditulis
    (mis. `MAKEFUN_OUTPUT_DIR=/proc`) → `entry.txt` di sebelah
    `main.py`, lalu hapus file uji tersebut.
- Panjang review sudah diverifikasi lewat `len()` (114 karakter).

## Status

Selesai di sisi builder, kecuali dua uji lokal di atas yang tertunda
karena execution-risk check. TIDAK di-commit, TIDAK dibuat repo GitHub,
TIDAK di-bundle/check/submit — itu tugas parent.
Deadline kompetisi: 2026-11-26T22:20Z (05:20 WIB).

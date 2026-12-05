# Kopdes Story

Game simulasi jenaka tentang manajer **Koperasi Desa Merah Putih** di Desa Sukamundur. Gaya pixel ala Kairosoft, loop harian ala *Papers, Please*.

Kamu melayani warga di meja kasir, menegakkan aturan kabupaten yang berganti tiap hari, menghadapi pungli, tengkulak, staf malas, dan Pak Kades, lalu membayar tagihan di malam hari. Bertahan sampai kontrak habis, atau kumpulkan cukup uang untuk #KaburAjaDulu.

## Isi repo

| Path | Isi |
| --- | --- |
| `CLAUDE.md` / `AGENTS.md` | Panduan handover untuk agent (alur kerja, arsitektur, konvensi) |
| `index.html` | Prototipe yang bisa dimainkan (satu file, HP portrait, layar sentuh), hari 1–10 |
| `mockup/` | Mockup UI layar siang (file `.dc.html` + `canvas.json` dari kanvas desain) |
| `docs/design.md` | Dokumen desain sesuai prototipe sekarang |
| `docs/story-events.md` | Story event, tamu pengenalan, dan jadwal 30 hari |
| `docs/characters.md` | Daftar karakter utama |
| `docs/prototype-scope.md` | Scope prototipe dan event hari 1–10 |
| `docs/feedback.md` | Tampungan feedback playtest dan backlog |
| `archive/` | Versi prototipe sebelumnya: versi percakapan dan versi busywork awal |

## Cara main

Buka `index.html` di browser HP (atau mode responsif di desktop, lebar sekitar 390 px). Tidak butuh build atau server.

- **Pagi:** grup WA warga, papan aturan, perkiraan pembeli dan tamu.
- **Siang:** pembeli datang, staf menyiapkan pesanan sesuai permintaan. Buka buku aturan dan ketuk aturan yang dilanggar, atau ubah jumlah dengan −/+. Tekan → untuk menyerahkan.
- **Malam:** laporan hari ini, buku kas, tagihan (listrik, kebersihan, gaji per pegawai, iuran ormas), dan satu kegiatan malam.

Tombol `debug` di area toko untuk skip hari dan mengubah kas atau meter.

## Dokumen desain

Lihat [`docs/design.md`](docs/design.md).

## Main online

Setelah GitHub Pages aktif: https://pascalchristian.github.io/kopdes-story/

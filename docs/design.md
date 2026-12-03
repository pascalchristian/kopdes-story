# Kopdes Story: dokumen desain

Status: mengikuti prototipe di `index.html` (hari 1–10). Versi lengkap 30 hari masih rencana.

## Premis

Kamu manajer Koperasi Desa Merah Putih di Desa Sukamundur, desa terpencil. Setiap hari kamu melayani antrean warga di meja kasir, menegakkan aturan kabupaten yang berganti tiap hari, lalu membayar tagihan di malam hari. Gaji manajer selalu "masih diproses".

- **Gaya:** pixel art ala Kairosoft, satire jenaka berbasis meme kopdes.
- **Loop:** sempit dan ditulis tangan per hari, ala *Papers, Please*.
- **Platform:** HP, portrait, layar sentuh.

## Meter

| Meter | Fungsi | Catatan |
| --- | --- | --- |
| Kas Kopdes | Untuk setoran ke Pak Kades | Ditulis singkat di HUD (misalnya "Rp 1,24 jt") |
| Kas Pribadi | Untuk kabur ke luar negeri | Tersembunyi di HUD; terbuka setelah Anton datang (hari 9) |
| Integritas | HP bar: habis = ending *Viral* | Naik saat menegakkan aturan, turun saat melanggar |
| Kepuasan | HP bar: habis = ending *Didemo Warga* | Naik saat warga senang, turun saat ditolak atau tagihan desa nunggak |

Hal lain (budi ke Kades, penolakan pungli, siapa yang pernah diberi gratis) dicatat sebagai story flag, bukan meter.

## Struktur hari

1. **Pagi (3 halaman):** grup WA warga, papan aturan hari ini, lalu "Sebelum buka" (perkiraan jumlah pembeli, kabar tamu, kondisi pegawai).
2. **Siang:** antrean pembeli dan tamu di meja kasir.
3. **Malam:** laporan hari ini, catatan harian, buku kas, tagihan, dan satu kegiatan malam.

## Siang

### Layar

Dari atas ke bawah, setiap informasi punya satu tempat tetap:

1. **HUD:** hari, Kas Kopdes, dua meter. Perubahan angka muncul sebentar di sebelah meternya.
2. **Toko:** pembeli pixel di tengah.
3. **Kotak dialog:** papan nama, ucapan pembeli (bisa di-scroll), dan pesanan.
4. **Counter:** barang yang sudah disiapkan, tombol buku aturan, dan tombol serahkan (→).
5. **Baris staf:** Minyak, Beras, Telur. Wajah staf, stok, dan tombol − angka +. Kalau staf tidak ada: tombol "Kerjakan sendiri".

### Alur per pembeli

1. Pembeli datang dan bicara. **Staf langsung menyiapkan barang sesuai permintaan pembeli**, termasuk jumlah yang melanggar aturan dan permintaan gratis.
2. Pemain menegakkan aturan dengan salah satu cara:
   - **Tunjuk aturan:** buka buku aturan, ketuk aturan yang dilanggar. Pembeli mengubah pesanannya (misalnya "Ya udah, 3 kilo aja") dan staf ikut menyesuaikan. Bisa diulang untuk beberapa aturan.
   - **Ubah jumlah sendiri** dengan tombol −/+. Tidak ada penalti selama hasilnya benar.
3. Tekan → untuk menyerahkan. Reaksi pembeli muncul di kotak dialog, counter diberi stempel (PAS, SESUAI ATURAN, MELANGGAR, DITOLAK), lalu pembeli berikutnya masuk.

Menunjuk aturan yang tidak relevan hanya membuat pembeli bingung. Nanti ada hari yang mewajibkan tunjuk aturan, tapi tidak di awal.

### Minta gratis atau kasbon

Sebagian pembeli (dan ormas) minta gratis atau "bayar nanti". Staf tetap menyiapkan barangnya. Pemain menunjuk "Wajib bayar di muka" atau "Dilarang memberi gratis", pembeli berkomentar ("Ah, pelit!") lalu pergi. Menyerahkan barangnya = pelanggaran.

### Penilaian

| Hasil | Integritas | Kepuasan |
| --- | --- | --- |
| Pas sesuai pesanan dan aturan | +2 | +2 |
| Membatasi sesuai aturan | +2 | 0 |
| Melebihi batas aturan | −6 | +5 |
| Memberi gratis | −6 | +8 |
| Menolak gratis atau kasbon | +3 | −4 |
| Memberi kurang dari hak | 0 | −1 s.d. −5 |

### Stasiun manual

Muncul sebagai lembar di area baris staf kalau staf tidak ada: tahan untuk menuang minyak, ketuk sendok beras, ketuk butir telur. Hanya di sini takaran bisa "dikurangi dikit". Sisanya ikut dijual kulakan malam hari. Kalau ketahuan, Integritas −8; kalau ketahuan saat Asep live TikTok, toko tutup lebih awal.

### Tamu

Tamu datang di antrean seperti pembeli, tanpa popup. Ucapannya di kotak dialog, pilihan jawabannya di bawahnya.

| Hari | Tamu |
| --- | --- |
| 3, 10 | Ormas minta barang gratis; menolak memicu iuran malam dan kunjungan berikutnya |
| 4, 8 | Tengkulak dari kota: beli berapa pun dengan harga 2×, pembeli sesudahnya bisa kehabisan |
| 5 | Pak Ujang, keponakan Kades |
| 6 | Pak RT mengeluh soal warga luar desa |
| 7 | Pak Kades menagih setoran |
| 9 | Anton, teman SMA di Jepang: membuka Kas Pribadi |
| Acak (hari 4+) | Petugas sidak: memeriksa listrik dan kebersihan |

### Toko tutup lebih awal

Ormas bikin ribut, takaran ketahuan saat Asep live, sidak menemukan dua pelanggaran, atau Kepuasan di bawah 25 di tengah hari. Sisa antrean hilang beserta pendapatannya.

## Pegawai

| Pegawai | Gabung | Pegang |
| --- | --- | --- |
| Mbak Rini | Hari 3 | Beras |
| Teh Imas | Hari 4 | Minyak |
| Pak Ujang | Hari 5 | Tidak ada. Skill: Hadir di Grup WA |
| Asep | Hari 10 | Telur |

Gaji tidak dibayar: 1 kali telat masuk, 2 kali bolos, 3 kali mundur (Asep bikin video viral). Pak Ujang tidak pernah masuk, tapi kalau tidak digaji dia mengadu ke Om Kades dan Kepuasan turun.

## Malam

- **Laporan hari ini:** setiap pelanggaran dan alasannya, plus jumlah pembeli yang dilayani pas.
- **Buku kas:** penjualan dan sisa stok yang dijual kulakan.
- **Tagihan:** listrik, kebersihan, gaji per pegawai, iuran keamanan ormas (opsional). Listrik atau kebersihan nunggak menurunkan Kepuasan dan gagal saat sidak.
- **Sisihkan dikit** (setelah hari 9): sebagian keuntungan masuk Kas Pribadi, Integritas −1.
- **Kegiatan malam:** tidur, kerja online (Kas Pribadi naik), atau silaturahmi ke Pak Kades. Dua malam tanpa tidur mengunci pilihan selain tidur.

## Ending

| Ending | Syarat |
| --- | --- |
| Kontrak selesai | Bertahan sampai hari terakhir |
| #KaburAjaDulu | Rencana: Anton, paspor, Kas Pribadi cukup |
| Viral | Integritas habis |
| Didemo Warga | Kepuasan habis |

## Rencana berikutnya

- Hari yang mewajibkan tunjuk aturan.
- Aturan yang butuh tanya jawab (voucher, umur, warga desa) dari versi percakapan di `archive/`.
- Tengkulak ikut dibatasi otomatis saat aturan batas per orang ditunjuk.
- Perluasan ke 30 hari dengan setoran mingguan dan inspektur hari 25.

# Kopdes Story: dokumen desain

Desain dan angka balancing yang diterapkan di prototipe `index.html` (hari 1–30). Jadwal dan alur cerita ada di [`story-events.md`](story-events.md), dialog di [`dialog.md`](dialog.md), karakter di [`characters.md`](characters.md).

## Premis

Kamu manajer Koperasi Desa Merah Putih di Desa Sukamundur, desa terpencil. Setiap hari kamu melayani antrean warga di meja, menegakkan aturan dari PT Agrinanas yang terus bertambah, lalu membayar tagihan di malam hari.

- **Gaya:** pixel art ala Kairosoft, satire jenaka berbasis meme kopdes.
- **Loop:** sempit dan ditulis tangan per hari, ala *Papers, Please*.
- **Platform:** HP, portrait (360×640), layar sentuh.

## Meter dan HUD

| Meter | Fungsi | Catatan |
| --- | --- | --- |
| Kas Kopdes | Uang toko, untuk setoran ke Pak Kades dan tagihan malam | Chip kuning ikon toko, selalu tampil |
| Kas Pribadi | Uang manajer (gaji, kerja online, hadiah, sogokan) | Chip biru ikon dompet, muncul saat Anton datang hari 5 bersama kartu penjelasan "dua kas" |
| Utang | Pinjol Mas Rendy | Chip merah muda ikon rantai, muncul setelah pinjam pertama bersama kartu penjelasan; tetap tampil "0" setelah lunas |
| Integritas | Bar biru. Habis = game over dipecat Agrinanas | Mulai 30. Naik saat patuh aturan, turun saat melanggar |
| Kepuasan | Bar kuning. Habis = game over didemo warga | Mulai 30. Naik saat warga dapat pesanannya, turun saat ditolak atau tagihan desa nunggak |

- Uang di tampilan ditulis "Rp 50rb" / "Rp 1,5jt": rb tanpa desimal dan dibulatkan ke atas, jt maksimal 3 desimal.
- Perubahan uang muncul sebagai gelembung di chip yang benar. Di kartu keputusan, efek uang memakai token ikon: [K] Kas Kopdes, [P] Kas Pribadi, [U] Utang.
- Kata **Integritas** di teks mana pun berwarna biru seperti bar-nya, **Kepuasan** disorot kuning.
- Hal lain (siapa yang pernah ditolong, penolakan ormas, sogokan) dicatat sebagai story flag, bukan meter.

## Prinsip: semua yang baru dikenalkan tamu

Tidak ada teks tutorial. Setiap mekanik, aturan, pegawai, barang baru, atau opsi malam dikenalkan oleh tamu atau grup WA, dengan alasan lucunya. Contoh: Petugas Agrinanas di hari 8 mengumumkan telur mulai dijual dan harganya masuk tab Harga.

### Yang belum dikenalkan tidak boleh kelihatan

- **Hari 1 tanpa layar pagi.** Game langsung mulai dari siang dengan dua tamu tutorial (Petugas Agrinanas, lalu Pak Kades).
- **Layar pagi:** bagian pegawai baru muncul setelah pegawai pertama (Mbak Rini, hari 2); telur baru muncul hari 8.
- **Siang:** baris Telur baru muncul hari 8. Tombol − + baru muncul di baris yang sudah ada pegawainya.
- **Buku harian:** ada sejak hari 1 (dikenalkan Pak Kades). Tab Catatan muncul setelah catatan pertama, tab Pegawai setelah pegawai pertama. Telur di tab Harga baru muncul hari 8 (dengan badge).
- **Malam:** baris gaji pegawai, Kantong Pribadi, Sisihkan dikit, transfer ke Anton, tutup selisih kas, dan opsi malam selain tidur muncul setelah dikenalkan.
- **HUD:** hari, Kas Kopdes, dan dua meter dari awal; Kas Pribadi dan Utang menyusul.

### Istilah

- Pakai "meja", bukan counter. Jangan pakai "stasiun"; sebut barangnya saja.
- Tombol baris barang tanpa pegawai cukup **"Siapkan"** (popup "Tuang minyak", "Timbang beras", "Ambil telur").
- Waktu selalu ditulis nomor hari ("hari 14"), tanpa nama hari atau tanggal.
- Dialog tidak membocorkan mekanik atau rumus (misalnya cara menghitung kiriman).
- Aturan, harga, kiriman, dan gaji datang dari PT Agrinanas. Jangan pakai kata "kabupaten".

## Struktur hari

1. **Pagi (2 halaman):**
   - Halaman 1: grup WA warga dan papan "Aturan dari PT Agrinanas". Aturan baru diberi tanda BARU.
   - Halaman 2, "Sebelum buka": stok kiriman (jumlah dan harga), kartu pagi (kabar dan akibat kemarin), perkiraan pembeli plus kabar tamu, dan status pegawai (Hadir, Izin, Bolos, Mundur, Grup WA). Kartu "Bayar pinjol" tampil tiap pagi selama berutang.
2. **Siang:** antrean pembeli dan tamu di meja. Paling banyak sekitar 8 pengunjung per hari. Tamu penting datang pertama: Petugas Agrinanas di hari gajian (5, 10, 15, 20, 25), Pak Kades di hari setoran (7, 14, 21, 28). Setoran diingatkan Pak Kades di grup WA sehari sebelumnya.
3. **Malam:** catatan harian, Buku Kas Kopdes, Kantong Pribadi, tagihan, dan satu kegiatan malam.
4. **Hari 30:** tanpa pagi, siang, atau tamu. Setelah malam hari 29 game langsung masuk evaluasi dan ending.

## Siang

### Layar

Dari atas ke bawah, setiap informasi punya satu tempat tetap:

1. **HUD:** hari, chip kas, dua meter.
2. **Toko:** pembeli pixel di tengah. Tanda LIVE saat Asep live.
3. **Kotak dialog:** papan nama, ucapan (maksimal 3 baris, sekitar 130 karakter per kalimat), dan pesanan.
4. **Meja:** barang yang sudah disiapkan, tombol buku harian (kuning), dan tombol serahkan (→).
5. **Baris barang:** Minyak, Beras, Telur. Wajah staf (atau ikon barang), stok, tombol − angka +. Tanpa pegawai: tombol "Siapkan".

Layout responsif: area toko menyusut lebih dulu (minimal 96 px). Target terkecil 360×560.

### Alur per pembeli

1. Pembeli datang dan bicara. **Staf langsung menyiapkan barang sesuai permintaan**, termasuk jumlah yang melanggar aturan dan permintaan gratis.
2. Pemain menegakkan aturan dengan salah satu cara:
   - **Tunjuk aturan:** buka buku harian, ketuk aturan yang dilanggar. Pembeli mengubah pesanannya dan staf ikut menyesuaikan.
   - **Tunjuk catatan:** misalnya catatan bayar duluan, atau catatan dari warga.
   - **Ubah jumlah sendiri** dengan tombol − +.
3. Tekan → untuk menyerahkan. Reaksi pembeli muncul di kotak dialog, meja diberi stempel, lalu pembeli berikutnya masuk.

### Penilaian dua dimensi

Semua transaksi di meja (pembeli, kasbon, ormas, tengkulak, klaim sudah bayar) dinilai dengan dua pertanyaan yang sama.

- **Integritas (ada aturan dilanggar?):** melanggar −2 (sekali per kunjungan, −4 saat Asep live); menolak permintaan yang melanggar (DITOLAK biru: penipu/kasbon, tengkulak, pedagang, klaim palsu, minta lewat batas) +1; lainnya 0 (PAS, DIBATASI, KURANG, permintaan sah ditolak).
- **Pelanggaran:** lewat kuota per orang per hari, memberi lebih dari pesanan (aturan "Kasih sesuai pesanan", hari 1+), memberi tanpa bayar mulai hari 3, menjual ke pembeli yang mau menjual lagi mulai hari 12 (termasuk tengkulak).
- **Kepuasan (sesuai permintaan?):** dapat semua +1; dapat sebagian −1, kecuali dibatasi tepat sesuai aturan 0; tidak dapat apa-apa atau pergi karena kelamaan −2, kecuali permintaannya melanggar (DITOLAK biru: minta gratis, tengkulak, pengepul, minta lewat batas) −1.
- **Stempel satu kata** (angka detail di gelembung): PAS hijau, KURANG oranye, DITOLAK merah (permintaan sah tidak dikasih), DITOLAK biru (permintaan melanggar ditolak semua), DIBATASI biru (bagian yang melanggar ditolak), MELANGGAR merah.
- **Ormas:** memberi semua stok yang ada walau kurang dari permintaan dihitung penuh.
- **Akibat cerita terpisah dari penilaian meja:** ormas (ancaman, palak, game over), WA tengkulak borongan (Kepuasan −4), Mbah Inah ditolak (Kepuasan −8 besoknya), Pak Bondan ingkar janji, Bu Sumi bayar utang (Kepuasan +3).
- **Di luar sistem ini:** amplop Pak Bondan, setoran, sisihkan dikit, silaturahmi, tagihan malam.

### Minta gratis atau kasbon

Kasbon = minta gratis dengan alasan. Petugas Agrinanas di hari 3: "Kasbon itu cuma alasan minta gratis, Pak. Nggak bakal dibayar." Yang benar-benar membayar hanya Bu Sumi (event cerita), jadi catatan utang hanya ada untuk dia. Warga biasa yang dikasih keceplosan tidak akan bayar (Bu Yati: "Saya bayar besok-besok ya. Kalau inget.").

### Aturan bertahap

Aturan tidak pernah berubah diam-diam: progresnya berupa aturan baru, selalu dikenalkan tamu, dan tampil dengan tanda BARU di papan dan tab Aturan.

| Hari | Dikenalkan oleh | Aturan |
| --- | --- | --- |
| 1 | Pak Kades | Kasih sesuai pesanan |
| 3 | Petugas Agrinanas | Wajib bayar kontan |
| 4 | Pak Kades | Beras maks 5 kg/orang/hari |
| 6 | Pak Kades | Minyak maks 2 L/orang/hari |
| 12 | Pak Kades | Dilarang beli untuk dijual lagi |
| 18 | Petugas Agrinanas | Lansia: minyak maks 3 L/orang/hari (daftar lansia di tab Catatan) |

"Per hari" supaya jelas pesanan bayar duluan untuk besok tidak dihitung hari ini.

### Buku harian

Tombol kuning di meja membuka **Buku harian**. Tinggi tetap (440 px) dan bisa di-scroll; tab tidak pindah posisi dan tidak hilang lagi.

| Tab | Isi | Muncul |
| --- | --- | --- |
| **Aturan** | Aturan hari ini, bisa **ditunjuk** ke pembeli | Hari 1 |
| **Harga** | Harga barang. Telur baru muncul hari 8 | Bersama buku |
| **Catatan** | Otomatis dari obrolan penting: utang, bayar duluan, janji sogokan, daftar lansia, omongan warga. Bisa ditunjuk | Setelah catatan pertama |
| **Pegawai** | Status pegawai dan gaji yang tertunggak | Setelah pegawai pertama |

- Kalau ada yang baru, tombol kuning dan tab terkait diberi badge sampai dibuka.
- Melayani klaim yang ada di catatan = tidak melanggar. Memberi ke klaim tanpa catatan = pelanggaran biasa.

### Menyiapkan barang tanpa pegawai

Popup dari bawah; waktu sabar pembeli berhenti selama popup terbuka. Tahan untuk menuang minyak, ketuk sendok beras, ketuk butir telur. Tidak ada mekanik mengurangi takaran diam-diam.

### Tamu

Tamu datang di antrean seperti pembeli, dengan papan nama biru berlabel "tamu".

- **Tamu ngobrol:** ucapan dibagi beberapa halaman (1/3, 2/3, ...), lalu tamu pergi.
- **Tamu keputusan:** di halaman terakhir tombol → berubah biru dan membuka kartu keputusan. Balasan setelah kartu bisa beberapa kalimat dan diketuk satu per satu.

### Asep live

Mulai hari 11, selama Asep hadir (tidak bolos atau mundur), toko menampilkan tanda LIVE dan pelanggaran di meja dihukum 2×. Rekamannya juga bisa menyelamatkan pemain dari ormas.

### Pembeli pergi

Waktu sabar berhenti saat popup Siapkan atau buku harian terbuka. Kalau habis, muncul kartu "X pergi" (Kepuasan −2, barang di meja kembali ke stok).

### Rak telur dan telur retak

Telur pakai satu inventori seperti minyak dan beras. Rak 10 lubang hanya visual: menampilkan telur sebanyak stok (maksimal 10). Tiap pembeli, 0–2 lubang diisi telur retak berlabel RETAK sebagai hiasan: tidak bisa diketuk, tidak dihitung stok, tanpa efek. Telur retak boleh disebut di flavour text.

## Gaji manajer

Tiap 5 hari (hari 5, 10, 15, 20, 25) Petugas Agrinanas me-review 5 hari terakhir lalu membayar gaji ke Kas Pribadi.

- **Kriteria:** (1) tidak ada pelanggaran, (2) listrik dan kebersihan lunas, (3) semua pegawai digaji, (4) setoran lancar (hanya dinilai hari 10, 15, 25).
- **Hasil:** semua beres → Rp 400rb + bonus Rp 150rb; satu tidak beres → Rp 400rb; dua atau lebih → Rp 400rb − Rp 100rb.
- **Hari 25:** gaji ditahan, dirapel di evaluasi hari 30. Petugas memperingatkan audit pembukuan dan menyarankan menutup selisih kas.

## Pegawai

| Pegawai | Gabung | Pegang |
| --- | --- | --- |
| Mbak Rini | Hari 2 | Beras |
| Teh Imas | Hari 4 | Minyak |
| Pak Ujang | Hari 7 | Tidak ada. Skill: hadir di grup WA |
| Asep | Hari 10 | Telur |

- Digaji tiap malam dari Kas Kopdes (Rp 30rb; Pak Ujang Rp 40rb kalau gajinya dinaikkan hari 22).
- Tidak digaji 1× dan 2× → bolos, 3× → mundur. Pak Ujang tidak pernah masuk dan tidak pernah mundur, tapi kalau tidak digaji dia mengadu ke Om Kades (Kepuasan −4).
- Pegawai izin (Mbak Rini hari 10, Teh Imas hari 16–17) tidak digaji dan tidak dihitung tunggakan.
- Tamu dan pesan WA pegawai yang bolos atau sudah mundur tidak muncul.

## Dua kas

- **Malam:** **Buku Kas Kopdes** (kas pagi, penjualan, setoran atau pengeluaran siang lain seperti "Biaya keamanan", tagihan, sisihkan dikit, tutup selisih kas, sisa kas) dan **Kantong Pribadi** (gaji, kerja online, hadiah, palakan, pinjol, transfer ke Anton).
- **Sisihkan dikit** (dikenalkan Anton hari 8): Rp 50rb dari Kas Kopdes ke Kas Pribadi, Integritas −5, pagi berikutnya ada kartu "hati nurani". Menambah selisih kas.
- **Selisih kas** dan **tutup selisih**: lihat [`story-events.md`](story-events.md).

## Malam

- **Catatan harian:** kalimat statistik (melanggar, ditolak, kurang, dibatasi) plus satu kalimat penutup; hari 16–29 punya kalimat penutup khusus.
- **Tagihan:** listrik, kebersihan, gaji per pegawai. Listrik atau kebersihan nunggak menurunkan Kepuasan tiap pagi dan dihitung gagal saat gajian.
- **Sisa stok** dikembalikan ke gudang Agrinanas, jadi tawaran tengkulak menggoda.
- **Kegiatan malam:**

| Opsi | Dibuka oleh | Efek |
| --- | --- | --- |
| Tidur cepat | Selalu ada | Tidak ada efek |
| Kerja online | Mas Gilang (hari 6) | Kas Pribadi +Rp 60rb, besok malam harus tidur |
| Silaturahmi ke Pak Kades | Pak Kades (hari 6) | Integritas +2, Kepuasan +2, besok malam harus tidur |
| Berangkat sama Anton | Transfer ke Anton (malam 27–29) | Ending Myanmar |

- **Capek:** kegiatan selain tidur membuat malam berikutnya hanya bisa tidur. Menyiapkan barang sendiri karena pegawai bolos atau mundur juga membuat capek malam itu.

## Ending

### Game over di tengah jalan

| Ending | Syarat |
| --- | --- |
| Dipecat Agrinanas | Integritas 0 |
| Didemo warga, dipecat | Kepuasan 0 |
| Dikeroyok ormas (pagi hari 28) | Menolak ormas 3 kali (kunjungan 2–4, terakhir hari 27), kecuali ketiganya direkam Asep live |
| Dijemput debt collector | Menolak bayar pinjol hari 28 |

### Evaluasi hari 30 dan ending Myanmar

Lihat bagian Ending di [`story-events.md`](story-events.md): bertahan (Papua / Teladan / Aman) dan berangkat bersama Anton (diselamatkan warga / KBRI / disekap), plus epilog bersama.

## Font angka

Font pixel (Pixelify Sans) dipakai untuk judul dan label, tapi angkanya kurang terbaca (2 mirip 8). Semua angka 0–9 di teks berfont pixel otomatis memakai Baloo 2 lewat font gabungan `PxDigits` (unicode-range khusus angka).

## Angka balancing

- Kas Kopdes awal Rp 100rb. Setoran Rp 650rb / 700rb / 750rb / 800rb (hari 7, 14, 21, 28).
- Gaji manajer Rp 400rb tiap 5 hari; bonus Rp 150rb, potongan Rp 100rb.
- Integritas dan Kepuasan mulai 30.

| Pilihan | Integritas | Kepuasan |
| --- | --- | --- |
| Transaksi di meja | melanggar −2 (−4 live) / DITOLAK biru +1 / lainnya 0 | semua +1 / sebagian −1 / dibatasi aturan 0 / DITOLAK biru −1 / tidak dapat −2 |
| Amplop Pak Bondan: terima / tolak | −4 (−8 live) / +1 | — |
| Pinjamkan Rp 200rb ke Teh Imas (hari 15) | +5 | — |
| Sisihkan dikit (per malam) | −5 | — |
| Silaturahmi (malam) | +2 | +2 |
| Setor penuh / sebisanya (kas kurang, semua kas) / tolak | +3 / −15 / −30 | — |
| Listrik / kebersihan nunggak (per pagi) | — | −3 / −3 |
| Pembeli pergi karena kelamaan | — | −2 |
| Teror WA pinjol (per pagi) | — | −2 |
| Urunan atap Rp 1jt / 500rb / 150rb | — | +50 / +20 / +5 |

- WA Pak Kades soal Kepuasan muncul kalau Kepuasan di bawah 20.
- **Kiriman harian** (dipotong kuota, termasuk telur):
  - Hari 1–2: semua permintaan termasuk gratis × 1,25 + 1.
  - Hari 3–5: pesanan pembeli yang bayar × 1,25 + 1.
  - Hari 6–15: pesanan pembeli yang bayar × 1,1 + 1 (Pak Kades hari 6: minyak langka).
  - Hari 16+: pesanan pembeli yang bayar × 1 + 1 (Pak Kades hari 16: kiriman dikurangi).
  - Ormas dan tengkulak tidak pernah dihitung, jadi memberi mereka mengambil jatah pembeli lain.

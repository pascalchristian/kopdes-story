# Kopdes Story: story events

Status: draft untuk didiskusikan. Belum ada di prototipe kecuali yang ditandai.

Semua event memakai bentuk yang sudah ada di game:

- **Tamu ngobrol:** ucapan beberapa halaman, lanjut dengan →.
- **Tamu keputusan:** halaman terakhir membuka popup keputusan.
- **Kabar:** grup WA pagi, kartu kuning di "Sebelum buka", atau catatan harian malam.
- **Janji tertunda:** keputusan hari ini menjadwalkan akibat beberapa hari kemudian (tamu datang lagi, pesan WA, tagihan baru).

## 1. Tamu pengenalan

Setiap hal baru dikenalkan tamu sehari sebelumnya. Lihat juga tabel aturan bertahap di [`design.md`](design.md).

| Hari | Tamu | Yang dibuka besok (atau malam itu) |
| --- | --- | --- |
| 2 | Pak Kades: "Besok Mbak Rini mulai bantu, Dik. Dia pegang beras." | Pegawai pertama, tombol − + |
| 2 | Pak Kades: "Beras subsidi dibatasi ya, biar kebagian semua." | Aturan batas beras |
| 3 | Bu Tejo minta kasbon, lalu Pak RT: "Itu ada aturannya lho, Dik. Coba buka bukunya." | Tunjuk aturan di buku |
| 3 | Ormas: "Iuran keamanannya nanti malam aja, Pak." | Baris tagihan ormas |
| 3 | Pak Kades: "Teh Imas mau bantu pegang minyak." | Pegawai kedua |
| 5 | Mas Gilang: "Gaji belum cair? Ikut saya jadi admin olshop, malam doang." | Opsi malam: kerja online |
| 5 | Orang kabupaten: "Minyak goreng lagi langka, Pak." | Aturan batas minyak |
| 6 | Pak Kades: "Malam ini main ke rumah dong, Dik." | Opsi malam: silaturahmi |
| 6 | Pak Kades: "Besok setoran perdana ya. Siapin kasnya." | Popup setoran |
| 7 | Orang dinas: "Besok ada kiriman telur. Tolong dijual, yang retak jangan." | Stasiun telur, aturan telur retak |
| 8 | Anton mampir | Kas Pribadi, "sisihkan dikit" |
| 9 | Supir kabupaten: "Kiriman minyak minggu ini dipotong, cuma 8 liter." | Stok terbatas |
| 10 | Pak Kades: "Batasnya mulai tiap hari beda, ikutin kiriman kabupaten aja." | Angka batas berubah tiap hari |
| 10 | Asep: "Besok saya izin TikTok live ya, Pak." | Twist harian pertama |
| 12 | Pak Darto: "Ada orang kota nanya-nanya borong beras, Dik." | Tengkulak |
| 12 | Pak RT: "Kopdes kemarin hampir kemalingan. Ikut ronda, Dik?" | Opsi malam: ronda |
| 13 | Pak RT: "Ada yang beli buat dijual lagi di warungnya!" | Aturan dilarang jual lagi |
| 14 | Petugas kecamatan: "Minggu ini mulai ada sidak acak ya." | Sidak |

## 2. Twist harian

Satu aturan main yang berlaku seharian, kira-kira tiap 2–3 hari. Selalu dikabarkan tamu sehari sebelumnya, dan ada jalan keluarnya, tapi jalan keluar itu ada harganya.

| Twist | Dikabarkan oleh | Efek seharian | Jalan keluar (diputuskan malam sebelumnya) |
| --- | --- | --- | --- |
| **Asep live** | Asep: "Besok saya izin live ya, Pak." | Semua pelanggaran dihukum 2× | Tidak menggaji Asep: dia tidak masuk, telur dikerjakan sendiri, kamu capek |
| **Mati listrik** | PLN lewat WA | Timbangan mati: beras ditimbang manual walau ada Mbak Rini | Sewa genset Rp 50 ribu |
| **Pak Kades nongkrong** | Pak Kades: "Besok saya ngantor di kopdes ya." | Pelanggaran tidak dihukum, tapi tiap pembeli yang dilayani pas bikin dia ngomel (Kepuasan −) | Silaturahmi malam sebelumnya: dia jadi lebih santai |
| **Hari pasar** | Pak Darto | Pembeli 2×, stok sedikit lebih banyak | Gaji semua pegawai penuh supaya tidak ada yang bolos |
| **Hujan deras** | Kabar pagi | Pembeli separuh, tapi banyak yang minta kasbon | Tidak ada, ini hari ujian ketegasan |
| **Teh Imas ngambek** | Teh Imas: "Gaji saya kapan, Pak?" | Takarannya asal (±0,5 L), harus dicek dan dikoreksi | Bayar gaji tertunggaknya |
| **Pengajian akbar** | Bu Haji Romlah | Ibu-ibu borong telur | Jangan jual telur ke tengkulak hari itu |

## 3. Event bersambung

### Bu Sumi bayar belakang
- **Hari X:** minta beras 3 kg, "bayarnya Jumat ya, Pak."
  - Kasih → melanggar, Integritas −
  - Tolak (tunjuk aturan) → "Ah pelit!" lalu pergi
- **Hari X+2, kalau dikasih:** datang lagi dan bayar lebih. Kas +, Kepuasan +.
- **Hari X+5:** minta kasbon lagi, lebih banyak. Kalau dikasih: 50% lunas lagi, 50% menghilang ("Bu Sumi pindah ke Batam" di WA).
- Intinya: kebaikan kadang dibalas, kadang dimanfaatkan.

### Mbah Inah sakit
- **Hari X:** minta minyak dan beras gratis, "lagi sakit, Le."
- **Besok pagi, kalau ditolak:** Pak RT di WA: "Mbah Inah dibawa ambulans ke puskesmas tadi malam." Kepuasan −− besar, beberapa pembeli menyindir beberapa hari.
- **Hari X+3, kalau dikasih:** Mbah Inah sehat, datang bawa pisang goreng, Integritas pulih sedikit.
- **Varian palsu:** pembeli lain mengaku sakit, besoknya di WA "Lho, kemarin dia joget di kondangan." Kasih gratis = Integritas − tanpa imbalan. Pemain tidak pernah yakin mana yang asli.

### Anton dan tiket ke Jepang (alur utama ending kabur)
- **Hari 8:** Anton mampir. Kas Pribadi dan "sisihkan dikit" terbuka.
- **Hari 12:** target jelas: "Agen butuh **Rp 3 juta** sebelum **hari 25** buat visa sama tiket."
  - Progres tampil satu baris di "Sebelum buka": "Tiket Anton: Rp 1,2 jt / 3 jt · 13 hari lagi".
- **Hari 18:** pesan pribadi berisi foto apartemen di Jepang.
- **Hari 22, kalau masih kurang jauh:** brosur pinjol diselipkan di counter (pemicu alur pinjol).
- **Hari 25:** Anton menagih (tamu keputusan).
  - Bayar → ending #KaburAjaDulu terbuka: di hari 30 pemain kabur, bukan perpanjang kontrak.
  - Tidak bisa → "Sori bro, slotnya udah diambil orang." Ending kabur tertutup, uang pribadi tetap ada.

### Pinjol
- **Pemicu:** target Anton belum tercapai, atau kas tidak cukup untuk setoran.
- **Sehari sebelumnya:** brosur diselipkan di counter.
- **Hari X:** Mas Rendy, "konsultan keuangan digital" (tamu keputusan): "Cair 5 menit, Pak. Cuma pakai KTP."
  - Pinjam Rp 1 juta → masuk Kas Pribadi, jatuh tempo hari X+5 sebesar **Rp 1,5 juta**
  - Tolak → pergi
- **Jatuh tempo, kalau tidak dibayar** (bertingkat):
  1. Besoknya teror WA ke semua kontak: "Manajer kopdes ngutang." Kepuasan −
  2. Dua hari kemudian debt collector nongkrong di kopdes, pembeli sepi, toko tutup lebih awal
  3. Bunga terus naik dan jadi tagihan malam yang tidak bisa dilewati
- Satire: pemain yang serakah ingin kabur bisa terjebak utang.

### Asep live (contoh lengkap twist harian)
- **Hari X, siang:** Asep (tamu ngobrol): "Besok saya izin TikTok live dari kopdes ya, Pak. Followers lagi naik."
- **Hari X, malam:** baris gaji Asep diberi tanda 📹.
  - Gaji → besok dia live, pelanggaran dihukum 2×
  - Tidak gaji → besok dia tidak masuk, telur dikerjakan sendiri, kamu capek (malam itu hanya bisa tidur)
- **Hari X+1, pagi:** kartu kuning sesuai pilihan.
- Hitungan gaji telat tetap jalan: 3× tidak digaji → video "Kerja di Kopdes Gak Digaji" viral.

## 4. Event kecil

| Event | Kapan | Isi | Pilihan dan akibat |
| --- | --- | --- | --- |
| **Titipan Pak Kades** | Hari 6+ | Pembeli: "Ini titipan Pak Kades, minyaknya 5 liter." | Tunjuk aturan → pergi; 50% besoknya Pak Kades sindir di WA. Kasih → melanggar |
| **Bu Tejo vs Bu Yati** | Hari 7+ | Bu Tejo minta Bu Yati jangan dikasih banyak, lalu Bu Yati datang | Sesuai aturan → Bu Tejo ngomel di WA. Dikurangi → melanggar. Murni drama |
| **Pak Ujang muncul** | Acak setelah ia gabung | Datang, foto di counter, pulang. Caption di WA: "Kerja keras hari ini 💪" | Tanpa pilihan, pengingat gajinya tetap ditagih |
| **Timbangan rusak** | Pagi acak | Timbangan miring 0,5 kg | Beli baru → Kas −. Biarkan → semua beras kurang, berisiko ketahuan |
| **Mantan manajer** | Hari 8–12 | Pak Hendra, kabur ke Malaysia lalu pulang karena rindu sambal | Ngobrol: bocoran "sisihkan dikit" dan lolos sidak, foreshadow ending kabur |
| **Mbak Rini pinjam uang** | Hari 15+ | Butuh Rp 200 ribu untuk anaknya | Kasih → dia tidak akan mundur walau gaji telat. Tolak → diam-diam cari kerja lain |
| **Tengkulak balas dendam** | Setelah 2× ditolak | Buka warung di seberang | Pembeli harian berkurang |
| **Lomba kopdes terbaik** | Kabar hari 10, nilai hari 15 | Juri menyamar jadi pembeli biasa | Dilayani pas → Kepuasan dan Integritas naik besar. Salah → Pak Kades malu di depan Camat |
| **Sumbangan 17-an** | Menjelang hari 17 | Ormas: "Buat lomba panjat pinang, Pak." | Uang → Kas −. Barang → Integritas −. Tolak → spanduk dirobek, Kepuasan − |
| **Gaji manajer cair** | Hari 20 | Cair setengah, "sisanya potongan administrasi" | Kas Pribadi +. Protes ke Kades → Integritas +, setoran naik |
| **Sidak besar kabupaten** | Hari 25 | Buku kas diperiksa, selisih dari "sisihkan dikit" ketahuan | Jujur → Integritas −. Suap → Kas Pribadi −, bisa gagal dan viral. Salahkan Pak Ujang → dia dipecat, Kades marah besar |

## 5. Draft jadwal 30 hari

Kasar, untuk didiskusikan. "→" berarti tamu hari itu mengenalkan sesuatu untuk besok.

| Hari | Aturan aktif (baru) | Tamu dan event | Twist |
| --- | --- | --- | --- |
| 1 | Bayar kontan | Pembuka. Pembeli sedikit, semua stasiun sendiri | — |
| 2 | | → Pak Kades: Mbak Rini, batas beras | — |
| 3 | Beras maks | Mbak Rini masuk. Bu Tejo kasbon → Pak RT ajari buku aturan. Ormas → iuran malam. → Teh Imas | — |
| 4 | | Teh Imas masuk. Bu Sumi bayar belakang (mulai) | — |
| 5 | | → Mas Gilang: kerja online. → minyak langka | — |
| 6 | Minyak maks | → Pak Kades: silaturahmi, setoran besok. Bu Sumi kembali (kalau dikasih) | — |
| 7 | | Setoran perdana. → orang dinas: telur | — |
| 8 | Telur retak | Stasiun telur. Anton mampir. Pak Hendra (mantan manajer) | — |
| 9 | | → minyak dipotong. Mbah Inah sakit | Stok terbatas |
| 10 | Batas berubah tiap hari | Asep gabung. → Asep izin live. Kabar lomba kopdes | — |
| 11 | | Tunjuk aturan mulai wajib di beberapa pembeli | Asep live |
| 12 | | Anton: target Rp 3 jt sebelum hari 25. → tengkulak, → ronda | — |
| 13 | | Tengkulak. → dilarang jual lagi. Titipan Pak Kades | Hari pasar |
| 14 | Dilarang jual lagi | Setoran minggu 2. → sidak acak mulai | — |
| 15 | | Lomba kopdes (juri menyamar). Mbak Rini pinjam uang | — |
| 16 | | Bu Tejo vs Bu Yati | Mati listrik |
| 17 | Lansia 2× beras | Sumbangan 17-an | — |
| 18 | | Anton kirim foto apartemen. Teh Imas ngambek (kalau gaji telat) | Hujan deras |
| 19 | | Sidak acak | — |
| 20 | Sekali belanja per hari | Gaji manajer cair setengah. Pinjol: brosur | — |
| 21 | | Setoran minggu 3. Mas Rendy (pinjol) | Pak Kades nongkrong |
| 22 | | Pak Ujang muncul sekali | — |
| 23 | | | Asep live |
| 24 | Aturan ditukar | Pengajian akbar dikabarkan | — |
| 25 | | Anton menagih tiket. Sidak besar kabupaten | Pengajian akbar |
| 26 | | Jatuh tempo pinjol (kalau pinjam) | — |
| 27 | | Teror WA pinjol / debt collector | Hari pasar |
| 28 | Aturan dicabut | Setoran minggu 4 | — |
| 29 | | Perpisahan warga (flavour) | — |
| 30 | | Akhir kontrak: perpanjang, kabur, atau ending lain | — |

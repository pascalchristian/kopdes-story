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
| 3 | Pak Kades: "Teh Imas mau bantu pegang minyak." | Pegawai kedua |
| 3 | Anton mampir: target Rp 3 jt sebelum hari 25 | Kas Pribadi dan target tiket |
| 4 | Pak Kades: "Besok inspektur datang sekalian gajian." | Inspektur dan gaji manajer |
| 5 | Mas Gilang: "Gaji belum cair? Ikut saya jadi admin olshop, malam doang." | Opsi malam: kerja online |
| 5 | Orang kabupaten: "Minyak goreng lagi langka, Pak." | Aturan batas minyak |
| 6 | Pak Kades: "Malam ini main ke rumah dong, Dik." | Opsi malam: silaturahmi |
| 6 | Ormas minta beras gratis, lalu: "Uang keamanannya nanti malam aja, Pak." | Uang keamanan; kalau tidak bayar, dipalak di jalan pulang |
| 6 | Pak Kades: "Besok setoran perdana ya. Siapin kasnya." | Popup setoran |
| 7 | Orang dinas: "Besok ada kiriman telur. Tolong dijual, yang retak jangan." | Stasiun telur, aturan telur retak |
| 9 | Supir kabupaten: "Kiriman minyak minggu ini dipotong, cuma 8 liter." | Stok terbatas |
| 10 | Pak Kades: "Batasnya mulai tiap hari beda, ikutin kiriman kabupaten aja." | Angka batas berubah tiap hari |
| 10 | Asep: "Besok saya izin TikTok live ya, Pak." | Twist harian pertama |
| 12 | Pak Darto: "Ada orang kota nanya-nanya borong beras, Dik." | Tengkulak |
| 12 | Pak RT: "Kopdes kemarin hampir kemalingan. Ikut ronda, Dik?" | Opsi malam: ronda |
| 13 | Pak RT: "Ada yang beli buat dijual lagi di warungnya!" | Aturan dilarang jual lagi |
| 7 | Anton (WA pribadi, hari 8): "Kas kopdes kan banyak, ambil dikit nggak ada yang ngitung." | "Sisihkan dikit" |
| 17 | Mas Rendy menyelipkan brosur pinjol | Pinjol |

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

Anton datang **sebelum gaji pertama**, supaya Kas Pribadi langsung punya tujuan.

| Hari | Yang terjadi |
| --- | --- |
| 3 | Anton mampir (tamu ngobrol): "Gw 3 tahun di Jepang. Kumpulin **Rp 3 juta** sebelum **hari 25**, gw urusin visa sama tiket." Kas Pribadi muncul dengan target dan hitung mundur |
| 5 | Gaji pertama masuk ke Kas Pribadi. Progres tampil di "Sebelum buka": "Tiket Anton: Rp 600 rb / 3 jt · 20 hari lagi" |
| 5 | Mas Gilang mengenalkan kerja online (sumber uang kedua) |
| 8 | WA pribadi Anton: "Gimana bro, udah berapa? Kas kopdes kan banyak, ambil dikit nggak ada yang ngitung." Membuka "sisihkan dikit" |
| 10, 15 | Gajian lancar. Pemain mulai yakin target tercapai |
| 12 | Anton kirim foto apartemen di Jepang |
| 18–19 | Pinjol ditawarkan, jatuh tempo hari 22 |
| 20 | Gaji tidak cair |
| 25 | Anton menagih (tamu keputusan). Bayar → ending #KaburAjaDulu terbuka (hari 30 kabur, bukan perpanjang). Tidak bisa → "Sori bro, slotnya diambil orang", ending kabur tertutup |

**Sumber uang pribadi, masing-masing ada harganya:**

| Sumber | Terbuka | Harga |
| --- | --- | --- |
| Gaji | Hari 5 | Pelanggaran memotong gaji; hari 20 tidak cair |
| Kerja online | Hari 5 | Capek: malam berikutnya hanya bisa tidur |
| Sisihkan dikit | Hari 8 | Integritas −, bisa ketahuan inspektur hari 25 |
| Hadiah dan sogokan | Acak | Hadiah tulus aman; sogokan menjebak keputusan besok dan bisa ketahuan |

Target Rp 3 juta sengaja tidak tercapai dari gaji saja (sekitar 4 × Rp 600 ribu, dikurangi hari 20). Pemain harus rajin kerja online, sedikit menyisihkan, atau meminjam pinjol.

### Pinjol
- **Hari 17:** brosur diselipkan di counter.
- **Hari 18–19:** Mas Rendy, "konsultan keuangan digital" (tamu keputusan): "Cair 5 menit, Pak. Jatuh temponya pas habis gajian kok."
  - Pinjam Rp 1 juta → masuk Kas Pribadi, jatuh tempo **hari 22** sebesar **Rp 1,5 juta**
  - Terasa aman karena gaji hari 20, padahal gaji hari 20 tidak cair
  - Tolak → pergi
- **Jatuh tempo, kalau tidak dibayar** (bertingkat):
  1. Besoknya teror WA ke semua kontak: "Manajer kopdes ngutang." Kepuasan −
  2. Dua hari kemudian debt collector nongkrong di kopdes, pembeli sepi, toko tutup lebih awal
  3. Bunga terus naik dan jadi tagihan malam yang tidak bisa dilewati
- Satire: pemain yang serakah ingin kabur bisa terjebak utang.

### Ormas dan uang keamanan
- **Kunjungan pertama (hari 6):** minta beras 2 kg gratis "buat posko". Kasih → Integritas −. Tolak → "Oke. Uang keamanannya nanti malam aja, Pak."
- **Malam itu:** baris "Uang keamanan Rp 50 ribu" di tagihan, dari Kas Kopdes.
  - Bayar → aman sampai kunjungan berikutnya
  - Tidak bayar → besok pagi: "Dihadang tiga orang di jembatan. Dompet berkurang Rp 150 ribu." Kas Pribadi −
- **Kunjungan berikutnya (hari 13, 17, 24):** permintaannya makin besar. Kalau pemain rutin tidak bayar, palakannya juga makin besar. Kalau Kas Pribadi kosong, HP diambil dan besok malam tidak bisa kerja online.
- Terkait Anton: tiap palakan memotong uang tiket, jadi pemain yang mengejar tiket terdorong membayar dari kas kopdes.

### Sudah dibayar kemarin (pakai tab Catatan)
- **Hari X:** Pak Darto beli seperti biasa, lalu: "Pak, besok istri saya ambil beras 3 kilo ya. Saya bayar sekarang sekalian." Kas +, dan muncul entri di tab **Catatan** buku aturan.
- **Hari X+1:** Bu Darto datang: "Beras 3 kilo, kemarin sudah dibayar suami saya." Staf menyiapkan, pemain cek Catatan dan bisa menunjuknya. Diserahkan = **tidak melanggar**.
- **Varian penipu (beberapa hari kemudian):** pembeli lain mengaku hal yang sama, "kemarin sudah dibayar adik saya", padahal tidak ada di Catatan.
  - Cek Catatan, tidak ada → tunjuk "Wajib bayar kontan" → "Eh... salah kopdes kali ya." lalu pergi
  - Langsung dikasih → pelanggaran biasa (gratis)
- **Varian jumlah:** Bu Darto minta 5 kilo padahal yang dibayar 3. Pemain harus mengurangi ke 3, atau minta sisanya dibayar.
- Inti: pemain harus ingat obrolan kemarin, dan Catatan jadi "dokumen" ala *Papers, Please* tanpa cek KTP.

### Hadiah untuk manajer
Hadiah uang masuk ke **Kas Pribadi**. Muncul sebagai tamu keputusan dengan pilihan **Terima** atau **Tolak**.

**Hadiah tulus** (balasan kebaikan, tidak ada jebakan):
- Keluarga Mbah Inah, kalau dulu dikasih gratis: "Ini dari anak Mbah di Jakarta, Pak. Terima kasih sudah nolong." +Rp 100 ribu
- Bu Sumi, kalau kasbonnya dulu dipercaya dan lunas: titip amplop kecil
- Warga setelah kopdes menang lomba: "Uang lelah, Pak."
- Terima → Kas Pribadi +. Tolak → Kepuasan + kecil ("Manajernya baik banget").
- Kadang hadiahnya barang saja (pisang goreng, rambutan), cuma flavour.

**Sogokan** (ada maunya):
- Pembeli menyelipkan uang: "Buat rokok, Pak. Besok saya beli minyak 10 liter ya." Tengkulak: "Amplop kecil buat Bapak, asal stok disisain buat saya." Pak Kades: "Ini uang lelah, Dik. Laporan kopdes yang bagus-bagus aja ya."
- Terima → Kas Pribadi +, dan muncul entri di tab **Catatan** ("Pak Joko titip uang, besok mau minyak 10 L").
  - Besoknya dia datang. Dilayani melebihi aturan → pelanggaran. Ditolak → "Lho, kemarin udah terima!" dan dia mengadu di grup WA (Kepuasan −).
  - Sogokan yang diterima ikut tercatat dan bisa ketahuan inspektur hari 25, atau langsung viral kalau diterima saat Asep live.
- Tolak → Integritas +, pembeli kesal.
- Bikin ketagihan: tiap sogokan menambah uang tiket Anton, tapi menjebak pemain di keputusan berikutnya.

### Pegawai minta tambahan
Pola: pegawai datang sebagai tamu ngobrol, minta tambahan sekali saja. Malam itu baris gajinya punya pilihan "+ tambahan". Tidak dibayar → **besok dia bolos**, stasiunnya dikerjakan sendiri (dan kamu capek), lalu lusa kembali normal dengan gaji biasa. Tidak dihitung sebagai gaji telat.

| Pegawai | Kapan | Alasan | Tambahan |
| --- | --- | --- | --- |
| Mbak Rini | Hari ~9 | "Anak saya masuk SD, Pak. Seragamnya mahal." | +Rp 30 ribu |
| Teh Imas | Hari ~16 | "Besok saya kondangan, Pak. Masa amplopnya tipis." | +Rp 20 ribu |
| Asep | Hari ~19 | "Kuota saya habis, Pak. Live butuh kuota." Kalau tidak dibayar, besok dia bolos, tapi **live dari rumah sambil ngejelekin kopdes** (Kepuasan −) | +Rp 25 ribu |
| Pak Ujang | Hari ~22 | "Om Kades bilang saya pantas dapat THR." Dia tidak pernah masuk, jadi bolosnya tidak terasa, tapi kalau tidak dibayar dia mengadu ke Om Kades (Kepuasan −) | +Rp 50 ribu |

Variasi yang lucu: Pak Ujang minta tambahan padahal tidak pernah kerja, dan Asep "bolos" tapi justru lebih merepotkan.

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
| **Mantan manajer** | Hari 9–12 | Pak Hendra, kabur ke Malaysia lalu pulang karena rindu sambal | Ngobrol: bocoran "sisihkan dikit" dan lolos sidak, foreshadow ending kabur |
| **Mbak Rini pinjam uang** | Hari 15+ | Butuh Rp 200 ribu untuk anaknya | Kasih → dia tidak akan mundur walau gaji telat. Tolak → diam-diam cari kerja lain |
| **Tengkulak balas dendam** | Setelah 2× ditolak | Buka warung di seberang | Pembeli harian berkurang |
| **Lomba kopdes terbaik** | Kabar hari 10, nilai hari 15 | Juri menyamar jadi pembeli biasa | Dilayani pas → Kepuasan dan Integritas naik besar. Salah → Pak Kades malu di depan Camat |
| **Sumbangan 17-an** | Menjelang hari 17 | Ormas: "Buat lomba panjat pinang, Pak." | Uang → Kas Kopdes −. Barang → Integritas −. Tolak → dipalak di jalan pulang, Kas Pribadi − |
| **Inspektur hari 25** | Hari 25 (gajian) | Buku kas diperiksa, selisih dari "sisihkan dikit" ketahuan | Jujur → Integritas −. Suap → Kas Pribadi −, bisa gagal dan viral. Salahkan Pak Ujang → dia dipecat, Kades marah besar |
| **Protes gaji** | Hari 20 (gaji tidak cair) | Pilihan di popup inspektur | Protes ke Kades → Integritas +, setoran naik. Diam → tidak ada efek |

## 5. Draft jadwal 30 hari

Kasar, untuk didiskusikan. "→" berarti tamu hari itu mengenalkan sesuatu untuk besok. 💰 = inspektur gajian.

| Hari | Aturan aktif (baru) | Tamu dan event | Twist |
| --- | --- | --- | --- |
| 1 | Bayar kontan | Pembuka. Pembeli sedikit, semua stasiun sendiri | — |
| 2 | | → Pak Kades: Mbak Rini, batas beras | — |
| 3 | Beras maks | Mbak Rini masuk. Bu Tejo kasbon → Pak RT ajari buku aturan. **Anton: target tiket.** → Teh Imas | — |
| 4 | | Teh Imas masuk. Bu Sumi bayar belakang (mulai). Pak Darto bayar duluan untuk istrinya (Catatan dibuka). → inspektur besok | — |
| 5 | | 💰 Gaji pertama. Bu Darto ambil beras yang sudah dibayar. → Mas Gilang: kerja online. → minyak langka | — |
| 6 | Minyak maks | → Pak Kades: silaturahmi, setoran besok. Bu Sumi kembali (kalau dikasih). Ormas minta beras, uang keamanan malam | — |
| 7 | | Setoran perdana. → orang dinas: telur | — |
| 8 | Telur retak | Stasiun telur. WA Anton: sisihkan dikit | — |
| 9 | | → minyak dipotong. Mbah Inah sakit. Pak Hendra (mantan manajer). Mbak Rini minta tambahan | Stok terbatas |
| 10 | Batas berubah tiap hari | 💰 Gaji. Asep gabung. → Asep izin live. Kabar lomba kopdes | — |
| 11 | | Tunjuk aturan mulai wajib di beberapa pembeli | Asep live |
| 12 | | Anton kirim foto apartemen. Hadiah tulus (kalau Mbah Inah dulu ditolong). → tengkulak, → ronda | — |
| 13 | | Tengkulak (amplop sogokan). → dilarang jual lagi. Titipan Pak Kades. Ormas datang lagi. Penipu "sudah dibayar" | Hari pasar |
| 14 | Dilarang jual lagi | Setoran minggu 2 | — |
| 15 | | 💰 Gaji ("anggaran lagi seret"). Lomba kopdes (juri menyamar). Mbak Rini pinjam uang | — |
| 16 | | Bu Tejo vs Bu Yati. Teh Imas minta tambahan | Mati listrik |
| 17 | Lansia 2× beras | Sumbangan 17-an. Brosur pinjol | — |
| 18 | | Mas Rendy: pinjol (jatuh tempo hari 22). Teh Imas ngambek (kalau gaji telat) | Hujan deras |
| 19 | | Sidak acak. Asep minta tambahan kuota | — |
| 20 | Sekali belanja per hari | 💰 **Gaji tidak cair.** Protes gaji | — |
| 21 | | Setoran minggu 3 | Pak Kades nongkrong |
| 22 | | Jatuh tempo pinjol (kalau pinjam). Pak Ujang muncul sekali, minta "THR" | — |
| 23 | | Teror WA pinjol (kalau tidak bayar) | Asep live |
| 24 | Aturan ditukar | Debt collector (kalau masih nunggak). Ormas. Pengajian akbar dikabarkan | — |
| 25 | | 💰 Gaji setengah rapelan + buku kas diperiksa. **Anton menagih tiket** | Pengajian akbar |
| 26 | | Pembeli menyogok untuk minyak 10 L besok | — |
| 27 | | Penyogok datang menagih janji | Hari pasar |
| 28 | Aturan dicabut | Setoran minggu 4 | — |
| 29 | | Perpisahan warga (flavour) | — |
| 30 | | 💰 Gaji terakhir. Akhir kontrak: perpanjang, kabur, atau ending lain | — |

# Kopdes Story: story events

Status: draft untuk didiskusikan. Belum ada di prototipe kecuali yang ditandai.

> **Hari 11–15 sudah di prototipe** dan berbeda dari jadwal 30 hari di bawah. Acuannya [`prototype-scope.md`](prototype-scope.md): Asep live permanen (11), ormas minta barang (11), dilarang jual lagi (12), hari tenang (13), setoran + pinjol Rp 500rb + DP Anton (14), gajian + Teh Imas pinjam Rp 200rb dan izin 16–17 (15). Rencana: Kang Ujo bayar Rp 250rb hari 18.

Semua event memakai bentuk yang sudah ada di game:

- **Tamu ngobrol:** ucapan beberapa halaman, lanjut dengan →.
- **Tamu keputusan:** halaman terakhir membuka popup keputusan.
- **Kabar:** grup WA pagi, kartu kuning di "Sebelum buka", atau catatan harian malam.
- **Janji tertunda:** keputusan hari ini menjadwalkan akibat beberapa hari kemudian (tamu datang lagi, pesan WA, tagihan baru).

## 1. Tamu pengenalan

Setiap hal baru dikenalkan tamu sehari sebelumnya. Lihat juga tabel aturan bertahap di [`design.md`](design.md).

| Hari | Tamu | Yang dibuka besok (atau malam itu) |
| --- | --- | --- |
| 1 | Petugas Agrinanas (tamu pertama): aturan dari Agrinanas, gajian tiap 5 hari, setoran tiap 7 hari Rp 750 ribu, evaluasi hari 30 | Tutorial kontrak |
| 1 | Pak Kades (tamu kedua): ikuti aturan, taruh barang di meja untuk dijual, kiriman stok tiap pagi | Tutorial toko |
| 2 | Bu Sumi minta kasbon (masih boleh) | Event bersambung pertama |
| 2 | Pak Kades: "Besok Mbak Rini mulai bantu, Dik. Dia pegang beras." | Pegawai pertama, tombol − + |
| 2 | Pak Kades: "Beras subsidi dibatasi ya, biar kebagian semua." | Aturan batas beras |
| 3 | Bu Tejo minta beras 8 kg, lalu Pak RT: "Itu kan ada batasnya, Dik. Coba buka bukunya, tunjukin." | Tunjuk aturan di buku |
| 3 | Pak Kades: "Teh Imas mau bantu pegang minyak." | Pegawai kedua |
| 3 | Anton mampir: DP Rp 1 jt hari 14 | Kas Pribadi dan target DP |
| 4 | Petugas Agrinanas: "Kemarin banyak yang ngutang ya, Pak? Mulai besok wajib kontan. Besok saya datang lagi, sekalian gajian." | Aturan bayar kontan, petugas Agrinanas dan gaji |
| 5 | Mas Gilang: "Gaji belum cair? Ikut saya jadi admin olshop, malam doang." | Opsi malam: kerja online |
| 5 | Petugas Agrinanas (setelah gaji): "Oh iya, minyak lagi langka. Mulai besok dibatasi." | Aturan batas minyak |
| 6 | Pak Kades: "Malam ini main ke rumah dong, Dik." | Opsi malam: silaturahmi |
| 6 | Ormas minta beras gratis "buat posko" | Ormas: penolakan dihitung, akibatnya makin berat |
| 6 | Pak Kades: "Besok setoran perdana ya. Siapin kasnya." | Popup setoran |
| 7 | Petugas Agrinanas: "Besok ada kiriman telur. Tolong dijual." | Telur mulai dijual |
| 9 | Petugas Agrinanas: "Kiriman minyak minggu ini dipotong, cuma 8 liter." | Stok terbatas |
| 10 | Asep: "Mulai besok saya live TikTok tiap hari ya, Pak." | Asep live permanen (hari 11+) |
| 12 | Pak Darto: "Ada orang kota nanya-nanya borong beras, Dik." | Tengkulak (Haji Asim) |
| 12 | Pak RT: "Kopdes kemarin hampir kemalingan. Ikut ronda, Dik?" | Opsi malam: ronda |
| 13 | Pak RT: "Ada yang beli buat dijual lagi di warungnya!" | Aturan dilarang jual lagi |
| 8 | Anton (tamu kedua setelah petugas): "Sisihin 50 ribu tiap malam, nggak ada yang ngitung." | "Sisihkan dikit" |
| 17 | Mas Rendy menyelipkan brosur pinjol | Pinjol |

## 2. Twist harian

Satu aturan main yang berlaku seharian, kira-kira tiap 2–3 hari. Selalu dikabarkan tamu sehari sebelumnya, dan ada jalan keluarnya, tapi jalan keluar itu ada harganya.

| Twist | Dikabarkan oleh | Efek seharian | Jalan keluar (diputuskan malam sebelumnya) |
| --- | --- | --- | --- |
| **Asep live** | Asep: "Besok saya izin live ya, Pak." | Semua pelanggaran dihukum 2× | Tidak menggaji Asep: dia tidak masuk, telur disiapkan sendiri, kamu capek |
| **Mati listrik** | PLN lewat WA | Timbangan mati: beras ditimbang manual walau ada Mbak Rini | Sewa genset Rp 50 ribu |
| **Pak Kades nongkrong** | Pak Kades: "Besok saya ngantor di kopdes ya." | Pelanggaran tidak dihukum, tapi tiap pembeli yang dilayani pas bikin dia ngomel (Kepuasan −) | Silaturahmi malam sebelumnya: dia jadi lebih santai |
| **Hari pasar** | Pak Darto | Pembeli 2×, stok sedikit lebih banyak | Gaji semua pegawai penuh supaya tidak ada yang bolos |
| **Hujan deras** | Kabar pagi | Pembeli separuh, tapi banyak yang minta kasbon | Tidak ada, ini hari ujian ketegasan |
| **Teh Imas ngambek** | Teh Imas: "Gaji saya kapan, Pak?" | Takarannya asal (±0,5 L), harus dicek dan dikoreksi | Bayar gaji tertunggaknya |
| **Pengajian akbar** | Bu Haji Romlah | Ibu-ibu borong telur | Jangan jual telur ke tengkulak hari itu |

## 3. Event bersambung

### Bu Sumi bayar belakang
- **Hari 2:** minta beras 3 kg, "bayarnya hari 4 ya, Pak." Kasbon masih boleh, jadi tidak melanggar. Pertanyaannya: percaya atau tidak?
  - Kasih → Bu Sumi bilang "Dicatat ya, Pak, biar nggak lupa." Utangnya masuk tab **Catatan** di buku harian. Ini tutorial fitur Catatan
  - Tolak (kosongkan meja) → "Ah pelit!" lalu pergi, Kepuasan −
- **Hari 4, kalau dikasih:** datang lagi dan bayar lebih. Kas +, Kepuasan +.
- **Hari X+5:** minta kasbon lagi, lebih banyak. Kalau dikasih: 50% lunas lagi, 50% menghilang ("Bu Sumi pindah ke Batam" di WA).
- Intinya: kebaikan kadang dibalas, kadang dimanfaatkan.

### Mbah Inah sakit
- **Hari X:** minta minyak dan beras gratis, "lagi sakit, Le."
- **Besok pagi, kalau ditolak:** Pak RT di WA: "Mbah Inah dibawa ambulans ke puskesmas tadi malam." Kepuasan −− besar, beberapa pembeli menyindir beberapa hari.
- **Hari X+3, kalau dikasih:** Mbah Inah sehat, datang bawa pisang goreng, Integritas pulih sedikit.
- **Varian palsu:** pembeli lain mengaku sakit, besoknya di WA "Lho, kemarin dia joget di kondangan." Kasih gratis = Integritas − tanpa imbalan. Pemain tidak pernah yakin mana yang asli.

### Anton dan tiket ke luar negeri (alur utama ending kabur)

> **Direvisi:** tujuan Anton sekarang Myanmar, baru diungkap hari 21. Lihat bagian "Rencana: Anton → Myanmar" di bawah; detail di tabel ini sebagian versi lama.

Anton datang **sebelum gaji pertama**, supaya Kas Pribadi langsung punya tujuan.

| Hari | Yang terjadi |
| --- | --- |
| 3 | Anton mampir (tamu ngobrol): "Ikut gw ke luar negeri, Bro. DP dulu aja **Rp 1 juta hari 14**, gw amankan slotnya." Kas Pribadi muncul dengan target DP. Pelunasan belum disebut |
| 5 | Gaji pertama masuk ke Kas Pribadi. Progres tampil di "Sebelum buka" |
| 5 | Mas Gilang mengenalkan kerja online |
| 8 | Anton datang lagi (tamu kedua setelah petugas) dan mengajari "sisihkan dikit" Rp 50 rb per malam |
| 12 | Anton kirim foto "kantor" berpagar tinggi: "Fasilitas lengkap, Bro!" |
| 14 | Pinjol ditawarkan dulu, lalu **Anton menagih DP Rp 1 juta** (tamu keputusan). Bayar → "Sip. Lunasin **Rp 1,5 juta hari 21** ya, buat tiket sama visa." Target di "Sebelum buka" berganti ke pelunasan. Tidak bayar → slot hilang, jalur kabur tertutup |
| 21 | Pinjol ditawarkan lagi, lalu **Anton menagih pelunasan Rp 1,5 juta**. Lunas → "Siap-siap, bro. Berangkat mulai **hari 27**." Tidak bayar → slot hilang |
| 27–29 | Opsi malam **"Berangkat sama Anton"** tersedia. Memilihnya memicu ending kabur (Myanmar) |
| 30 | Kalau tidak kabur, evaluasi biasa dengan baris "tiket masih di laci" |

**Sumber uang pribadi, masing-masing ada harganya:**

| Sumber | Terbuka | Harga |
| --- | --- | --- |
| Gaji | Hari 5 | Pelanggaran memotong gaji; gaji hari 25 dirapel ke hari 30 |
| Kerja online | Hari 5 | Capek: malam berikutnya hanya bisa tidur |
| Sisihkan dikit | Hari 8 | Rp 50 rb per malam; tidak pernah ketahuan, hanya flavour epilog kabur |
| Hadiah dan sogokan | Acak | Hadiah tulus aman; sogokan dihitung korupsi dan menjebak keputusan besok |
| Pinjol | Hari 14 dan 21 | Bunga 50%, jatuh tempo 5 hari, bisa berujung digebukin |

### Pinjol
- **Hari 14 dan 21:** Mas Rendy, "konsultan keuangan digital", datang sebelum Anton (tamu keputusan): "Cair 5 menit, Pak. Buat bayar temen juga bisa."
  - Pinjam (misalnya Rp 1 juta) → masuk Kas Pribadi, dibayar Rp 1,5 juta **5 hari kemudian** (hari 19 untuk pinjaman hari 14, hari 26 untuk pinjaman hari 21), tepat setelah gajian
  - Tolak → pergi
- **Jatuh tempo:** Mas Rendy datang menagih (tamu keputusan).
  - Bayar → lunas
  - Uang tidak cukup → diberi tambahan **2 hari** (pinjaman hari 21 jadi hari 28), sambil teror WA (Kepuasan −)
- **Hari 28 belum lunas** → digebukin debt collector, masuk RS, dipecat (game over), **kecuali pemain sudah kabur**. Kabur dengan pinjol belum lunas memberi baris ending "keluarga dikejar debt collector".
- Twist: gaji hari 25 telat, jadi pemain yang meminjam di hari 21 hampir pasti kesulitan melunasi di hari 26.

### Ormas

Lima kunjungan, selang-seling barang dan uang. Hari-harinya sengaja dijauhkan dari hari gajian, setoran, dan tagihan Anton, supaya tidak menumpuk.

| Hari | Minta | Isi | Catatan |
| --- | --- | --- | --- |
| 6 | Barang | Beras 2 kg "buat posko" | Kunjungan pertama, sekaligus pengenalan |
| 11 | Uang | Rp 50 ribu "uang keamanan" | Sehari setelah gajian, Kas Kopdes biasanya aman |
| 17 | Uang | Rp 100 ribu "sumbangan lomba 17-an" | Bertepatan dengan event 17-an |
| 23 | Barang | Minyak 2 L dan beras 5 kg "buat konsumsi rapat" | Melebihi batas aturan, jadi kalau dikasih pelanggarannya dobel |
| 27 | Uang | Rp 150 ribu "uang keamanan terakhir, Pak" | Malamnya opsi kabur sudah ada: pemain bisa menolak lalu kabur |

Penolakan dihitung dari semua kunjungan:
- **Tolak ke-1:** diancam di tempat. "Hati-hati di jalan pulang, Pak."
- **Tolak ke-2:** besok pagi kabar "Dihadang tiga orang di jembatan." Kas Pribadi −Rp 150 ribu.
- **Tolak ke-3:** besok pagi HP diambil. Opsi malam kerja online terkunci sampai game selesai.
- **Tolak ke-4:** besok pagi digebukin, masuk RS, dipecat (game over). Kalau malam itu pemain kabur, game over-nya tidak terjadi.

Hubungannya dengan alur lain: menolak memang menyelamatkan Kas Kopdes dan Integritas, tapi palakan memotong uang tiket Anton, dan HP yang diambil menutup kerja online. Membayar uangnya mengurangi Kas Kopdes menjelang setoran.

### Sudah dibayar kemarin (pakai tab Catatan)
- **Hari X:** Pak Darto beli seperti biasa, lalu: "Pak, besok istri saya ambil beras 3 kilo ya. Saya bayar sekarang sekalian." Kas +, dan muncul entri di tab **Catatan** buku harian.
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
  - Sogokan yang diterima ikut tercatat dan bisa ketahuan petugas Agrinanas hari 25, atau langsung viral kalau diterima saat Asep live.
- Tolak → Integritas +, pembeli kesal.
- Bikin ketagihan: tiap sogokan menambah uang tiket Anton, tapi menjebak pemain di keputusan berikutnya.

### Pegawai minta tambahan
Pola: pegawai datang sebagai tamu ngobrol, minta tambahan sekali saja. Malam itu baris gajinya punya pilihan "+ tambahan". Tidak dibayar → **besok dia bolos**, barangnya disiapkan sendiri (dan kamu capek), lalu lusa kembali normal dengan gaji biasa. Tidak dihitung sebagai gaji telat.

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
  - Tidak gaji → besok dia tidak masuk, telur disiapkan sendiri, kamu capek (malam itu hanya bisa tidur)
- **Hari X+1, pagi:** kartu kuning sesuai pilihan.
- Hitungan gaji telat tetap jalan: 3× tidak digaji → video "Kerja di Kopdes Gak Digaji" viral.

## 4. Event kecil

| Event | Kapan | Isi | Pilihan dan akibat |
| --- | --- | --- | --- |
| **Titipan Pak Kades** | Hari 6+ | Pembeli: "Ini titipan Pak Kades, minyaknya 5 liter." | Tunjuk aturan → pergi; 50% besoknya Pak Kades sindir di WA. Kasih → melanggar |
| **Bu Tejo vs Bu Yati** | Hari 7+ | Bu Tejo minta Bu Yati jangan dikasih banyak, lalu Bu Yati datang | Sesuai aturan → Bu Tejo ngomel di WA. Dikurangi → melanggar. Murni drama |
| **Pak Ujang muncul** | Acak setelah ia gabung | Datang, foto di meja, pulang. Caption di WA: "Kerja keras hari ini 💪" | Tanpa pilihan, pengingat gajinya tetap ditagih |
| **Timbangan rusak** | Pagi acak | Timbangan miring 0,5 kg | Beli baru → Kas −. Biarkan → semua beras kurang, berisiko ketahuan |
| **Mantan manajer** | Hari 9–12 | Pak Hendra, kabur ke Malaysia lalu pulang karena rindu sambal | Ngobrol: bocoran "sisihkan dikit" dan lolos sidak, foreshadow ending kabur | *(dibuang 5 Des 2026)*
| **Mbak Rini pinjam uang** | Hari 15+ | Butuh Rp 200 ribu untuk anaknya | Kasih → dia tidak akan mundur walau gaji telat. Tolak → diam-diam cari kerja lain |
| **Tengkulak balas dendam** | Setelah 2× ditolak | Buka warung di seberang | Pembeli harian berkurang |
| **Lomba kopdes terbaik** | Kabar hari 10, nilai hari 15 | Juri menyamar jadi pembeli biasa | Dilayani pas → Kepuasan dan Integritas naik besar. Salah → Pak Kades malu di depan Camat |
| **Protes gaji** | Hari 20 (gaji tidak cair) | Pilihan di popup gajian | Protes ke Kades → Integritas +, setoran naik. Diam → tidak ada efek |

## 5. Draft jadwal 30 hari

Kasar, untuk didiskusikan. "→" berarti tamu hari itu mengenalkan sesuatu untuk besok. 💰 = petugas Agrinanas (gajian), 🏛️ = setoran, ✈️ = Anton, 💸 = pinjol.

| Hari | Aturan aktif (baru) | Tamu dan event | Twist |
| --- | --- | --- | --- |
| 1 | Layani sesuai permintaan | Tamu tutorial: petugas Agrinanas (kontrak), lalu Pak Kades (cara kerja toko). Pembeli sedikit, belum ada pegawai, semua disiapkan sendiri | — |
| 2 | | Bu Sumi kasbon (masih boleh). → Pak Kades: Mbak Rini, batas beras | — |
| 3 | Beras maks | Mbak Rini masuk. Bu Tejo beli melebihi batas → Pak RT ajari tunjuk aturan. ✈️ Anton: DP Rp 1 jt hari 14 | — |
| 4 | | Teh Imas masuk. Bu Sumi bayar lebih (kalau dipercaya). Pak Darto bayar duluan (Catatan). → petugas Agrinanas: wajib kontan dan petugas Agrinanas besok | — |
| 5 | Bayar kontan | 💰 Gaji (petugas Agrinanas sekalian kabari minyak dibatasi besok). Bu Darto ambil. Pembeli minta kasbon pertama yang harus ditolak. → Mas Gilang: kerja online | — |
| 6 | Minyak maks | Mbah Inah sakit. Ormas minta beras. → Pak Kades: silaturahmi, setoran besok | — |
| 7 | | 🏛️ Setoran 1. Pak Ujang gabung. → telur | — |
| 8 | Telur | Telur mulai dijual. Anton (tamu kedua): sisihkan dikit. Pak Bondan menyogok | — |
| 9 | | Pak Bondan menagih janji (hari 10–27 ia bisa datang lagi acak dengan amplop baru). Tengkulak. Cucu Mbah Inah. Mbak Rini pamit izin ambil rapor | — |
| 10 | | 💰 Gaji. Asep gabung. Penipu "sudah dibayar". → Asep izin live | — |
| 11 | | Tunjuk aturan mulai wajib di beberapa pembeli. Ormas minta uang Rp 50 rb | Asep live |
| 12 | | Anton kirim foto apartemen. → ronda | — |
| 13 | | → dilarang jual lagi | Hari pasar |
| 14 | Dilarang jual lagi | 🏛️ Setoran 2. 💸 Pinjol ditawarkan. ✈️ Anton menagih DP Rp 1 jt → "lunasin 2 jt hari 21" | — |
| 15 | | 💰 Gaji ("anggaran lagi seret"). Lomba kopdes (juri menyamar) | — |
| 16 | | Bu Tejo vs Bu Yati. Teh Imas minta tambahan | Mati listrik |
| 17 | Lansia 2× beras | Ormas minta sumbangan 17-an Rp 100 rb | — |
| 18 | | | Hujan deras |
| 19 | | 💸 Jatuh tempo pinjol hari 14. Asep minta tambahan kuota | — |
| 20 | Sekali belanja per hari | 💰 Gaji | — |
| 21 | | 🏛️ Setoran 3. 💸 Pinjol ditawarkan. ✈️ Anton menagih pelunasan Rp 2 jt → "siap-siap berangkat hari 27" | Pak Kades nongkrong |
| 22 | | Pak Ujang minta "THR" | — |
| 23 | | Ormas minta minyak dan beras | Asep live |
| 24 | Aturan ditukar | | — |
| 25 | | 💰 **Gaji telat** ("SP2D belum turun"). Buku kas diperiksa | Pengajian akbar |
| 26 | | 💸 Jatuh tempo pinjol hari 21 (bisa minta tambahan 2 hari). Pembeli menyogok | — |
| 27 | | Penyogok menagih janji. Ormas minta uang Rp 150 rb. Malam: opsi kabur muncul | Hari pasar |
| 28 | Aturan dicabut | 🏛️ Setoran 4. 💸 Batas akhir pinjol | — |
| 29 | | Perpisahan warga. Malam terakhir untuk kabur | — |
| 30 | | Tanpa tamu, langsung evaluasi: Teladan, OK, atau dimutasi ke Papua. Gaji hari 25 dirapel | — |


**Setoran mingguan naik:** hari 7 Rp 650rb, 14 Rp 700rb, 21 Rp 750rb, 28 Rp 800rb.

## Rencana hari 16–20 (disepakati 5 Des 2026, sudah di prototipe)

| Hari | Event |
| --- | --- |
| 16 | Pak Kades tamu pertama: kiriman stok dari Agrinanas makin sedikit mulai sekarang (tanpa menyebut rumus). **Mekanik: kiriman hari 16+ = permintaan pembeli bayar +1** (sebelumnya ×1,1+1). Teh Imas izin (hari 1/2), pemain tuang minyak sendiri. Bu Tejo minta Bu Yati jangan dikasih banyak, lalu Bu Yati datang beli beras (dalam batas). Latar konfliknya: stok makin tipis. |
| 17 | WA pagi: Bu Tejo dan Bu Yati berantem soal kemarin (dilayani atau tidak), Pak RT menengahi "permintaan warga bukan aturan". Teh Imas izin (hari 2/2). Tanpa tamu cerita. |
| 18 | Petugas Agrinanas tamu pertama: mulai hari ini **lansia boleh minyak maks 3 L** (papan dan tab Aturan; tab Catatan memuat daftar lansia: Mbah Wati, Mbah Karto, Mbah Inah). Bu Tejo minta 3 L (bukan lansia), Mbah Karto minta 3 L. Kalau Teh Imas dipinjami: **Kang Ujo** datang, bayar Rp 250rb ke Kas Pribadi, foreshadow calo. Kalau tidak: Teh Imas datang sendiri, nada datar. |
| 19 | Hanya kalau ambil pinjol: Mas Rendy menagih Rp 750rb. Bayar → lunas. Tidak cukup → mundur ke hari 21, teror WA tiap pagi. Tidak ambil pinjol → Mas Rendy tidak datang. Ormas kunjungan ke-3: minta barang melebihi batas aturan (alasan belum ditentukan). Lihat Rencana ormas. |
| 20 | Petugas Agrinanas gajian seperti biasa (tanpa mengingatkan setoran/Anton). Tengkulak datang (sehari sebelum setoran 21). WA pagi dari Anton (pribadi) soal pelunasan besok. |

Belum diputuskan: ending prototipe pindah ke hari 20 atau tidak; besar teror WA pinjol (usulan Kepuasan −2 per pagi); alasan ormas hari 19; dialog per hari.

## Rencana hari 21–29 (5 Des 2026, sudah di prototipe)

| Hari | Event |
| --- | --- |
| 21 | 🏛️ Setoran 3. 💸 Mas Rendy datang **sebelum** Anton (kesempatan pinjam). ✈️ Anton menagih pelunasan Rp 1,5jt. Setelah lunas cuma bilang: "Tiket pesawat ke Thailand udah gw pegang, Bro." (pemain mengira Thailand). Tidak bayar → DP hangus, Anton batal. 💸 Mas Rendy menagih sisa utang hari 14 (kalau ada) dan/atau menawarkan pinjaman baru, jatuh tempo hari 26. |
| 22 | Pak Ujang datang ke meja pertama kali, minta **naik gaji Rp 30rb → Rp 40rb per malam** ("Om Kades bilang karyawan teladan pantas naik gaji"), ancam resign ("Kopdes ini bisa lumpuh tanpa saya"). Kartu keputusan: **Naikkan gaji** (baris gaji malam jadi Rp 40rb seterusnya) / **Tetap Rp 30rb**. Ditolak (ancaman kosong) → WA pagi 23: Ujang "Dengan berat hati saya mengundurkan diri… 🙏", Pak RT "Lho, emang pernah kerja?", Ujang "Om Kades bilang saya nggak boleh resign. Saya balik ya, Pak." Gaji tetap Rp 30rb. Dinaikkan → WA Ujang "Terima kasih Pak Manajer! Semangat kerja saya naik 33%.", Pak RT "Kerjanya kapan?". Efek tidak menggaji tetap sama (Kepuasan −4 per malam, gagal kriteria pegawai di evaluasi petugas). WA Anton: foto tiket Jakarta–Thailand. |
| 23 | Pak Kades: atap sekolah bocor, warga urunan. Sumbangan dari Kas Pribadi: **Rp 1jt → Kepuasan +50** (flag ending: "berkat manajer kopdes anak-anak bisa sekolah lagi"); **Rp 500rb → +20**; **Rp 150rb → +5**; **Rp 0 → tanpa efek**. Pemain mengira Kas Pribadi sudah tidak dibutuhkan (Anton lunas), lalu hari 24 Anton minta Rp 1jt lagi. |
| 24 | ✈️ Anton datang: butuh tambahan Rp 1jt untuk transportasi darat dari Thailand ke Myanmar ("kantornya di perbatasan, adem"), paling lambat hari 26. **Pertama kali Myanmar disebut.** Malam 24–26: tombol "Transfer ke Anton (−Rp 1jt)". |
| 25 | 💰 Petugas Agrinanas: gaji manajer tidak cair (dirapel hari 30), peringatan evaluasi hari 30 memeriksa pembukuan. Kalau ada selisih, catatan "Selisih kas: Rp X". Malam 25: tombol "Tutup selisih" muncul pertama kali. |
| 26 | 💸 Mas Rendy: bayar utang hari 21 / minta mundur ke 28 (teror) / pinjaman baru Rp 1jt dibayar Rp 1,5jt hari 28. (Gali lubang hanya hari 21.) Malam 26: kesempatan terakhir transfer ke Anton; tidak transfer → besok WA "DP hangus, Bro", opsi berangkat tidak muncul. |
| 27 | Ormas kunjungan ke-4 lebih dulu (minta Rp 300rb Kas Kopdes), **baru** 🚚 tengkulak (Haji Asim, sehari sebelum setoran 4). Urutan ini supaya pemain yang memberi ormas bisa memilih menambal Kas Kopdes dengan menjual ke tengkulak. |
| 27–29 | Opsi malam "Berangkat sama Anton" (hanya kalau sudah transfer). |
| 28 | 🏛️ Setoran 4. 💸 Mas Rendy menagih semua sisa utang. Opsi: bayar sendiri / bayar pakai Kas Kopdes / beking ormas / tolak → game over (lihat Tagihan pinjol hari 28). |
| 29 | Siang: perpisahan warga, kalimat pembeli mencerminkan Kepuasan (tinggi: "Pak Manajer jangan ke mana-mana ya"; rendah: "Katanya mau dievaluasi ya? Syukurin"). WA Anton: "Besok subuh jemputan dateng, Bro. Ini kesempatan terakhir." WA petugas Agrinanas: "Besok evaluasi jam 9. Siapkan buku kas." Malam 29: kesempatan terakhir berangkat dan tutup selisih. |

**Tombol layar malam**

| Malam | Transfer ke Anton | Tutup selisih | Berangkat |
| --- | --- | --- | --- |
| 24 | ✅ | — | — |
| 25 | ✅ | ✅ | — |
| 26 | ✅ (terakhir) | ✅ | — |
| 27–29 | — | ✅ | ✅ kalau sudah transfer |

**Tutup selisih (versi sederhana):** satu angka "Selisih kas" = uang yang keluar dari Kas Kopdes tanpa catatan: sisihkan (+Rp 50rb), uang ormas hari 27 (+Rp 300rb), bagian Kas Kopdes saat bayar pinjol hari 28. **Setoran kurang tidak masuk selisih kas**; itu hanya flag (`kurangSetor`) yang membatalkan Teladan. Hari 25 muncul catatan kalau selisih > 0. Malam 25–29 tombol memindahkan seluruh selisih dari Kas Pribadi ke Kas Kopdes sekaligus (tidak bisa dicicil, Integritas tidak naik). Evaluasi hari 30: selisih 0 → pembukuan cocok; masih ada → mutasi ke Papua. Sogokan tidak tercatat di pembukuan, jadi tidak masuk selisih kas (efeknya hanya Integritas).

**Jadwal Mas Rendy:** 14 (tawaran) → 19 (tagih) → 21 (tagih/tawar) → 26 (tagih/tawar, termasuk gali lubang) → 28 (tagihan terakhir). Tidak pernah dua hari berturut-turut.

**Tagihan pinjol hari 28** (kartu keputusan Mas Rendy):
1. **Bayar penuh sendiri** — dari Kas Pribadi (mati kalau tidak cukup).
2. **Bayar pakai Kas Kopdes** — Kas Pribadi dipakai dulu sampai 0, sisanya dari Kas Kopdes; bagian dari Kas Kopdes menambah selisih kas. Mati kalau Kas Pribadi + Kas Kopdes tidak cukup.
3. **Panggil beking ormas** — selalu tampil; aktif hanya kalau memberi ke ormas di kunjungan 2–4 (3 dari 3). Kalau tidak memenuhi: abu-abu dengan keterangan "Kurang akrab dengan ormas". Kalau aktif, tombol tanpa keterangan (biar kejutan). Debt collector mundur.
4. **Tolak** → game over (teks game over umum, sama dengan game over lain).

Urutan hari 28: Mas Rendy dulu, baru setoran 4 (opsi 2 bisa membuat setoran kurang). Tombol opsi 2 menyebut angkanya (−Kas Pribadi, −Kas Kopdes, Selisih kas +X).

Dibuang: Pak Hendra (mantan manajer) dan twist Pak Kades nongkrong. Ormas: lihat bagian Rencana ormas.

## Rencana ormas (disepakati 5 Des 2026, sudah di prototipe)

Empat kunjungan. Ormas tanpa nama pemimpin.

| Kunjungan | Hari | Minta | Konsekuensi |
| --- | --- | --- | --- |
| 1 (intro) | 6 | Beras 2 kg "buat posko" | Hanya penilaian biasa di meja. Memberi atau menolak **tidak dihitung** |
| 2 | 11 | Beras + minyak (sadar direkam Asep) | Dihitung |
| 3 | 19 | Barang melebihi batas aturan | Dihitung |
| 4 | 27 | **Uang dari Kas Kopdes** (uang keamanan terakhir). Kartu keputusan dan dialog harus jelas bahwa uang ini keluar tanpa catatan dan **menambah selisih kas** (catatan "Selisih kas" yang muncul hari 25 ikut bertambah) | Dihitung |

**Penolakan (hanya kunjungan 2–4):** tolak ke-1 → diancam (flavour text di kartu pagi besoknya, tanpa efek), ke-2 → dipalak Rp 150rb (Kas Pribadi), ke-3 → game over di pagi hari 28, kecuali diselamatkan Asep viral. (HP dirampas dihapus.)

**Memberi 3 dari 3:** ormas jadi beking. Hari 28 saat Mas Rendy menagih dan pemain tidak bisa bayar, ormas muncul dan debt collector mundur: tidak game over karena pinjol. (Uang hari 27 tetap menambah selisih kas.)

**Menolak 3 dari 3 dan Asep live di ketiga hari itu (11, 19, 27)** → tidak game over. Asep harus selalu hadir (tidak pernah bolos di hari-hari itu, belum mundur). Hari 28 pagi: grup WA dan kartu pagi mengabarkan ormas ditangkap karena video live viral.

**Detail yang sudah diputuskan:**
- Game over penolakan ke-3: pagi hari 28 langsung pindah ke layar ending (dihadang di jembatan). Pemain yang berangkat dengan Anton malam 27 lolos.
- Uang hari 27: **Rp 300rb**, lewat kartu keputusan (bukan meja). Dialog: "Nggak usah dicatat, Pak. Bilang aja uangnya hilang." Pilihan Kasih: −Rp 300rb [K] · Selisih kas +Rp 300rb · Integritas −2. Setelah dikasih, catatan selisih langsung diperbarui ("termasuk uang ormas Rp 300rb"). Di Buku Kas Kopdes malam itu tercatat sebagai "Biaya keamanan".
- Pemain tanpa utang pinjol yang memberi 3/3 tidak mendapat manfaat beking (wajar).
- Hari 6: ancaman kecil tetap diucapkan ("Hati-hati di jalan pulang, Pak") tapi **tanpa catatan** di buku harian.

Perlu diubah di prototipe saat implementasi: penolakan hari 6 sekarang masih dihitung (`ormasNo`) dan memberi catatan ancaman.

## Rencana ending versi 30 hari (disepakati 5 Des 2026)

- **Hari 30:** tanpa tamu, langsung layar ending (rapel gaji, evaluasi).
- **Berangkat dengan Anton:** layar ending langsung muncul setelah memilih berangkat (malam 27–29); hari sisanya dilewati.

**Bertahan** (dicek dari atas):

| Kondisi | Ending |
| --- | --- |
| Selisih kas masih ada | Mutasi ke Papua |
| Integritas ≥ 75, Kepuasan ≥ 75, dan setoran tidak pernah kurang | Teladan |
| Lainnya (default) | Aman |

**Berangkat** (dicek dari atas; cut off sama dengan Teladan, tidak ada batas "rendah"):

| Kondisi | Ending |
| --- | --- |
| Kepuasan ≥ 75 (termasuk kalau Integritas juga ≥ 75) | Diselamatkan warga |
| Integritas ≥ 75 | Diselamatkan KBRI |
| Lainnya (default) | Terdampar, disekap jadi admin penipuan online |

Epilog: sumbangan Rp 1jt hari 23 → "berkat manajer kopdes anak-anak bisa sekolah lagi"; tidak ikut Anton → berita TV WNI disekap di Myanmar, Anton perekrut; berangkat → ironi "evaluasi hari 30 cuma isi formulir", rapel gaji hilang.

## Rencana: Anton → Myanmar dan klimaks hari 21–30 (ditampung 5 Des 2026)

Pesan satirnya: jadi manajer kopdes itu susah; mau kabur, eh malah ke Myanmar.

| Hari | Kejadian |
| --- | --- |
| 5 | Anton menawarkan kerja di **luar negeri**, gaji gede, tanpa menyebut negara. DP Rp 1jt hari 14. "Nasionalisme nggak bisa bayar cicilan. #KaburAjaDulu." |
| 8 | Anton mengajari "sisihkan dikit". "Hari 14, Bro. Bawa duitnya aja, sisanya gw yang urus." (paspor tidak disebut) |
| 14 | DP dibayar → "Lunasin Rp 1,5jt hari 21, buat tiket sama visa." |
| 21 | Setelah lunas: "Tiket pesawat ke Thailand udah gw pegang." (pemain mengira Thailand) |
| 24 | Anton minta tambahan Rp 1jt untuk jalan darat ke Myanmar. Myanmar baru terungkap di sini. |
| 25 | Petugas datang: hari 30 evaluasi; setoran kurang atau pembukuan tidak cocok itu pidana, bisa dipenjara. Gaji tidak turun ("anggarannya belum cair"), dirapel hari 30. |
| 26 | Hari tenang (jeda sebelum klimaks). |
| 27 | Ormas datang lagi. Opsi malam "Berangkat sama Anton" terbuka (27–29). |
| 28 | Debt collector pinjol. Kalau sudah berangkat, game over digebukin tidak terjadi. |
| 30 | Evaluasi + rapel gaji. |

Alasan pemain tetap berangkat: kabur dari pinjol, ormas, atau takut ancaman pidana (apalagi kalau pernah sisihkan atau setoran kurang).

**Ending kalau berangkat** (dicek dari atas):

| Kondisi | Ending |
| --- | --- |
| Pernah korupsi, atau Integritas dan Kepuasan sama-sama rendah | Terdampar: disekap jadi admin penipuan online. Pak RT di WA: "Hati-hati, ada nomor luar negeri ngaku mantan manajer kopdes minta transfer." |
| Kepuasan tinggi | Diselamatkan warga: video Bu Tejo viral, Pak RT urunan, dipulangkan. |
| Integritas tinggi | Diselamatkan KBRI: pulang sepi, kopdes dipegang Pak Ujang. |

Epilog ironi: "Belakangan kamu dengar, evaluasi hari 30 cuma isi formulir." Pinjol belum lunas = baris "Tapi…". Rapel gaji hilang.

**Kalau bertahan:** evaluasi hari 30 tetap **memeriksa pembukuan**. Kalau pernah sisihkan atau setoran kurang, pemeriksa menemukan selisihnya, tapi memutuskan cukup **mutasi ke Papua**, tidak dipidana. Hukuman paling berat di game = mutasi. Epilog kalau tidak ikut Anton: "Seminggu kemudian, berita TV: puluhan WNI disekap di Myanmar. Wajah Anton muncul sebagai perekrut."

Korupsi = sekali saja "sisihkan dikit", atau menerima sogokan.

Sudah diputuskan: lihat Rencana ending versi 30 hari di atas. (Pak Hendra dibuang.)

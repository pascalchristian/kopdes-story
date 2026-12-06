# Kopdes Story: feedback dan backlog

Tampungan feedback untuk prototipe hari 1–10. Belum diputuskan atau dikerjakan kecuali ditandai. Sumber: playtest oleh agent terpisah (4 Desember 2026, dua run, layar 360×640) dan catatan Pascal.

Status: ⬜ belum · 🟨 sedang dibahas · ✅ selesai di prototipe

## A. Inti gameplay (perlu diputuskan dulu)

| # | Masalah | Contoh dari playtest | Usulan awal | Status |
| --- | --- | --- | --- | --- |
| A1 | **Integritas tidak berarti.** Tiap transaksi pas +2, jadi Integritas mentok di 100 walau banyak pelanggaran | Akhir run 1: Integritas 100 dengan 8 pelanggaran, amplop, suap, dan sisihkan dikit | Transaksi biasa 0. Integritas hanya naik dari tindakan jujur aktif (menolak suap, menolak tengkulak). Hukuman pelanggaran lebih berat | ⬜ |
| A2 | **Suap selalu menguntungkan** (amplop ke petugas sudah dihapus, sisa: sogokan Kang Dedi) | Hari 10: amplop Rp 100 rb menghapus potongan gaji Rp 300 rb tanpa penalti. Amplop Kang Dedi juga tanpa penalti | Amplop dan sogokan mengurangi Integritas dan menyimpan risiko ketahuan (petugas hari 25, Asep live) | ⬜ |
| A3 | **Autopilot setelah ada pegawai.** Pegawai menyiapkan otomatis, pemain cuma mengetuk panah. Pesanan di atas batas tidak diberi tanda | Hari 5–6: tanpa sadar memberi beras 5 kg (batas 4) dan minyak 3 L (batas 2) | Pegawai sesekali salah takar. Tanda kecil di ikon pesanan yang melewati batas, setidaknya di hari-hari awal | ⬜ |
| A4 | **Bobot moral rata** | Menolak Mbah Inah yang sakit dan menolak Mas Gilang endorse hasilnya sama (+3 Integritas, −4 Kepuasan) | Efek berbeda per karakter dan per alasan | ⬜ |
| A5 | **Setoran membingungkan.** Kesannya pungli, tapi menolak bayar memotong Integritas | WA: "Setoran itu apa sih?" dijawab "Urusan dinas" | Pertegas: setoran itu kewajiban resmi (Integritas) atau pungli (Kepuasan Pak Kades)? | ⬜ |
| A6 | **Uang terlalu mudah** | Hari 7 kas Rp 2,26 jt, setoran Rp 750 rb bukan dilema. Akhir run 1 DP Anton terlampaui | Seimbangkan ulang harga, stok, tagihan, dan setoran | ⬜ |
| A7 | **Hapus mekanik takaran dikurangi diam-diam** (keputusan Pascal). Di prototipe masih ada: memberi ≥80% pesanan bisa lolos dengan bayaran penuh, peluang ketahuan 20% (40% saat Asep live), catatan harian "skim", kartu Asep "jangan sampai takaranmu masuk kamera" | — | Hapus dari kode. Memberi kurang selalu ketahuan, bayar sesuai yang diterima, Kepuasan − | ✅ |

## B. Onboarding dan kejelasan

| # | Masalah | Usulan awal | Status |
| --- | --- | --- | --- |
| B1 | **Integritas dan Kepuasan tidak pernah dijelaskan** (catatan Pascal) | Petugas Agrinanas menjelaskan Integritas ("habis = dipecat"), Pak Kades menjelaskan Kepuasan ("habis = didemo"). Bar di HUD berkedip saat disebut | ✅ |
| B2 | **Kas Kopdes dan Kas Pribadi tidak jelas** (catatan Pascal). Kas Pribadi tidak terlihat di HUD, di layar malam keduanya bercampur, jadi keputusan soal uang pribadi tidak jelas | HUD dua chip 🏪 Kas Kopdes dan 👛 Kas Pribadi (muncul setelah Anton, angka disingkat). Layar malam dipisah jadi Buku Kas Kopdes dan Kantong Pribadi, "sisihkan dikit" jadi baris pindah 🏪 → 👛. Efek di popup selalu memakai ikon dompet. Dijelaskan petugas (hari 1) dan Anton (hari 3). Perlu mockup | ✅ |
| B3 | "Ketuk → untuk lanjut" tidak jelas maksudnya tombol merah, bukan kotak dialog | Kotak dialog tamu juga bisa diketuk untuk lanjut, atau teksnya menyebut tombol panah merah | ✅ |
| B4 | Cara menunjuk aturan diajarkan setelah kasus pertama (Bu Tejo 8 kg) | Pak RT datang sebelum Bu Tejo, atau Bu Tejo menunggu sampai diajari | ✅ |
| B5 | Asep memperkenalkan diri di tengah hari 10, padahal sudah bekerja sejak pagi | Asep jadi tamu pertama di hari 10 | ⬜ |
| B6 | Petugas bilang "kontrak 30 hari", prototipe cuma 10 hari | Biarkan 30 hari, tapi layar akhir prototipe menyebut "Bersambung" | ⬜ |
| B7 | Label "Minta gratis" untuk pembeli yang minta bayar nanti (mulai hari 5) | Label "Bayar nanti" untuk kasbon, "Minta gratis" untuk gratis | ✅ |
| B8 | Ancaman ormas di penolakan pertama tidak terasa punya akibat | Beri isyarat bahwa mereka akan kembali, misalnya catatan harian atau entri Catatan | ⬜ |
| B9 | **Buku aturan tidak jelas** (catatan Pascal): fungsinya dan cara menunjuk aturan tidak dijelaskan lebih awal, tab Harga tidak relevan, dan isinya bukan cuma aturan | Ganti nama jadi **Buku harian** dengan tab Aturan, Catatan, Pegawai (tab Harga dihapus). Pak Kades menjelaskan di hari 1, Pak RT mempraktikkan di hari 3 sebelum kasus pertama. Lihat design.md | ✅ |
| B10 | **Catatan baru tidak terlihat** (catatan Pascal) | Titik merah atau angka di atas tombol kuning saat ada catatan atau perubahan pegawai baru. Tamu awal menyuruh mengecek ("Coba dicek catatannya, Pak") | ✅ |
| B11 | **Nama hari dan tanggal membingungkan** (catatan Pascal) | Selalu pakai nomor hari: "hari 4", "DP hari 14". HUD tanpa nama hari | ✅ |
| B12 | **Batas aturan berubah-ubah tanpa alasan** (catatan Pascal) | Progres lewat aturan baru. Aturan lama tidak berubah, kecuali ada cerita sehari sebelumnya. Hapus aturan "angka batas berubah tiap hari" | ✅ |

## C. UI dan tata letak

| # | Masalah | Usulan awal | Status |
| --- | --- | --- | --- |
| C1 | Waktu sabar pembeli jalan terus saat popup Siapkan terbuka. Pembeli pergi tanpa terasa, lalu barang di meja bisa terserahkan ke pembeli berikutnya yang minta gratis | Bekukan waktu saat popup terbuka. Saat pembeli pergi, tampilkan kartu "X pergi" yang harus diketuk dulu | ✅ |
| C2 | Modal buku aturan di tengah layar dan bergeser saat ganti tab. Tab Catatan muncul dan hilang, posisi tab lain ikut pindah. Salah ketuk mengenai ✕ | Modal menempel di atas dengan tinggi tetap, tab tidak berpindah posisi | ✅ |
| C3 | Di popup gaji, "Kasih amplop" muncul di posisi tombol "Terima" (hari 10), jadi tidak sengaja menyuap | Tombol utama selalu di posisi yang sama, opsi berisiko dipisah dan diberi warna lain | ✅ |
| C4 | Saat telur ditambah (hari 8), tombol panah naik dan kepala karakter terpotong | Posisi counter dan tombol tetap berapa pun jumlah barisnya | ⬜ |
| C5 | Rak telur makin penuh telur retak (8 dari 10 di hari 9). Tanda retak terlalu kecil | Tombol "Buang retak" atau rak diganti tiap pesanan. Tanda retak lebih besar dan kontras. Header popup menampilkan sisa pesanan | ✅ |
| C6 | Baris tagihan malam bisa tercentang atau terlepas karena ketukan nyasar saat layar berganti | Jeda singkat sebelum layar malam bisa diketuk, atau toggle hanya lewat kotak centang | ⬜ |
| C7 | Tombol debug menutupi konten di banyak layar | Pindahkan ke pojok yang kosong atau sembunyikan di balik ketukan panjang | ✅ |
| C8 | Stempel hasil menutupi teks dan tombol, kadang terpotong di tepi | Posisikan stempel di area toko | ⬜ |
| C9 | Tombol "Main lagi" terpotong di layar tamat | Layar tamat bisa di-scroll atau tombolnya menempel di bawah | ⬜ |

## C2. Alur siang (keputusan Pascal)

| # | Keputusan | Status |
| --- | --- | --- |
| F1 | Petugas Agrinanas di hari gajian selalu jadi tamu pertama, tidak muncul di tengah | ✅ |
| F2 | Setoran juga jadi tamu pertama, dan diingatkan lewat grup WA sehari sebelumnya | ✅ |
| F3 | Hapus mekanik toko tutup di tengah hari | ✅ |
| F4 | Paling banyak 8 pengunjung per hari, termasuk tamu cerita | ✅ |

## D. Bug

| # | Bug | Langkah | Status |
| --- | --- | --- | --- |
| D1 | Kelebihan tuang tetap dicap PAS dan Integritas +2 | Hari 3, pesanan 2 L, tuang 2,5 L | ✅ |
| D2 | Error console `<rect> attribute height: A negative value` | Buka popup tuang minyak | ✅ |
| D3 | Barang gratis ke ormas tidak masuk hitungan "Barang gratis" | Hari 6, beri beras ke ormas, lihat ringkasan | ✅ |
| D4 | Tombol "Matikan lampu" mati tanpa penjelasan saat kas setelah bayar negatif, dan uang ditulis "Rp -27.500" | Kas rendah setelah setoran penuh | ✅ |
| D5 | HUD uang tidak sama dengan layar tamat | Selesaikan hari 10 | ⬜ |
| D6 | Teks bertentangan: "gaji masih diproses" di layar tamat dan "gaji belum cair" di catatan hari gajian. Laporan gaji hanya mengecek status kebersihan saat itu. WA "takarannya pas" muncul walau Bu Tejo tidak datang | — | ✅ |
| D7 | Dialog ganda saat menunjuk batas beras ke Bu Tejo ("Ya udah deh. Ya udah, beras 5 kg aja.") | Hari 3 | ✅ |
| D8 | Pegawai kadang tidak menyiapkan pesanan setelah pembeli sebelumnya pergi (belum pasti bisa diulang) | Hari 9, Mbah Wati pergi, Mbah Karto datang | ⬜ |
| D9 | Sisa kode ormas lama (tagihan uang keamanan malam) tidak terpakai | — | ✅ |
| D10 | "Dua pria berjaket ormas" digambar satu sprite | — | ⬜ |

## E. Konten

| # | Masalah | Status |
| --- | --- | --- |
| E1 | Dialog dan catatan harian cepat berulang (Pak RT "saya yang usulkan", Mbah Karto "anaknya siapa", endorse Gilang 3 hari berturut-turut, catatan tangki air dan Pak Ujang) | ⬜ |
| E2 | Dialog tidak cocok dengan pesanan (Teh Euis "mau goreng banyak" tapi beli 1 L, Mbah Wati "beli sedikit saja" tapi beli banyak) | ⬜ |
| E3 | Layar tamat menyebut Teh Imas sebagai fitur versi lengkap, padahal sudah ada | ✅ |

## F. Balancing uang (ditampung, belum diterapkan)

Dihitung dari antrean pembeli game sendiri, tanpa memainkan. 300 sampel per hari untuk hari 1–10, 2.000 simulasi 30 hari. Hari 11–30 diasumsikan sama seperti hari 10. Asumsi: pemain jujur, semua pembeli dilayani pas, semua tagihan dibayar.

**Kas Kopdes**
- Pendapatan per hari: hari 1–2 ±155rb, hari 3 ±287rb, hari 4–6 160–220rb, hari 7–10 240–270rb.
- Pengeluaran per hari: listrik 25rb + kebersihan 10rb + 30rb per pegawai, jadi 35rb (hari 1), 65rb (2–3), 95rb (4–6), 125rb (7–9), 155rb (10+).
- Setoran 750rb tiap 7 hari. Setelah hari 10, sisa bersih sekitar 55rb per minggu. Peluang kas tidak cukup saat setoran 1,7%.
- Sisihkan dikit (350rb per minggu) bertabrakan dengan setoran. Pertahankan, ketegangan ini bagus.
- Setoran sebaiknya tetap 750rb. Kalimat Pak Kades "minggu depan naik sedikit" cukup jadi lelucon.

**Kas Pribadi**

| # | Usulan | Status |
| --- | --- | --- |
| F1 | Gaji pokok manajer 600rb → **400rb**, bonus 200rb → **150rb**, potongan tetap 100rb. Gaji per gajian 550 / 400 / 300rb | ✅ |

Alasan: dengan 600/200rb, pemain jujur sudah punya 1,4–1,85jt di hari 14, jauh di atas DP Anton 1jt, jadi sisihkan dan pinjol tidak menggoda. Dengan 400/150rb, sampai hari 14:

| Kerja online | Tanpa bonus | 1× bonus | 2× bonus |
| --- | --- | --- | --- |
| 0× | 800rb ❌ | 950rb ❌ | 1,10jt ✅ |
| 2× | 920rb ❌ | 1,07jt ✅ | 1,22jt ✅ |
| 3× | 980rb ❌ | 1,13jt ✅ | 1,28jt ✅ |
| 4× (maks) | 1,04jt ✅ | 1,19jt ✅ | 1,34jt ✅ |

Kerja online maksimal 4 malam sebelum hari 14 (mulai hari 6, wajib tidur sesudahnya), bisa berkurang kalau pegawai bolos dan opsi malam terkunci.

| # | Catatan terkait | Status |
| --- | --- | --- |
| F2 | Pegawai yang sudah mundur tidak mengunci opsi malam, padahal pemain menyiapkan barangnya sendiri. Samakan dengan pegawai bolos? | ✅ |
| F3 | ~~Beri risiko pada kerja online~~ Dibatalkan: kerja online adalah opsi jujur. Harganya sudah berupa waktu (malam berikutnya wajib tidur, maksimal 4× sebelum hari 14, bersaing dengan silaturahmi, terkunci kalau pegawai bolos). Hitungan F1 sudah menganggap kerja online bagian dari jalan jujur | ❌ dibatalkan |
| F4 | **Setoran 750rb → 650rb** dan **kas awal 300rb → 100rb** | ✅ |

Alasan F4 (3.000 simulasi 30 hari per skenario, hari 4 termasuk bayaran Bu Sumi dan Pak Darto):
- Dengan setoran 750rb, sisa bersih setelah setoran hanya ±48rb per minggu, sehingga pemain jujur yang melayani 90% pesanan punya risiko gagal setor ±44%. Terlalu berat.
- Kas awal hampir tidak memengaruhi setoran pertama (penjualan 6 hari pertama sudah ±850rb). Fungsinya hanya membayar tagihan hari 1 dan jadi bantalan jangka panjang.
- Dengan setoran 650rb dan kas awal 100rb: jujur 100% aman (0%), jujur 90% gagal setor ±11%, sisihkan tiap malam tanpa tengkulak ±30%, sisihkan plus tengkulak aman. Kas setelah setoran hari 7 sekitar 412rb, kas akhir hari 30 (jujur) sekitar 1,28jt.

| F5 | **Integritas**: mulai 30 (sebelumnya 70); layani pas 0; menegakkan aturan (tunjuk batas, tolak kasbon/gratis) +1; setiap pelanggaran (kasbon, gratis, lewat batas, jual tengkulak lewat batas) −8; sisihkan dikit −3 per malam (hati nurani, tetap tidak ketahuan); setoran: **setor penuh +5**, setor setengah −15, setor semua sisa kas −25, tolak bayar −40. Tanpa batas kenaikan harian. Integritas dan Kepuasan sama-sama mulai 30 | ✅ |

Simulasi F5 (Integritas mulai 30, nilai tengah hari 7/10/15/20/30; pemain tidak kasih kasbon/gratis kecuali cerita):

| Tipe pemain | Integritas | Ending dari Integritas |
| --- | --- | --- |
| Jujur | 41 / 50 / 68 / 85 / 100 | Pahlawan terbuka |
| Jujur + Mbah Inah dikasih | 33 / 43 / 60 / 78 / 100 | Pahlawan terbuka |
| Sisihkan tiap malam | 33 / 33 / 35 / 38 / 41 | 67% di bawah 45 (Papua) |
| Sisihkan + tengkulak seminggu sekali | 33 / 26 / 28 / 22 / 11 | Papua, 14% habis |
| Sisihkan + sekali gagal setor | 33 / 32 / 32 / 34 / 30 | 86% Papua |

Catatan: dengan mulai 30, sisihkan −3 membuat pemain yang hanya menyisihkan (tanpa dosa lain) kebanyakan dimutasi ke Papua. Kalau mau sisihkan saja masih Mengabdi, pakai −2 (nilai hari 30 ±64, 5% di bawah 45).
Bonus setor penuh +5 (simulasi gabungan F5+F6, mulai 30/30): Integritas pemain jujur 38 / 48 / 70 / 88 di hari 7/10/15/20 (tanpa bonus 33 / 42 / 60 / 77), jadi Integritas tidak tertinggal terlalu jauh dari Kepuasan. Sisihkan tiap malam: 82% Mengabdi, 17% Papua. Suka kasih lebih (30% pembeli): 69% Pahlawan, 29% Mengabdi. Bonus +8 atau lebih membuat dosa kecil tertutup lagi.
Kasih barang ke ormas: **tetap −4** untuk sekarang. Perlu balancing ulang nanti karena bisa terkena penalti dobel: barang yang dikasih ke ormas memakai stok untuk pembeli, jadi pembeli berikutnya bisa kehabisan barang dan Kepuasan ikut turun.

| F6 | **Kepuasan** mulai 30 (sebelumnya 70), dan tabel efek per pilihan di bawah | ✅ |

| Pilihan | Integritas | Kepuasan |
| --- | --- | --- |
| Kasih kurang | 0 | −2 |
| Tegakkan batas | +1 | 0 |
| Layani pas | 0 | +2 |
| Kasih lebih (masih di bawah batas) | −2 | +3 |
| Kasih melebihi batas | −8 | +3 |
| Tolak kasbon/gratis | +1 | −2 |
| Kasih kasbon atau gratis (disamakan; kasbon non-cerita tidak pernah dibayar) | −8 | +4 |
| Silaturahmi (malam) | +1 (sebelumnya +3) | +3 (sebelumnya +5) |
| Listrik nunggak (per pagi) | 0 | −5 (tetap) |
| Kebersihan nunggak (per pagi) | 0 | −3 (tetap) |

Event cerita tetap: Mbah Inah ditolak −8, ormas ribut −8, Kang Dedi ingkar −7, WA setelah tengkulak −4, Bu Sumi bayar +3.

Simulasi F6 (Kepuasan mulai 30, hari 3/7/10/15/20/30):

| Tipe pemain | Kepuasan | ≥75 di hari 30 |
| --- | --- | --- |
| Jujur rapi, malam kerja online | 52 / 69 / 77 / 81 / 85 / 93 | 88% |
| Jujur rapi, malam silaturahmi | 52 / 72 / 86 / 96 / 100 / 100 | 100% |
| Jujur, 10% salah takar | 48 / 57 / 61 / 59 / 59 / 55 | 14% (Mengabdi) |
| Jujur, 10% salah takar, silaturahmi | 48 / 60 / 70 / 74 / 81 / 92 | 79% |

Pilihan malam jadi bermakna: kerja online untuk uang, silaturahmi untuk Kepuasan.

Silaturahmi Integritas +1 (bukan +3) supaya tidak menghapus penalti sisihkan −3: pemain yang menyisihkan tiap malam sambil rajin silaturahmi berakhir Mengabdi (±57 Integritas di hari 30), bukan Pahlawan. Pemain jujur tetap Pahlawan.

Secara flavour, pembeli yang dapat lebih selalu lebih senang daripada yang dilayani pas: pas +2, lebih di bawah batas +3, lebih di atas batas +3. Harganya ada di Integritas (−2 dan −8).

## Yang dinilai bagus (pertahankan)
- Humor lokal: "Kecuali RT", "Petugas hati?", Pak Ujang.
- Akibat yang terasa: Mbah Inah masuk puskesmas, Bu Sumi melunasi plus tip, grup WA mengeluh setelah tengkulak.
- Aturan berganti tiap hari dan pegawai yang mengikuti pembeli, memberi rasa *Papers, Please*.
- Stempel hasil dan angka ± di HUD.
- Pixel art rapi, buku kas malam enak dibaca.

## Simulasi ending hari 10 (5 Des 2026, dikoreksi: tanpa sidak)

Angka balancing terbaru, mulai Integritas 30 / Kepuasan 30, 2000 run per gaya main. Batas ending: Teladan I≥75 & K≥75, Aman I≥45 & K≥45 (setoran tidak macet). Kunjungan petugas hari 5 dan 10 hanya gajian, tidak menambah Integritas. Kode `sidak()` yang tidak terpakai sudah dihapus.

| Gaya main | I hari 10 | K hari 10 (p10–p90) | Teladan / Aman / Waspada / Game over |
|---|---|---|---|
| Jujur kaku (tolak semua, tanpa silaturahmi) | 89 | 49 (40–57) | 0 / 73 / 27 / 0 |
| Jujur + bantu Mbah Inah + silaturahmi | 91 | 68 (60–77) | 17 / 83 / 0 / 0 |
| Jujur, 10% salah takar + Inah + silaturahmi | 87 | 57 (46–67) | 1 / 92 / 7 / 0 |
| Baik hati (kasih lebih 30%, semua kasbon) | 27 (13–42) | 100 | 0 / 6 / 93 / 1 |
| Jujur + Inah + silaturahmi + sisihkan tiap malam | 73 | 69 (60–77) | 0 / 100 / 0 / 0 |
| Korup (sogok, lewat batas 30%, sisihkan, tengkulak, ormas) | 54 (45–57) | 68 (59–77) | 0 / 96 / 4 / 0 |

Temuan: Integritas pemain jujur tetap tinggi (87–91), Kepuasan yang jadi penentu Teladan. Gaya korup masih dapat Aman 96%.

## Bersih-bersih kode (5 Des 2026)

Dihapus karena tidak pernah terjadi di prototipe: sidak, ormas bawa massa (Kepuasan −8), kartu "Toko tutup lebih awal", flag `kasihOrmas`/`korup`/`tolakSetor`, 9 dialog tamu lama (anton3, dinas7, gilang5, kab4, kab5, kades4, rt1, rt3, sumi6), 6 fungsi kosong atau tak terpanggil, dan isian state yang hanya ditulis (asepLive, closeReason, daySkim, demoToday, kulakan, ovr, returned, taken). Pak Darto hari 8 (peringatan tengkulak) dipasang lagi sebagai tamu terakhir hari 8.

## Bug dari playtest (5 Des 2026)

Dua playtest oleh agent: satu bebas (boleh baca kode), satu ketat (hanya layar). Hasil analisis:

Sudah diperbaiki:
- ✅ P1. Stok telur naik turun: telur retak di rak ikut terhitung padahal sudah dikembalikan ke stok. Sekarang hitungan rak hanya telur utuh.
- ✅ P2. Kotak ketiga di meja terpotong (menyembunyikan "(1 retak)"). Kalau lebih dari 2 kotak, meja jadi 2 baris dengan kotak kecil.
- ✅ P5. Hint hari 7 "Sore nanti Pak Kades datang" → "Pak Kades datang hari ini".
- ✅ P6. Catatan malam "DP Anton paling lambat hari 14" → "dibayar hari 14".
- ✅ P7. Teks tengkulak "Koh Somad" → Haji Asim.
- ✅ P8. Kartu pagi "Sekitar n pengunjung" dan label x/y sama-sama menghitung semua pengunjung: pembeli, tamu, pegawai, ormas, tengkulak. Semua papan nama menampilkan x/y (tamu: "tamu · 3/8").
- ✅ P22. Telur yang dibatalkan dari meja sekarang balik ke rak (utuh dan retak), bukan ke gudang. Berlaku juga saat pembeli pergi dan saat tunjuk aturan kontan.
- ✅ P23. Rak/gudang telur disederhanakan: satu inventori, rak hanya visual, telur retak cuma hiasan (tidak bisa diketuk), aturan dan penalti telur retak dihapus. Menggantikan P1 dan P22.
- ✅ P12. Saldo di HUD saat malam ikut berubah sesuai centang tagihan dan sisihkan.

Belum:
- P3. Alasan hasil layanan (`S.report`) tidak pernah ditampilkan, sumber banyak kebingungan.
- P4. Ending menulis "Bertahan 11 hari".
- P9. Kartu pegawai pagi tertutup tombol Buka toko kalau kartu banyak.
- P10. Stempel OK menimpa "Meja kosong".
- P11. Font pixel: C terbaca O, G terbaca B ("Oatatan", "Ouou", "Bilang").
- P13. Bar Integritas/Kepuasan tanpa angka atau garis 45/75.
- ✅ P14. Centang ✓ di meja dihapus. Kotak barang di meja selalu pakai ukuran kecil (tidak berubah saat meja penuh).
- P15. Kartu "DP Anton: 660rb / 1jt" terbaca seperti gaji dipotong untuk DP.
- P16. Petugas hanya cek tagihan hari itu, bukan 5 hari terakhir.
- P17. Utang warga dihapus setelah gosip WA, pemain tidak menghubungkan.
- P18. Tuang minyak 1 L/detik tanpa toleransi (2,95 dihitung kurang).
- P19. "Ketuk → untuk lanjut" dikira ketuk layar.
- P20. Sapaan pembeli tidak cocok dengan pesanan (Teh Euis "minyak" saat beli beras).
- P21. "Kontrak 30 hari" di prototipe 10 hari.
- Kritik desain: hari 4+ cuma ketuk panah, uang tidak menekan, Kepuasan pemain jujur tertahan, dialog acak berulang.

## Penilaian dua dimensi (5 Des 2026) ✅

Semua transaksi di meja dinilai di dua dimensi: Integritas (melanggar −2 / tidak +1 / tolak permintaan sah 0) dan Kepuasan (semua +1 / sebagian −1 / tidak dapat −2). Kasbon = gratis; hanya event cerita yang membayar. Stempel satu kata dengan warna (PAS, KURANG, DITOLAK, MELANGGAR, DIBATASI). Kiriman stok bertahap: hari 1–2 semua permintaan ×1,25+1, hari 3–5 pembeli bayar ×1,25+1, hari 6+ (minyak langka) ×1,1+1. Tengkulak tetap terima apa saja (dalam kuota PAS, lewat kuota MELANGGAR, tolak DITOLAK biru). Amplop Dedi −2. Pembeli pergi −2. Kemungkinan perlu simulasi ulang batas ending.

## Gaji pegawai tidak dibayar: hapus "Telat" (5 Des 2026) ✅

Keputusan Pascal, sudah dikoding. Mekanik lama (1× telat, 2× bolos, 3× mundur) diganti:

| Gaji belum dibayar | Status besok |
| --- | --- |
| 1× | **Bolos** (langsung, tidak ada lagi "telat") |
| 2× | Bolos |
| 3× | Mundur |

- Berlaku untuk Mbak Rini, Teh Imas, dan Asep.
- **Pak Ujang dikecualikan:** tidak pernah masuk dan tidak pernah mundur. Akibat tidak digaji tetap seperti sekarang (mengadu ke Om Kades, Kepuasan −4).
- Akibat bolos tetap sama: barangnya disiapkan sendiri dan malamnya capek (hanya bisa tidur).

Yang ikut terdampak saat implementasi:
- `startDay()`: status `telat` dan logika "datang setelah dua pembeli" (`staffAt`) dihapus.
- Label "Telat" di layar pagi, tab Pegawai, dan dokumen (`prototype-scope.md` bagian Tab Pegawai, `design.md`).
- Asep live (hari 11+): kamera hanya ada kalau Asep hadir. Asep bolos sejak 1× tidak digaji, jadi tidak ada kasus "live setelah telat".
- Pegawai bolos sudah mengunci opsi malam. Mulai sekarang ini terjadi sejak 1× tidak digaji, jadi tidak menggaji pegawai jauh lebih terasa.

## Debug: lompat ke hari 11 (5 Des 2026) ✅

Tombol debug **"Ke hari 11"** membuat state seolah hari 1–10 sudah dimainkan dengan jujur: Kas Kopdes Rp 600rb, Kas Pribadi Rp 950rb (dompet sudah tampil), Integritas dan Kepuasan 60, sudah kenal Anton (catatan DP hari 14), kerja online, silaturahmi, dan sisihkan dikit sudah terbuka, buku harian dan tab Pegawai aktif, semua pegawai digaji, dan ormas sudah ditolak sekali di hari 6 (jadi menolak ormas hari 11 = penolakan ke-2, besok dipalak Rp 150rb).

## Debug: mundur 1 hari (5 Des 2026) ✅

Tombol debug **"Mundur 1 hari"** memulihkan state di awal hari sebelumnya (snapshot disimpan di memori setiap pagi, sama seperti simpanan otomatis). Kalau snapshot hari itu tidak ada (misalnya setelah "Ke hari 11" atau setelah halaman dimuat ulang), hanya nomor harinya yang dimundurkan dan state lain tetap.

## Balasan kartu keputusan terlalu cepat hilang (5 Des 2026) ✅

Pesan pelunasan Anton hari 14 hilang dalam 1,5 detik, jadi pemain tidak tahu ada pelunasan Rp 2jt hari 21. Sekarang semua balasan setelah kartu keputusan menunggu ketukan "→" (bisa beberapa kalimat, dengan penghitung 1/3). Balasan Anton setelah DP dipecah jadi tiga kalimat, dan catatan pelunasan memberi titik merah di buku harian.

## Tampungan 5 Des 2026: setoran jadi kriteria evaluasi petugas ke-4 (sudah diimplementasi)

- Gajian petugas sekarang menilai 3 hal (pelanggaran, listrik/kebersihan, gaji pegawai). Tambah kriteria ke-4: **setoran ke Pak Kades**.
- Hanya dinilai di gajian yang 5 hari sebelumnya ada setoran: hari 10 (setoran 7), hari 15 (setoran 14), hari 25 (setoran 21). Gajian hari 20 tidak menyebut setoran.
- Setoran kurang → dihitung satu kegagalan (bonus gaji turun satu tingkat). Kalimat: "Setoran ke Pak Kades kemarin kurang, Pak. Pusat nanya." Setoran penuh: "Setoran minggu ini lancar."
- Flag `kurangSetor` tetap membatalkan Teladan; setoran kurang **tidak** masuk selisih kas.
- Status: dicatat, belum diimplementasi (berlaku juga untuk prototipe hari 10 dan 15).

## Tampungan 5 Des 2026: tengkulak dan aturan "Dilarang beli untuk dijual lagi"

- Masalah: mulai hari 12 aturan dijual lagi berlaku, tapi Haji Asim (hari 13, 20, 27) masih diperlakukan seperti hari 9. Tunjuk aturan `jual` ke dia hanya memunculkan kalimat umum, dan jual dalam batas dicap PAS. Tidak konsisten dengan Mang Acid/Ceu Odah.
- Keputusan (opsi A): mulai hari 12 tengkulak ikut aturan `jual`.
  - Tunjuk "Dilarang beli untuk dijual lagi" → DITOLAK biru, Integritas +1, Haji Asim pergi ("Sayang sekali. Saya coba desa sebelah.").
  - Jual berapa pun → MELANGGAR (Integritas −2, ×2 kalau Asep live). Hukuman WA Kepuasan −4 (≥3 unit) tetap.
  - Hari 9 tidak berubah (hanya batas per orang).
  - Kalimat datang hari 13+ bisa menyinggung aturan: "Aturan baru ya, Pak? Ah, siapa yang tahu. Saya bayar dobel."
- Status: sudah diimplementasi (hari 13, 20, 27).

## Paket balancing A (diterapkan 6 Des 2026)

**Masalah.** Playtest bot (±100 run penuh): Integritas pemain jujur mentok 100 di hari 12–13, Kepuasan di hari ~23. Sekitar 81% kenaikan Integritas datang dari transaksi biasa di meja, jadi amplop Bondan dan dosa lain tertutup dalam 1–2 hari. Uang tidak bermasalah.

### Perubahan

**Integritas dan Kepuasan di meja**
1. Integritas **+1 hanya untuk DITOLAK biru** (menolak penipu/kasbon, tengkulak, pedagang, klaim palsu). PAS dan DIBATASI jadi 0. Pelanggaran tetap −2 (live −4).
2. Kepuasan **DITOLAK biru −1** (sebelumnya 0).

**Pak Bondan**
3. Terima amplop **Integritas −4 (live −8)**, termasuk hari 8 (sebelumnya −2/−4).

**Setoran**
4. Opsi "Setor setengah" dihapus. Pilihannya:
   - Setor penuh: Integritas **+3** (sebelumnya +5).
   - Setor sebisanya (muncul kalau kas kurang, semua kas disetor): **−15** (menggantikan "Setor semua yang ada" −25).
   - Tolak bayar: **−30** (sebelumnya −40).

**Anton dan antrean**
5. Transfer terakhir Anton **800rb** (sebelumnya 1jt). Pelunasan tetap 1,5jt.
6. Antrean **maksimal 8** pengunjung, termasuk pengambil titipan "bayar duluan" (sekarang bisa 9).

**Ending**
7. **Teladan:** I>75, K>75, tanpa selisih kas, setoran tidak pernah kurang, dan **tidak pernah terima amplop** (`flags.sogok`).
8. **Myanmar:**
   - Diselamatkan warga: **K>75** (sebelumnya K>80).
   - KBRI: **I>80, tanpa selisih kas, tidak pernah terima amplop** (sebelumnya I>80 dan tanpa selisih). Simulasi 18 run pemain bersih (pinjol + Anton, 7,5% salah hitung): I saat berangkat 60–100, 11/17 lolos KBRI (I>90 hanya 6/17). Tetap I>80 karena pemain yang ikut Anton hampir pasti juga Sisihkan atau terima amplop Bondan, dan itu sudah menutup jalur KBRI.
   - Urutan cek tetap: warga → KBRI → disekap.
9. **Epilog Bondan** (halaman 2, ending Aman dan Papua): kalau pernah terima amplop, baris Bondan diganti **"Pak Bondan diwawancarai petugas: \"Manajernya kooperatif.\""**. Kalau tidak, baris lama tetap. Tidak ada varian ending baru.

**Tetap:** modal 100rb, listrik 25rb, kebersihan 10rb, setoran 650/700/750/800rb, urunan atap (kuat by design), silaturahmi Integritas +2 Kepuasan +2, kartu Mas Rendy hari 28.

**Sudah diterapkan terpisah (6 Des):** listrik nunggak Kepuasan −3 (sebelumnya −5), label silaturahmi "Integritas +2, Kepuasan +2".

Saat implementasi: perbarui `CLAUDE.md`, `design.md`, dan `dialog.md` (epilog, kartu setoran, kartu Bondan).

### Hasil simulasi

Paket A dengan salah hitung pemain 7,5%, Bondan masih −5/−10 (perlu simulasi ulang dengan −4/−8):

| Profil | I akhir | K akhir |
| --- | --- | --- |
| Jujur, tidur saja | 74–91 | 59–77 |
| Jujur + silaturahmi | sekitar 98–100 | 67–86 |
| Jujur + silaturahmi + urunan | 98–100 (≈80 di hari 21) | 96–100 |
| Terima amplop Bondan 3–4× | 63–68 | 99–100 |
| Terima amplop Bondan 8× | dipecat hari 26 | – |

- **Myanmar:** pemain bersih (pinjol + Anton saja) berangkat 3/4, KBRI 2/3 dengan batas lama I>80. K saat berangkat 20–39, jadi jalur warga jarang. Pemain yang Sisihkan selalu disekap.
- **Uang:** utang terberat (2,25jt) bisa ditutup pakai Kas Kopdes kalau pemain nekat (jual ke tengkulak, tidak bayar tagihan malam 25–27, kerja online): 6/6. Pemain sopan sekitar separuh. Sesuai desain.

### Opsi yang ditolak
- Integritas +0,5 per menegakkan aturan, batas kenaikan per hari (membingungkan di UI).
- Bonus harian tanpa pelanggaran (salah klik terlalu mahal).
- Antrean 7, biaya naik, setoran naik (pemain jujur sering gagal setor).
- Varian ending "nyaris Teladan" (terlalu rumit).

## Tampungan 6 Des 2026: kartu "Asep live" tiap pagi (diputuskan tetap tiap hari)

- Masalah: selama Asep digaji, kartu pagi "Asep live hari ini. Setiap pelanggaran, Integritas berkurang 2× lipat." muncul setiap hari dari hari 11 sampai 29, jadi terasa seperti noise.
- Usul: kartu hanya muncul saat status berubah: hari pertama live (hari 11), live lagi setelah sempat tidak live, berhenti live, atau Asep bolos/mundur. Badge live di layar siang tetap jadi pengingat harian.

## Simulasi 6 Des 2026: jalur Anton setelah paket A

Bot jujur di meja, salah hitung 7,5%, kerja online tiap 2 malam kalau uang kurang.

- **Pinjol pertama tidak wajib (by design, cuma perkenalan).** Kas Pribadi pagi hari 14 Rp 1,04–1,22jt, DP Rp 1jt bisa dibayar sendiri (12/12). Pinjol kedua (hari 21) yang wajib: tanpa itu pelunasan Rp 1,5jt kurang Rp 100–560rb. Dengan pinjol kedua 11/12 lunas.
- **Berangkat (pemain bersih):** 18 run, 17 berangkat hari 27. I saat berangkat 60–100, K 10–63. Dengan KBRI I>80: 11/17 KBRI, sisanya disekap. Jalur warga (K>75) tidak pernah tercapai karena malam habis untuk kerja online dan uang habis untuk Anton.
- **Bayar Anton 2× lalu batal (hari 24):** 18/18 mutasi Papua. Hari 28 pinjol Rp 1,125jt dibayar pakai Kas Kopdes, Kas Pribadi habis duluan, selisih Rp 0,6–0,97jt tidak bisa ditutup dalam 2 malam. Tidak bayar tagihan malam tidak membantu (tagihan dari Kas Kopdes). Diterima sebagai desain: Kas Kopdes = jebakan.

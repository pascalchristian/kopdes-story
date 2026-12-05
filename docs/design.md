# Kopdes Story: dokumen desain

Status: prototipe di `index.html` mencakup hari 1–10 dan mengikuti [`prototype-scope.md`](prototype-scope.md). Bagian bertanda **(rencana)** yang belum ada di scope itu (twist harian, pinjol, tagihan Anton, ormas kunjungan 2–5, hari 11–30) belum diterapkan. Story event dan jadwal 30 hari ada di [`story-events.md`](story-events.md). Daftar karakter ada di [`characters.md`](characters.md).

## Premis

Kamu manajer Koperasi Desa Merah Putih di Desa Sukamundur, desa terpencil. Setiap hari kamu melayani antrean warga di meja kasir, menegakkan aturan Agrinanas yang berganti tiap hari, lalu membayar tagihan di malam hari. Gaji manajer selalu "masih diproses".

- **Gaya:** pixel art ala Kairosoft, satire jenaka berbasis meme kopdes.
- **Loop:** sempit dan ditulis tangan per hari, ala *Papers, Please*.
- **Platform:** HP, portrait, layar sentuh.

## Meter

| Meter | Fungsi | Catatan |
| --- | --- | --- |
| Kas Kopdes | Untuk setoran ke Pak Kades | Ditulis singkat di HUD (misalnya "Rp 1,24 jt") |
| Kas Pribadi | Untuk kabur ke luar negeri | Tersembunyi di HUD. Prototipe: terbuka saat Anton datang (hari 9). Rencana: Anton datang hari 3 dan memberi target tiket, gaji pertama masuk hari 5 |
| Integritas | HP bar: habis = ending *Viral* | Naik saat menegakkan aturan, turun saat melanggar |
| Kepuasan | HP bar: habis = ending *Didemo Warga* | Naik saat warga senang, turun saat ditolak atau tagihan desa nunggak |

Sumber Kas Pribadi (rencana): gaji, kerja online, sisihkan dikit, hadiah dan sogokan. Lihat [`story-events.md`](story-events.md).

Hal lain (budi ke Kades, penolakan pungli, siapa yang pernah diberi gratis) dicatat sebagai story flag, bukan meter.

## Prinsip: semua yang baru dikenalkan tamu

Tidak ada teks tutorial. Setiap mekanik, aturan, pegawai, barang baru, atau opsi malam yang baru dikenalkan oleh **tamu sehari sebelumnya**. Tamu ngobrol 2–3 halaman (termasuk alasan lucunya), lalu yang baru itu berlaku mulai besok atau malam itu. Pemain selalu punya jeda satu malam untuk bersiap: bayar gaji, sisihkan kas, atau tidak.

**Petugas Agrinanas** adalah satu karakter dengan banyak peran: tutorial hari 1, mengumumkan aturan baru dan kiriman barang, serta datang tiap 5 hari untuk review dan gajian. Tidak ada karakter "inspektur" terpisah.

Contoh: petugas Agrinanas datang di hari 7, "Pak, besok ada kiriman telur. Tolong dijual." Besoknya telur mulai dijual. **(rencana)**

### Yang belum dikenalkan tidak boleh kelihatan

Pemain di awal tidak tahu akan ada pegawai, telur, gaji, atau kabur. Jadi UI hanya menampilkan apa yang sudah dikenalkan:

- **Hari 1 tanpa layar pagi.** Game langsung mulai dari siang, karena dua tamu tutorial (petugas Agrinanas, lalu Pak Kades) yang menjelaskan semuanya. Layar pagi muncul mulai hari 2.
- **Layar pagi hari-hari awal sederhana.** Tidak ada bagian pegawai sebelum pegawai pertama dikenalkan (Pak Kades hari 2, Mbak Rini masuk hari 3). Tidak ada kotak telur sebelum telur dikenalkan (hari 7, dijual mulai hari 8). Tidak ada baris target Anton sebelum Anton datang.
- **Siang:** baris Telur baru muncul hari 8. Tombol − + baru muncul di baris yang sudah ada pegawainya.
- **Buku harian:** tab Catatan muncul setelah catatan pertama (hari 2, utang Bu Sumi), tab Pegawai setelah pegawai pertama.
- **Malam:** baris gaji pegawai, Kas Pribadi, "sisihkan dikit", dan opsi malam selain tidur muncul setelah dikenalkan.
- **HUD:** cukup hari, Kas Kopdes, dan dua meter dari awal.

### Istilah

Hindari istilah teknis dan istilah yang membocorkan mekanik masa depan:

- **Jangan pakai "stasiun".** Sebut barangnya saja: minyak, beras, telur.
- **Jangan pakai "kerja sendiri" atau "kerjakan sendiri".** Di awal memang belum ada pegawai, jadi menyiapkan barang sendiri adalah kerja biasa. Tombol di baris barang cukup **"Siapkan"** (membuka popup tuang, timbang, atau ambil telur). Setelah ada pegawai, baris itu berganti jadi wajah pegawai dan tombol − +. Kalau pegawai bolos, tombolnya kembali jadi "Siapkan".
- Popup menyiapkan barang cukup diberi judul sesuai kegiatan: "Tuang minyak", "Timbang beras", "Ambil telur".

### Hari 1: dua tamu tutorial (rencana)

1. **Petugas Agrinanas** (tamu pertama): menjelaskan kontrak. Ada aturan dari Agrinanas (hari ini cuma layani sesuai permintaan pembeli), gajian tiap 5 hari, setoran tiap 7 hari sebesar Rp 650 ribu (angka masih bisa diatur), dan evaluasi di hari 30.
2. **Pak Kades** (tamu kedua): mengajari cara kerja toko. Ikuti aturan, taruh barang di meja lalu serahkan untuk dijual, dan tiap pagi ada kiriman stok dari gudang Agrinanas.

### Hari 30: langsung evaluasi (rencana)

Hari 30 tidak ada pagi, siang, atau tamu. Setelah malam hari 29, game langsung masuk layar evaluasi dan ending.

## Struktur hari

1. **Pagi (2 halaman):**
   - Halaman 1: grup WA warga dan papan aturan. Aturan yang berubah dari kemarin diberi tanda BARU. Kalau aturan lebih dari 4, aturan lama diringkas jadi satu baris yang bisa dibuka. Kotak WA yang menyusut di layar pendek, papan aturan selalu utuh.
   - Halaman 2, "Sebelum buka": stok kiriman hari ini (jumlah dan harga), kartu cerita kuning untuk momen baru (pegawai baru, barang baru), perkiraan pembeli plus kabar tamu, kabar pagi, dan status pegawai (Hadir, Telat, Bolos, Grup WA).
2. **Siang:** antrean pembeli dan tamu di meja kasir.
   - **Paling banyak 8 pengunjung per hari**, termasuk tamu cerita. Jangan sampai 10.
   - **Tamu penting selalu datang pertama:** petugas Agrinanas di hari gajian (5, 10, 15, 20, 25) dan Pak Kades di hari setoran (7, 14, 21, 28).
   - **Setoran diingatkan lewat grup WA sehari sebelumnya**, misalnya Pak Kades di hari 6: "Besok setoran perdana ya, Dik." 
3. **Malam:** catatan harian, buku kas, tagihan, dan satu kegiatan malam.

## Siang

### Layar

Dari atas ke bawah, setiap informasi punya satu tempat tetap:

1. **HUD:** hari, Kas Kopdes, dua meter. Perubahan angka muncul sebentar di sebelah meternya.
2. **Toko:** pembeli pixel di tengah.
3. **Kotak dialog:** papan nama, ucapan pembeli (bisa di-scroll), dan pesanan.
4. **Meja:** barang yang sudah disiapkan, tombol buku harian, dan tombol serahkan (→).
5. **Baris barang:** Minyak, Beras, Telur. Wajah staf (atau ikon barang), stok, dan tombol − angka +. Kalau pegawai tidak ada: tombol "Siapkan" yang membuka popup menyiapkan barang (tuang, timbang, atau ambil telur) dengan strip pesanan dan stok; setelah Taruh, popup tertutup sendiri. Nama staf tidak ditulis.

Layoutnya responsif: area toko menyusut lebih dulu (minimal 96 px), dialog, meja, dan baris staf tingginya tetap. Target terkecil 360×560.

### Alur per pembeli

1. Pembeli datang dan bicara. **Staf langsung menyiapkan barang sesuai permintaan pembeli**, termasuk jumlah yang melanggar aturan dan permintaan gratis.
2. Pemain menegakkan aturan dengan salah satu cara:
   - **Tunjuk aturan:** buka buku harian, ketuk aturan yang dilanggar. Pembeli mengubah pesanannya (misalnya "Ya udah, 3 kilo aja") dan staf ikut menyesuaikan. Bisa diulang untuk beberapa aturan.
   - **Ubah jumlah sendiri** dengan tombol −/+. Tidak ada penalti selama hasilnya benar.
3. Tekan → untuk menyerahkan. Reaksi pembeli muncul di kotak dialog, meja diberi stempel (PAS, OK, DITOLAK, MELANGGAR), lalu pembeli berikutnya masuk.

Menunjuk aturan yang tidak relevan hanya membuat pembeli bingung. Nanti ada hari yang mewajibkan tunjuk aturan, tapi tidak di awal.

### Penilaian dua dimensi (diterapkan)

Semua transaksi di meja dinilai dengan dua pertanyaan yang sama, termasuk kasbon, ormas, tengkulak, dan klaim sudah bayar. Tidak ada penilaian khusus per event.

- **Integritas (ada aturan dilanggar?):** melanggar −2 (sekali per kunjungan); tidak melanggar +1 (transaksi biasa, atau permintaan melanggar yang ditolak); permintaan sah yang tidak dikasih apa-apa 0.
- **Pelanggaran:** lewat kuota, memberi lebih dari pesanan (aturan "Kasih sesuai pesanan" berlaku sejak hari 1), atau memberi tanpa bayar setelah wajib kontan (hari 3+). Sebelum hari 3 memberi gratis tidak melanggar.
- **Kepuasan (sesuai permintaan?):** dapat semua +1 (termasuk yang lewat kuota atau gratis), dapat sebagian −1 (kecuali dibatasi tepat sesuai aturan: 0), tidak dapat apa-apa atau pergi karena kelamaan −2 (DITOLAK biru, yaitu menolak minta gratis, tengkulak, pengepul, atau yang minta lewat batas: 0).
- **Stempel (satu kata, angka di gelembung):** PAS hijau (beres), KURANG oranye (sebagian tanpa alasan aturan), DITOLAK merah (permintaan sah tidak dikasih), MELANGGAR merah, DIBATASI biru (bagian yang melanggar ditolak, sisanya dikasih), DITOLAK biru (permintaan melanggar ditolak semua). Kalau ada pelanggaran, MELANGGAR yang tampil.
- **Amplop Pak Bondan** diterima: Integritas −2.
- **Akibat cerita tetap:** ormas (ancaman, palak, HP), WA tengkulak (Kepuasan −4), Mbah Inah ditolak (Kepuasan −8 besoknya), Pak Bondan ingkar janji, cucu Mbah Inah, Bu Sumi bayar utang (Kepuasan +3).
- **Tengkulak** tetap menerima apa saja yang ditaruh dan bayar 2× harga. Ada yang dijual lewat kuota per orang: MELANGGAR (−2 / +1). Semua dalam kuota: PAS (+1 / +1). Tidak dijual apa-apa: DITOLAK biru (+1 / −2).
- **Di luar sistem ini:** setoran, sisihkan dikit, silaturahmi, tagihan malam.

### Minta gratis atau kasbon

Kasbon = minta gratis dengan alasan. Petugas Agrinanas di hari 3: "Kasbon itu cuma alasan minta gratis, Pak. Nggak bakal dibayar." Yang benar-benar kembali membayar hanya event cerita (Bu Sumi), jadi catatan utang hanya ada untuk event itu. Kasbon warga biasa tidak dicatat dan tidak ada gosip WA. Setelah dikasih (hari mana pun), warga biasa keceplosan bahwa mereka tidak akan bayar, misalnya "Wah, polos banget Pak Manajer ini" atau kalimat khusus per karakter (Bu Yati: "Jangan bilang Bu Tejo ya. Dia juga belum saya bayar."). Ini foreshadow di hari 1–2 dan menegaskan omongan petugas di hari 3.

### Aturan Agrinanas bertahap (rencana)

Aturan tidak langsung kompleks. Hari 1 cuma ada satu aturan: **"Layani sesuai permintaan pembeli"**. Kasbon masih boleh di hari-hari awal, cocok dengan cerita Bu Sumi. Aturan **"Wajib bayar kontan"** (mencakup kasbon dan gratis) baru datang di hari 5. Aturan baru ditambahkan paling banyak satu tiap 2–3 hari, selalu dikenalkan tamu sehari sebelumnya, dan tampil dengan tanda BARU di papan kapur dan buku harian selama 2 hari.

| Hari | Dikenalkan oleh | Aturan baru | Yang dipelajari |
| --- | --- | --- | --- |
| 1 | — | Layani sesuai permintaan pembeli | Menyiapkan pesanan, kasbon masih boleh |
| 3 | Pak Kades | Beras maks 5 kg/orang | Batas jumlah, tunjuk aturan |
| 5 | Petugas Agrinanas | Wajib bayar kontan | Menolak kasbon dan gratis |
| 6 | Petugas Agrinanas | Minyak maks 2 L/orang | Dua batas sekaligus |
| 14 | Pak RT | Dilarang beli untuk dijual lagi | Membaca ucapan pembeli |
| 17 | Petugas Agrinanas | Lansia boleh beras 2× batas | Pengecualian aturan |
| 20 | Camat (WA) | Satu orang sekali belanja per hari | Mengingat siapa yang sudah datang |
| 24+ | Campuran | Aturan dicabut dan ditukar | Tetap waspada |

- **Aturan lama tidak berubah diam-diam.** Progresnya berupa aturan baru, bukan angka batas yang naik-turun tiap hari. Kalau batas memang berubah (misalnya kiriman beras seret), harus ada cerita sehari sebelumnya dari tamu atau grup WA supaya pemain siap.
- Paling banyak sekitar 5 aturan aktif sehari. Aturan yang dicabut diumumkan di grup WA.
- Tunjuk aturan wajib baru berlaku setelah pemain lancar (sekitar hari 11) dan juga dikenalkan tamu.

### Buku harian

Tombol kuning di meja membuka **Buku harian** dengan tiga tab. Tab Harga dihapus karena tidak relevan.

| Tab | Isi | Muncul |
| --- | --- | --- |
| **Aturan** | Aturan hari ini. **Tunjuk** aturan ke pembeli. Teks aturan ringkas, misalnya "Wajib bayar kontan" | Hari 1 |
| **Catatan** | Otomatis dari obrolan penting: utang, barang yang sudah dibayar, janji sogokan. Bisa ditunjuk ke pembeli | Setelah catatan pertama |
| **Pegawai** | Status pegawai: siapa masuk, bolos, izin, atau mundur, dan gaji yang tertunggak | Setelah pegawai pertama |

- **Dijelaskan sejak awal.** Pak Kades di hari 1 menyebut fungsi buku harian dan cara menunjuk aturan ("Kalau pembeli minta melebihi aturan, buka buku harian, ketuk aturannya"). Pak RT di hari 3 mempraktikkannya sebelum kasus pertama.
- **Tata letak:** buku menempel di bagian atas layar dengan tinggi tetap. Tab tidak pernah pindah posisi, dan tab yang sudah muncul tidak hilang lagi.
- **Notifikasi.** Kalau ada catatan atau perubahan baru (pembeli ngutang, pegawai bolos), tombol kuning diberi titik merah atau angka kecil sampai bukunya dibuka.
- **Tamu awal menyuruh mengecek.** Misalnya Bu Darto: "Coba dicek catatannya, Pak. Suami saya sudah bayar kemarin."
- Melayani klaim yang ada di catatan = tidak melanggar. Memberi gratis ke klaim yang tidak ada di catatan = pelanggaran biasa. Catatan hilang setelah dipakai atau setelah 3 hari.

### Warna kata meter

Kata **Integritas** di teks mana pun (dialog, catatan, popup) memakai warna biru seperti bar-nya di HUD, dan **Kepuasan** memakai kuning (sebagai sorotan di belakang teks gelap supaya terbaca). Petugas Agrinanas mengingatkan Integritas tiap gajian, Pak Kades sesekali mengingatkan Kepuasan warga.

### Hari dan tanggal

Semua penyebutan waktu memakai **nomor hari** (hari 1, hari 2, ...), tidak memakai nama hari (Senin, Selasa) atau tanggal. Contoh: "Suami saya ambil hari 4", "DP-nya hari 14". HUD menampilkan "Hari 5", bukan "Hari 5 · Jumat".

### Penilaian

Lihat "Penilaian dua dimensi" di atas.

### Menyiapkan barang tanpa pegawai

Muncul sebagai popup dari bawah kalau staf tidak ada (layout di belakang tidak bergerak, **waktu sabar pembeli berhenti** selama popup terbuka): tahan untuk menuang minyak, ketuk sendok beras, ketuk butir telur. Tidak ada mekanik mengurangi takaran diam-diam (dihapus): memberi kurang dari pesanan selalu ketahuan pembeli dan tidak memberi untung tersembunyi.

### Tamu

Tamu datang di antrean seperti pembeli. Papan namanya biru dengan label "tamu", baris staf diredupkan.

- **Tamu yang cuma ngobrol** (Pak Ujang, Pak RT, Anton): ucapannya dibagi beberapa halaman (1/3, 2/3, ...). Tombol → membuka halaman berikutnya, lalu tamu pergi.
- **Tamu yang butuh keputusan** (setoran): di halaman terakhir tombol → berubah biru. Mengetuknya membuka popup dari bawah berisi flavour text dan tombol keputusan, misalnya Setor penuh, Setor setengah dulu (Integritas −8), atau Tolak bayar (Integritas −20).

Prototipe sekarang (hari 1–10):

| Hari | Tamu dan event |
| --- | --- |
| 2 | Pak Kades: Mbak Rini besok, beras dibatasi |
| 3 | Bu Tejo kasbon, Pak RT mengajari buku harian, Anton (target tiket) |
| 4 | Bu Sumi kasbon, Pak Darto bayar duluan untuk istrinya, Pak Kades: petugas Agrinanas besok |
| 5 | Petugas Agrinanas (gajian), Bu Darto mengambil yang sudah dibayar, Mas Gilang (kerja online), petugas Agrinanas (minyak dibatasi) |
| 6 | Bu Sumi bayar (kalau dipercaya), Mbah Inah sakit, ormas minta beras, Pak Kades (silaturahmi, setoran besok) |
| 7 | Pak Ujang gabung, petugas Agrinanas (telur besok), setoran perdana |
| 8 | Pak Bondan menyogok, Pak Darto: ada tengkulak (Haji Asim) |
| 9 | Pak Bondan menagih janji, tengkulak, cucu Mbah Inah (hadiah), Mbak Rini pamit izin ambil rapor |
| 10 | Petugas Agrinanas (gajian), penipu "sudah dibayar" |

Jadwal tamu 30 hari (pengenalan mekanik, event bersambung) ada di [`story-events.md`](story-events.md).

### Twist harian (rencana)

Sekitar tiap 2–3 hari ada satu aturan main yang berlaku seharian, misalnya "Asep live: semua pelanggaran dihukum 2×". Twist selalu dikabarkan tamu sehari sebelumnya, punya jalan keluar yang diputuskan malam itu (misalnya tidak menggaji Asep supaya dia tidak masuk), dan jalan keluar itu ada harganya. Twist yang aktif tampil sebagai kartu kuning di "Sebelum buka" dan ikon kecil di HUD. Daftar twist ada di [`story-events.md`](story-events.md).

### Ormas (rencana, menggantikan versi prototipe)

Ormas datang 5 kali sepanjang 30 hari. Tiap kunjungan mereka minta **salah satu**: barang gratis **atau** uang, tidak pernah keduanya.

- **Minta barang:** datang di antrean seperti pembeli. Kasih → pelanggaran (Integritas −). Tolak lewat aturan bayar kontan → dihitung satu penolakan.
- **Minta uang:** tamu keputusan dengan popup. Bayar dari Kas Kopdes → aman. Tolak → dihitung satu penolakan.

Penolakan menumpuk, dan akibatnya ke diri manajer, bukan ke kopdes:

| Penolakan ke- | Akibat |
| --- | --- |
| 1 | Diancam: "Hati-hati di jalan pulang, Pak." |
| 2 | Besok pagi: dipalak di jembatan, Kas Pribadi −Rp 150 ribu |
| 3 | Besok pagi: HP diambil. Kerja online terkunci sampai game selesai |
| 4 | Besok pagi: digebukin, masuk RS, dipecat (game over) |

Karena ada 5 kunjungan, pemain boleh menolak paling banyak 3 kali. Jadwal dan isi kunjungan ada di [`story-events.md`](story-events.md).

### Pembeli pergi

Waktu sabar berhenti saat popup Siapkan atau buku harian terbuka. Kalau waktunya habis, muncul kartu "X pergi" (Kepuasan −6, barang di meja kembali ke stok) yang harus diketuk sebelum pembeli berikutnya datang.

### Rak telur

Telur pakai satu inventori seperti minyak dan beras. Rak 10 lubang hanya visual: menampilkan telur sebanyak stok (maksimal 10). Pemain mengetuk telur untuk memilih, lalu "Taruh n butir" mengurangi stok. Batal dari meja mengembalikan ke stok. Strip popup menampilkan "Pesanan · dipilih · kurang".

### Toko tutup lebih awal (dihapus)

Mekanik toko tutup di tengah hari dihapus dulu. Semua pengunjung di antrean selalu datang. Game over tetap terjadi kalau Integritas atau Kepuasan habis.

## Gaji manajer (rencana)

Tiap 5 hari (hari 5, 10, 15, 20, 25) petugas Agrinanas datang sebagai tamu keputusan: me-review 5 hari terakhir lalu membayar gaji ke **Kas Pribadi**. Kedatangannya dikabarkan sehari sebelumnya ("Besok petugas Agrinanas datang, Dik. Rapikan toko.").

- **Gaji pokok:** sekitar Rp 600 ribu per 5 hari.
- **Evaluasi 3 hal:** (1) ada pelanggaran dalam 5 hari terakhir, (2) listrik dan kebersihan lunas hari itu, (3) semua pegawai digaji tiap malam selama 5 hari terakhir (pegawai yang sudah mundur tidak dihitung).

| Yang tidak beres | Hasil |
| --- | --- |
| 0 | Gaji pokok Rp 400 ribu + bonus Rp 150 ribu |
| 1 | Gaji pokok saja |
| 2 atau lebih | Gaji pokok − Rp 100 ribu |

- Popup gajian menampilkan checklist ✓/✗ lalu gaji yang diterima. Tidak ada opsi amplop ke petugas.
- Pelanggaran jadi punya harga nyata: memotong uang tiket Anton.

**Jadwal uang (rencana):**

| Hari | Kejadian |
| --- | --- |
| 5, 10, 15, 20 | Gajian lancar |
| 7, 14, 21, 28 | Setoran mingguan ke Pak Kades |
| 14 | Pinjol ditawarkan (sebelum Anton datang), lalu Anton menagih cicilan tiket 1: **Rp 1 juta** |
| 19 | Jatuh tempo pinjol dari hari 14 |
| 21 | Pinjol ditawarkan lagi, lalu Anton menagih cicilan tiket 2: **Rp 1,5 juta** |
| 25 | **Gajian telat.** "SP2D belum turun, nanti dirapel." Dirapel ke hari 30 bersama evaluasi |
| 26 | Jatuh tempo pinjol dari hari 21. Kalau tidak bisa bayar, diberi tambahan 2 hari |
| 28 | Batas akhir pinjol. Tidak lunas → digebukin debt collector (game over), kecuali sudah kabur |
| 30 | Evaluasi akhir, gaji hari 25 dirapel (cuma flavour, karena uang pribadi sudah tidak berguna) |

Twist-nya: pemain yang meminjam di hari 21 mengandalkan gaji hari 25 untuk melunasi di hari 26, padahal gaji itu telat.

Petugas Agrinanas (gajian) menggantikan sidak acak. Kode sidak sudah dihapus dari prototipe. "Sisihkan dikit" tidak pernah ketahuan.

## Dua kas (diputuskan)

- **HUD:** dua chip, ikon toko 🏪 untuk **Kas Kopdes** (kuning) dan ikon dompet 👛 untuk **Kas Pribadi** (biru). Angka disingkat ("2,26 jt", "450 rb"). Perubahan uang muncul di chip yang benar. Chip Kas Pribadi muncul setelah Anton.
- **Saat Kas Pribadi pertama muncul** (setelah Anton hari 3): popup "Sekarang ada dua kas" yang menjelaskan ikon pertama = Kas Kopdes, ikon kedua = Kas Pribadi.
- **Saat pertama kali pinjam ke Mas Rendy:** chip ketiga **Utang** (merah muda, ikon rantai) muncul di HUD bersama popup "Sekarang kamu punya utang": "Utang: pinjaman yang harus dibayar dari Kas Pribadi. Angkanya di pojok kanan atas." / "Bayar sebelum jatuh tempo. Kalau tidak, penagih yang datang." Sesudahnya ikon rantai dipakai di tombol kartu (misal "+Rp 500rb [P] · Rp 750rb [U] hari 19", "lunas [U]") dan kartu pagi "Bayar pinjol".
- **Malam:** dipisah jadi **Buku Kas Kopdes** (penjualan, tagihan, sisa kas) dan **Kantong Pribadi** (gaji, kerja online, hadiah, palakan, isi kantong, target DP). "Sisihkan dikit" jadi baris pindah 🏪 → 👛 di antara keduanya.
- **Popup keputusan:** setiap efek uang diberi ikon dompetnya.

## Pegawai

| Pegawai | Gabung | Pegang |
| --- | --- | --- |
| Mbak Rini | Hari 3 | Beras |
| Teh Imas | Hari 4 | Minyak |
| Pak Ujang | Hari 5 | Tidak ada. Skill: Hadir di Grup WA |
| Asep | Hari 10 | Telur |

Gaji tidak dibayar: 1 kali bolos, 2 kali bolos, 3 kali mundur (Asep bikin video viral). Pak Ujang dikecualikan: tidak pernah masuk dan tidak pernah mundur.

**Minta tambahan (rencana):** sesekali pegawai datang sebagai tamu dan minta gaji lebih untuk satu kali saja. Malam itu baris gajinya punya pilihan "+ tambahan". Tidak dibayar tambahan → besok dia bolos, lalu kembali normal dengan gaji biasa (tidak dihitung sebagai gaji telat). Contoh di [`story-events.md`](story-events.md). Pak Ujang tidak pernah masuk, tapi kalau tidak digaji dia mengadu ke Om Kades dan Kepuasan turun.

## Malam

- **Catatan harian:** hanya menyebut kejadian yang pasti terjadi hari itu: berapa kali melanggar aturan, berapa orang ditolak, berapa pembeli pulang dengan belanjaan kurang. Kalau tidak ada semuanya, "Semua pembeli dilayani sesuai aturan." Ditambah satu kalimat flavour acak.
- **Buku kas:** bisa dijumlah dari atas ke bawah: kas pagi, penjualan hari ini, setoran atau pengeluaran siang lain (kalau ada), tagihan, sisihkan dikit (kalau dicentang), lalu sisa kas. Sisa stok tidak dijual: dikembalikan ke gudang Agrinanas (dijelaskan petugas hari 1), jadi tawaran tengkulak lebih menggoda.
- **Tagihan:** listrik, kebersihan, gaji per pegawai, uang keamanan ormas (hanya di malam setelah ormas memintanya, opsional). Listrik atau kebersihan nunggak menurunkan Kepuasan, dan dihitung sebagai poin gagal saat gajian (bonus hilang atau gaji dipotong).
- **Sisihkan dikit** (dikenalkan Anton sebagai tamu kedua hari 8): tetap Rp 50 ribu per malam pindah dari Kas Kopdes ke Kas Pribadi. Tidak mengurangi Integritas dan tidak pernah ketahuan; hanya jadi flavour di epilog ending kabur.
- **Kegiatan malam:** di awal hanya **Tidur**. Opsi lain terbuka setelah dikenalkan tamu **(rencana)**:

| Opsi | Dibuka oleh | Efek |
| --- | --- | --- |
| Tidur | Selalu ada | Tidak ada efek |
| Kerja online | Mas Gilang (hari ~5): "Ikut jadi admin olshop, malam doang." | Kas Pribadi + |
| Silaturahmi ke Pak Kades | Pak Kades (hari ~6): "Malam ini main ke rumah dong." | Kepuasan +, Integritas +, kadang bocoran aturan besok |
| Ronda bareng warga | Pak RT (hari ~12) | Kepuasan +, mencegah event maling |

### Capek (rencana, menggantikan aturan lama)

- Semua kegiatan malam selain tidur membuat **capek**: malam berikutnya hanya bisa tidur. Jadi kegiatan malam paling sering selang-seling.
- Menyiapkan barang tanpa pegawai seharian karena pegawai bolos atau tidak digaji (bukan di hari-hari awal sebelum ada pegawai) juga membuat capek malam itu.
- Capek tidak lagi menurunkan Integritas. Opsi yang terkunci tampil redup dengan alasan singkat ("Badanmu remuk. Malam ini tidur dulu.").

## Ending

### Game over di tengah jalan

| Ending | Syarat |
| --- | --- |
| Viral, dipecat | Integritas 0 |
| Didemo warga, dipecat | Kepuasan 0 |
| Digebukin ormas, masuk RS, dipecat | Menolak ormas 4 kali |
| Digebukin debt collector, masuk RS, dipecat | Pinjol belum lunas di hari 28 dan belum kabur |

### Evaluasi hari 30

Kalau pemain bertahan sampai hari 30 dan tidak kabur:

| Ending | Syarat |
| --- | --- |
| 🏅 Manajer Teladan: dapat piagam, kontrak diperpanjang | Setoran selalu lancar, Integritas dan Kepuasan **tinggi** (keduanya ≥ 75) |
| ✅ Manajer OK: kontrak diperpanjang | Setoran selalu lancar, Integritas dan Kepuasan **OK** (keduanya ≥ 45) |
| ✈️ Dimutasi ke Papua | Setoran pernah macet (setor setengah, kurang, atau tolak), atau salah satu angka < 45 |

Evaluasi hari 30 selalu **memeriksa pembukuan**. Kalau pernah sisihkan atau setoran kurang, pemeriksa menemukan selisihnya, tapi memutuskan cukup **mutasi ke Papua**, tidak dipidana (ancaman pidana dari petugas hari 25 hanya gertakan). Gaji hari 25 yang belum turun dirapel di sini.

Epilog kalau tidak ikut Anton: tidak bayar DP → "Seminggu kemudian, berita TV: puluhan WNI disekap di Myanmar. Wajah Anton muncul sebagai perekrut." Sudah bayar tapi tidak berangkat → "Uang DP-nya tidak pernah kembali. Anton memblokir nomormu."

### #KaburAjaDulu (ke Myanmar)

Satir: jadi manajer kopdes itu susah; mau kabur, eh malah ke Myanmar.

- Anton menawarkan kerja di **luar negeri**, gaji gede, tanpa menyebut negara.
  - Hari 5: "DP Rp 1jt aja, hari 14 gw jemput."
  - Hari 14, setelah DP dibayar: "Lunasin Rp 1,5jt hari 21, buat tiket sama visa."
  - Hari 21, setelah lunas: baru ketahuan tujuannya Myanmar ("Bangkok dulu, terus jalan darat. Kantornya di perbatasan.").
- Kalau DP atau pelunasan tidak dibayar, slotnya hilang.
- Hari 25 petugas Agrinanas mengancam pidana untuk setoran kurang atau pembukuan tidak cocok, dan gaji tidak turun. Hari 26 tenang. Hari 27 ormas datang lagi, hari 28 debt collector pinjol.
- Malam hari 27–29 muncul opsi **"Berangkat sama Anton"**. Pemain mungkin tetap berangkat karena takut ancaman pidana, atau kabur dari pinjol dan ormas (berangkat sebelum hari 28 menghindari game over digebukin).
- Kalau sampai malam hari 29 opsi itu tidak dipilih, lanjut ke evaluasi hari 30.

**Ending kalau berangkat** (dicek dari atas):

| Kondisi | Ending |
| --- | --- |
| Pernah korupsi, atau Integritas dan Kepuasan sama-sama rendah | **Terdampar:** disekap jadi admin penipuan online. Pak RT di WA: "Hati-hati, ada nomor luar negeri ngaku mantan manajer kopdes minta transfer." |
| Kepuasan tinggi | **Diselamatkan warga:** video Bu Tejo viral, Pak RT urunan, dipulangkan |
| Integritas tinggi | **Diselamatkan KBRI:** pulang sepi, kopdes sekarang dipegang Pak Ujang |

- Pinjol belum lunas: baris "Tapi…" (debt collector datang ke rumah orang tua).
- Epilog ironi: "Belakangan kamu dengar, evaluasi hari 30 cuma isi formulir." Rapel gaji hilang.
- **Korupsi** = pernah "sisihkan dikit" (sekali saja sudah dihitung) atau menerima sogokan.
- Belum diputuskan: batas rendah/tinggi, siapa yang menyelamatkan kalau dua-duanya tinggi.

## Rencana berikutnya

- Hari yang mewajibkan tunjuk aturan.
- Terapkan aturan bertahap, tamu pengenalan, opsi malam terkunci, dan capek baru ke prototipe.
- Twist harian dan event bersambung dari [`story-events.md`](story-events.md).
- Tengkulak ikut dibatasi otomatis saat aturan batas per orang ditunjuk.
- Perluasan ke 30 hari dengan setoran mingguan dan petugas Agrinanas hari 25.


## Telur retak (hiasan)

Telur retak bukan bagian gameplay dan bukan aturan. Tiap pembeli, 0–2 lubang rak diisi telur retak dengan label merah RETAK seperti desain lama, sebagai hiasan: tidak bisa diketuk, tidak dihitung stok, tidak ada penalti. Telur retak boleh disebut di flavour text (misalnya Bu Tejo di grup WA hari 8), tanpa efek ke gameplay.


## Font angka

Font pixel (Pixelify Sans) dipakai untuk judul dan label, tapi angkanya kurang terbaca (2 mirip 8). Semua angka 0–9 di teks berfont pixel otomatis memakai Baloo 2 lewat font gabungan `PxDigits` (unicode-range khusus angka), jadi huruf tetap pixel dan angka tetap jelas.


## Angka balancing (diterapkan)

- Kas Kopdes awal Rp 100rb. Setoran Rp 650rb tiap 7 hari.
- Gaji manajer Rp 400rb tiap 5 hari; bonus Rp 150rb kalau tiga syarat beres, potongan Rp 100rb kalau dua atau lebih tidak beres.
- Integritas dan Kepuasan mulai 30.

| Pilihan | Integritas | Kepuasan |
| --- | --- | --- |
| Transaksi di meja (pembeli, kasbon, ormas, tengkulak) | melanggar −2 / tidak +1 / tolak permintaan sah 0 | semua +1 / sebagian −1 / dibatasi aturan 0 / DITOLAK biru 0 / tidak dapat −2 |
| Terima amplop Pak Bondan | −2 | — |
| Sisihkan dikit (per malam; pagi berikutnya muncul kartu "hati nurani" di layar Sebelum buka) | −3 | — |
| Silaturahmi (malam) | +2 | +2 |
| Setor penuh / setengah / semua sisa kas / tolak | +5 / −15 / −25 / −40 | — |
| Listrik / kebersihan nunggak (per pagi) | — | −5 / −3 |
| Pembeli pergi karena kelamaan | — | −2 |

- Pegawai yang bolos atau sudah mundur (yang memegang barang) mengunci opsi malam karena manajer menyiapkan barang sendiri.
- WA Pak Kades soal Kepuasan muncul kalau Kepuasan di bawah 20.
- Kiriman harian (dipotong kuota, termasuk telur), bertahap:
  - Hari 1–2: semua permintaan termasuk gratis/kasbon × 1,25 + 1 (gratis masih boleh, jadi tidak bikin kehabisan).
  - Hari 3–5: pesanan pembeli yang bayar × 1,25 + 1 (memberi 1–2 gratis masih aman).
  - Hari 6+: pesanan pembeli yang bayar × 1,1 + 1. Pemicunya Pak Kades hari 6: "Minyak lagi langka. Kiriman dari Agrinanas mulai dikurangi." sekaligus aturan minyak maks 2 L.
  - Ormas dan tengkulak tidak pernah dihitung, jadi memberi mereka mengambil jatah pembeli lain. Di hari 1 petugas Agrinanas bilang: "Kirimannya terbatas, Pak. Tugas Pak Manajer untuk atur agar semua warga kebagian." (tanpa menyebut rumusnya).

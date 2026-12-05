# Kopdes Story: scope prototipe (hari 1–30)

Spesifikasi prototipe di `index.html`. Desain umum ada di [`design.md`](design.md), karakter di [`characters.md`](characters.md), dan event 30 hari di [`story-events.md`](story-events.md).

## Prinsip

- **Hal baru dijelaskan di hari itu juga (hari H)**, tidak sehari sebelumnya. Tamu yang menjelaskan aturan atau mekanik baru selalu datang **paling pertama**. Kalau ada dua hal baru, keduanya datang berurutan di awal.
- **Paling banyak 8 pengunjung per hari**, termasuk tamu cerita.
- **Yang belum dikenalkan tidak kelihatan.** Buku harian, papan aturan, Kas Pribadi, baris telur, dan opsi malam baru muncul setelah dikenalkan.
- **Uang selalu disingkat** dengan rb dan jt di semua UI: Rp 600rb, Rp 1,2jt, Rp 750rb.
- **Waktu selalu pakai nomor hari**, termasuk di catatan: "diambil hari 5", bukan "diambil besok".
- Istilah: tidak ada "stasiun" atau "kerjakan sendiri". Tombolnya **"Siapkan"**.
- Tidak ada toko tutup lebih awal.
- **Warna kata meter konsisten dengan HUD.** Di dialog, catatan, dan popup, kata **Integritas** selalu ditulis biru (seperti bar-nya) dan **Kepuasan** selalu kuning. Supaya terbaca di latar krem, kuningnya dipakai sebagai sorotan di belakang teks gelap (atau teks kuning tua), bukan teks kuning terang.

**Hari 16–30** sudah masuk prototipe. Rincian event ada di [`story-events.md`](story-events.md) (Rencana hari 16–20, 21–29, ormas, ending) dan dialognya di [`dialog.md`](dialog.md). Prototipe ditutup dengan ending setelah malam hari 29 (evaluasi hari 30), atau langsung setelah memilih berangkat sama Anton (malam 27–29).

## Event hari 1–15

### Hari 1
- **Tanpa layar pagi.** Langsung mulai siang. Aturan pertama ("Kasih sesuai pesanan") dikenalkan Pak Kades; kasbon masih boleh.
- **Siang:**
  1. **Petugas Agrinanas** (tamu pertama), 8 kalimat:
     - "Selamat pagi, Pak Manajer! Saya Area Supervisor dari PT Agrinanas Pangan Nusantara."
     - "Kami BUMN yang ditunjuk langsung untuk mengurus kopdes se-Indonesia. ...Bukan, Pak. Bukan ngurus nanas. Kopdes."
     - "Bapak lulusan pelatihan loncat ring api kemarin, kan? Bagus. Di sini apinya lebih panas: ibu-ibu antre minyak."
     - "Kontraknya 30 hari. Kiriman dari gudang Agrinanas datang tiap pagi, jumlahnya terbatas. Atur supaya semua warga kebagian."
     - "Barang yang nggak laku sore hari balik ke gudang, Pak. Nggak jadi uang."
     - "KPI utama Bapak: Integritas, bar biru di atas. Patuh SOP, naik. Kalau habis, kami terpaksa offboarding Bapak."
     - "Angka di kanan atas itu kas kopdes, modalnya 100 ribu. Tiap 7 hari setor 650 ribu ke Pak Kades."
     - "Gaji Bapak saya antar tiap 5 hari. Semangat, Pak! Manajer sebelumnya cuma tahan dua minggu."
  2. **Pak Kades** (tamu kedua), politisi desa yang memikirkan citra, 6 kalimat:
     - "Dik! Akhirnya ada manajer. Selamat datang di kopdes kebanggaan Sukamundur. Nanti foto bareng ya, buat baliho."
     - "Gampang kok. Pembeli minta apa, tekan Siapkan, barangnya ada di meja. Serahkan pakai panah merah."
     - "Salah ambil? Tekan barangnya di meja, balik lagi ke stok."
     - "Tombol kuning itu buku harian. Isinya aturan sama harga. Aturan pertama: kasih sesuai pesanan. Barang subsidi, jangan dilebihin." (tombol kuning muncul di kalimat ini)
     - "Bar kuning di atas itu Kepuasan warga. Jaga ya, Dik. Kalau warga demo, yang masuk berita saya, bukan Adik."
     - "Ingat, Dik, kopdes ini program unggulan saya. Kalau berhasil, itu karena saya. Kalau gagal, itu karena Adik." 
  3. Sekitar 4 pembeli, cuma minyak dan beras.
- **Malam:** catatan harian, buku kas, listrik, kebersihan. Kegiatan malam hanya tidur.

### Hari 2
- **Pagi:** grup WA dan stok kiriman. Belum ada papan aturan.
- **Siang:**
  1. **Pak Kades** (tamu pertama): "Mulai hari ini Mbak Rini bantu pegang beras. Enak, Dik, sekarang beras langsung disiapkan sesuai permintaan warga, nggak usah nimbang sendiri. Tapi ingat, gajinya dibayar tiap malam ya." Mbak Rini masuk, baris Beras berganti jadi wajahnya dan tombol − +.
  2. **Bu Sumi** minta kasbon beras 3 kg: "Hari 4 saya bayar." Masih boleh. Kalau dikasih, utangnya tercatat dan nanti kelihatan di buku harian.
- **Malam:** baris gaji Mbak Rini muncul.

### Hari 3
- **Aturan baru:** wajib bayar kontan.
- **Pagi, grup WA:** Bu Haji Romlah mengeluh utang arisan Bu Wiwin tiga bulan tidak dibayar dan orangnya pindah; Bu Tejo: "Bilangnya 'besok' terus, besoknya nggak pernah datang."; Pak RT: "Ibu-ibu, ini grup warga, bukan grup arisan." (3 pesan). Papan aturan menandai "Wajib bayar kontan" BARU.
- **Siang:**
  1. **Petugas Agrinanas** (tamu pertama):
     - "Pak, kantor pusat dapat laporan banyak kopdes yang ngasih kasbon."
     - "Kasbon itu cuma alasan minta gratis, Pak. Nggak bakal dibayar."
     - "Makanya mulai hari ini wajib kontan. SOP-nya sudah saya update di tab Aturan, di buku harian Bapak." (titik merah di tombol kuning muncul di kalimat ini)
     - "Kalau ada yang minta kasbon atau gratis, buka bukunya, tunjuk aturannya. Biar warga tahu itu aturan, bukan Bapak pelit." 
  2. **Bu Yati** minta kasbon, jadi latihan pertama menunjuk aturan kontan.
- **Malam:** biasa.

### Hari 4
- **Aturan baru:** beras maksimal 5 kg per orang.
- **Siang:**
  1. **Pak RT** (tamu pertama): "Mulai hari ini beras dibatasi 5 kilo per orang, biar kebagian semua. Tapi Mbak Rini tetap nyiapin sesuai permintaan warga lho, dia nggak ngurusin aturan. Itu tugas Dik Manajer: kalau ada yang minta lebih, tunjukin aturannya atau kurangi sendiri."
  2. **Teh Imas** (tamu kedua): "Mulai hari ini saya pegang minyak ya, Pak." Baris Minyak berganti jadi wajahnya dan tombol − +.
  3. **Bu Tejo** minta beras 8 kg, latihan menunjuk batas beras.
  4. **Bu Sumi** datang melunasi dan memberi lebih, kalau di hari 2 dia dipercaya. Catatannya hilang.
  5. **Pak Darto** beli minyak sambil bayar duluan beras 3 kg untuk istrinya. Catatan baru: "Pak Darto sudah bayar beras 3 kg untuk Bu Darto, diambil hari 5."
- **Malam:** gaji Rini dan Imas.

### Hari 5
- **Siang:**
  1. 💰 **Petugas Agrinanas** (tamu pertama, gajian): rekap pelanggaran, gaji masuk ke **Kas Pribadi**. Dia mengingatkan: "Jaga terus Integritas Bapak. Makin sering melanggar, makin kecil gajinya." Chip Kas Pribadi muncul di HUD bersama popup "Sekarang ada dua kas".
  2. **Bu Darto:** "Coba dicek catatannya, Pak. Suami saya sudah bayar." Pemain menunjuk Catatan.
  3. **Anton:** "Woy! Inget gw kan, Anton, temen SD lu? Gw baru pulang dari luar negeri." Kerja kantoran gaji 25 juta, "#KaburAjaDulu", DP Rp 1jt hari 14 lewat "jalur orang dalam". Negara tujuan tidak disebut. Target DP muncul di layar pagi dan di Kantong Pribadi.
- **Malam:** Kantong Pribadi muncul di layar malam.

### Hari 6
- **Aturan baru:** minyak maksimal 2 L per orang.
- **Pagi, grup WA:** Pak Kades: "Besok setoran perdana ya, Dik. Siapin kasnya."
- **Siang:**
  1. **Pak Kades** (tamu pertama): "Minyak lagi langka, mulai hari ini maksimal 2 liter per orang. Ingat, yang penting warga puas, Dik. Oh iya, malam ini main ke rumah dong."
  2. **Mas Gilang** (tamu kedua): menawarkan kerja jadi admin olshop malam hari.
  3. **Mbah Inah** sakit dan minta gratis. Ditolak → besok pagi kabar ambulans, Kepuasan −8. Dikasih → cucunya datang hari 9.
  4. **Ormas kunjungan 1:** minta beras 2 kg gratis "buat posko". Ditolak → penolakan ke-1, mereka mengancam.
- **Malam:** opsi **kerja online** dan **silaturahmi** terbuka.

### Hari 7
- **Siang:**
  1. 🏛️ **Pak Kades** (tamu pertama): menagih **setoran Rp 750rb** lewat popup (setor penuh, setengah, atau tolak). Sebelum menagih: "Gimana warga, Dik? Puas? Kepuasan warga itu nomor satu."
  2. **Pak Ujang** (tamu kedua): "Om Kades nyuruh saya bantu. Saya pegang grup WA aja ya, Pak."
- **Malam:** baris gaji Pak Ujang muncul (tanpa keterangan).

### Hari 8
- **Pagi:** kotak telur muncul di stok kiriman.
- **Siang:**
  1. **Petugas Agrinanas** (tamu pertama): "Mulai hari ini kopdes jual telur dari gudang Agrinanas. Harganya 2 ribu sebutir." Baris Telur muncul dengan tombol Siapkan.
  2. **Anton** (tamu kedua, kalau sudah kenal): "Tiap malam sisihin 50 ribu dari kas kopdes. Nggak ada yang ngitung." Membuka "Sisihkan dikit".
  3. **Pak Bondan** (juragan katering, karakter khusus event ini) menyogok Rp 50rb: "Besok saya mau beli minyak 4 liter ya. Buat hajatan anak saya." Kalau diterima, catatan: "Pak Bondan kasih amplop Rp 50rb, minta minyak 4 L hari 9."
  4. **Pak Darto** (tamu): "Dik, kemarin ada orang kota nanya-nanya ke rumah saya. Mau borong beras katanya, bayar dobel. Hati-hati, nanti warga nggak kebagian." Aba-aba sebelum tengkulak datang di hari 9.
- **Malam:** baris **"Sisihkan dikit"** muncul: tetap Rp 50rb per malam (angka nanti diseimbangkan), pindah dari Kas Kopdes ke Kas Pribadi. Tidak pernah ketahuan, tapi Integritas −3 tiap malam, dengan kalimat flavour di layar pagi berikutnya.

### Hari 9
- **Pagi, grup WA:** Pak Darto: "Ada orang kota nanya-nanya mau borong beras."
- **Siang:**
  - **Pak Bondan** minta minyak 4 L, padahal batasnya 2 L (hanya kalau sogokannya diterima). Dikasih → pelanggaran. Ditolak → dia ngomel dan hari 10 mengadu di grup WA. Setelah dia datang (dikasih, ditolak, atau pergi), catatan janjinya hilang dari buku harian.
  - **Haji Asim** (tengkulak) mau beli apa saja dengan harga dua kali lipat.
  - **Cucu Mbah Inah** membawa amplop Rp 100rb, kalau Mbah Inah dulu ditolong.
  - **Mbak Rini** pamit: besok (hari 10) izin ambil rapor anak, izin resmi. Hari izin tidak digaji: baris gaji ditulis "(izin)" Rp 0 dan tidak dihitung tunggakan.
- **Malam:** biasa.

### Hari 10
- **Siang:**
  1. 💰 **Petugas Agrinanas** (tamu pertama, gajian kedua).
  2. **Asep** (tamu kedua): "Saya Asep, mulai hari ini pegang telur. Mulai besok saya live TikTok tiap hari dari kopdes ya, Pak."
  3. **Teh Euis** mengaku "kemarin sudah dibayar adik saya", padahal tidak ada di Catatan.
- **Malam:** baris gaji Asep muncul.

### Hari 11 — Asep live
- **Asep live permanen mulai hari 11**, setiap hari selama Asep ada di toko (digaji tadi malam). Selama live, **setiap pelanggaran di meja Integritas ×2** (−2 jadi −4). Kepuasan tidak berubah. Sisihkan dikit dan amplop tidak ikut dikali.
- Kalau Asep tidak digaji, tidak ada live. Ini sengaja: pemain boleh tidak menggaji Asep, dengan harga telur disiapkan sendiri, malam capek, dan video viral kalau dia mundur.
- Tanda di layar siang: label **🔴 LIVE** (diam, tanpa kedip) di kanan bawah toko. Gelembung angka Integritas menunjukkan −4.
- **Ormas kunjungan 2:** minta gratis beras 3 kg dan minyak 1 L (kalimatnya menyebut kamera kalau Asep live). Dikasih saat live → Integritas −4. Ditolak → penolakan ormas dihitung seperti biasa (penolakan ke-2 → besok dipalak Rp 150rb). Kalau Asep live, besok Asep mengomentari kejadiannya di grup WA.

### Hari 12 — Dilarang jual lagi
- **Aturan baru:** "Dilarang beli untuk dijual lagi". Pak RT tamu pertama.
- **Mang Acid** (pedagang) minta minyak 2 L "buat dijual lagi". Pesanannya masih dalam batas, jadi pemain harus membaca ucapannya. Semua penolakan (tunjuk aturan atau kosongkan meja) = **DITOLAK biru**, Integritas +1. Dikasih = MELANGGAR.
- Papan nama pedagang hanya nama, tanpa label "pedagang".
- Pembeli pedagang tidak dihitung dalam kiriman stok.
- WA: foto "kantor" Anton berpagar tinggi.

### Hari 13 — Tengkulak datang lagi
- WA pengingat setoran (Pak Kades), DP (Anton), dan Bu Tejo melihat mobil orang kota parkir lagi.
- 🚚 **Haji Asim** datang lagi sehari sebelum setoran, posisi tengah antrean (acak). Mekanik dan akibat sama dengan hari 9 (jual ≥ 3 unit → besok Kepuasan −4). Pola versi lengkap: sehari sebelum tiap setoran (13, 20, 27).
- **Mulai hari 13**, tiap pembeli acak berpeluang 15% jadi pedagang (Mang Acid atau Ceu Odah), maksimal satu per hari.

### Hari 14 — Hari uang
1. 🏛️ **Pak Kades** menagih setoran kedua (kartu sama dengan hari 7).
2. 💸 **Mas Rendy** menawarkan pinjol: satu pilihan, Rp 500rb dibayar Rp 750rb hari 19 (masuk Catatan).
3. ✈️ **Anton** menagih DP Rp 1jt (hanya kalau sudah kenal). Bayar → target berganti jadi pelunasan Rp 1,5jt hari 21. Tidak bayar → slot hilang, Anton keluar dari cerita.

### Hari 15 — Gajian
1. 💰 **Petugas Agrinanas**, gajian ketiga.
2. **Teh Imas** pinjam Rp 200rb dari Kas Pribadi (tidak menjanjikan kembali). Apa pun pilihannya, dia **izin hari 16–17** jemput suami di kota (izin resmi, tidak digaji di hari izin; minyak disiapkan sendiri, malam capek).
   - Rencana hari 18 (belum di prototipe): kalau dipinjamkan, suaminya Kang Ujo baru pulang kerja dari Taiwan dan membayar Rp 250rb, dengan foreshadow halus soal calo.
- **Malam:** layar pratinjau evaluasi "Bersambung" (Anton, pinjol, Teh Imas).

## Aturan aktif per hari

| Hari | Aturan |
| --- | --- |
| 1–2 | Kasih sesuai pesanan (kasbon dan gratis masih boleh) |
| 3 | Wajib bayar kontan |
| 4–5 | + Beras maks 5 kg/orang |
| 6–11 | + Minyak maks 2 L/orang |
| 12–15 | + Dilarang beli untuk dijual lagi |

Angka batas tidak berubah setelah diumumkan.

## Pengingat meter
- **Petugas Agrinanas** mengingatkan Integritas setiap gajian (hari 5, 10, dan 15).
- **Pak Kades** sesekali mengingatkan Kepuasan warga: di hari 6 dan 7, dan di grup WA kalau Kepuasan sedang rendah (misalnya di bawah 40: "Dik, warga banyak yang ngeluh nih").

## Aturan umum hari 1–10
- **Capek:** setelah kerja online atau silaturahmi, malam berikutnya hanya bisa tidur. Begitu juga kalau pegawai bolos dan barangnya disiapkan sendiri seharian.
- **Pegawai tidak digaji:** 1× bolos, 2× bolos, 3× mundur. Pak Ujang tidak pernah masuk dan tidak pernah mundur (kalau tidak digaji, dia mengadu ke Om Kades, Kepuasan −4).
- **Minta tambahan tidak dibayar:** bolos sehari, lalu normal.
- **Ormas:** penolakan ke-1 hanya ancaman.

## Yang tampil per hari

| Elemen | Mulai muncul |
| --- | --- |
| Layar pagi | Hari 2 |
| Pegawai pertama (Mbak Rini), tombol − + | Hari 2 |
| Papan aturan, buku harian (tab Aturan, Catatan) | Hari 3 |
| Tab Pegawai di buku harian | Hari 3 (setelah buku muncul) |
| Kas Pribadi di HUD dan Kantong Pribadi di malam | Hari 5 (gaji pertama) |
| Target DP Anton | Hari 5 |
| Kerja online, silaturahmi | Malam hari 6 |
| Telur (stok, baris siang) | Hari 8 |
| Sisihkan dikit | Malam hari 8 |

## Catatan UI
- **Chip dompet di HUD** (mulai hari 5) berdampingan tanpa jarak.
- **Catatan di buku harian** tidak menampilkan "hari x" di sisi kanan. Setiap catatan menulis sendiri harinya, misalnya "Pak Darto sudah bayar beras 3 kg untuk Bu Darto, diambil hari 5".

## Gajian petugas Agrinanas (hari 5, 10, ...)

Petugas mengecek tiga hal:

1. Ada pelanggaran aturan dalam 5 hari terakhir atau tidak.
2. Listrik dan kebersihan lunas (tidak nunggak) hari itu.
3. Semua pegawai digaji tiap malam selama 5 hari terakhir. Pegawai yang sudah mundur tidak dihitung.

| Yang tidak beres | Gaji |
| --- | --- |
| 0 | Gaji pokok + bonus Rp 200rb |
| 1 | Gaji pokok saja |
| 2 atau 3 | Gaji pokok − Rp 100rb |

Petugas menyampaikan hasil cek lewat ucapan (bukan checklist). Popup hanya menulis gaji yang diterima; bonus atau potongan disebut hanya kalau ada.

## Buku harian dan kasbon

- Hari 1, **Pak Kades** (tamu kedua) menjelaskan Siapkan, panah merah, cara batal ("tekan barangnya di meja, nanti balik ke stok"), lalu mengenalkan tombol kuning: buku harian, isinya tab Aturan (aturan pertama: "Kasih sesuai pesanan") dan tab Harga.
- Hari 2, Pak Kades mengenalkan Mbak Rini dan menyebut daftar pegawai di buku harian: tab **Pegawai** muncul.
- Hari 2, Bu Sumi kasbon dan membuka tab **Catatan**. Bu Sumi: "Pak, ngutang beras 3 kilo dulu ya. Hari 4 saya bayar, pas suami gajian. Catat aja di buku Bapak." Setelah dikasih: "Nah, udah kecatat tuh di buku kuning. Hari 4 saya lunasin, Pak." Pembeli berikutnya datang otomatis.
- Hari 3, petugas menambah aturan wajib kontan di tab **Aturan** (tab ini sudah ada sejak hari 1). Papan aturan di layar pagi muncul mulai hari 2.
- Setiap ada aturan baru (hari 3, 4, 6, 8), tombol kuning dapat titik merah dan tab Aturan diberi tanda sampai dibuka. Begitu juga tab Pegawai kalau ada pegawai bolos hari itu.
- Catatan berisi kejadian penting, bukan cuma utang: janji bayar DP ke Anton di hari 14, ancaman ormas, janji Pak Bondan, titipan Pak Darto. Nanti pengingat pinjol juga masuk sini.
- Kasbon = minta gratis dengan alasan. Mulai hari 3, memberi = melanggar, menolak = taat aturan (lihat penilaian dua dimensi di design.md). Kasbon warga biasa tidak dicatat dan tidak pernah dibayar; petugas Agrinanas bilang begitu di hari 3. Hanya Bu Sumi (event cerita) yang dicatat dan kembali membayar di hari 4 dengan bonus Kepuasan +3.
- Barang kurang: pembeli tetap bayar sesuai yang didapat, Kepuasan tetap turun.
- Barang lebih dari pesanan (tanpa toleransi): melanggar aturan "Kasih sesuai pesanan" yang disebut Pak Kades di hari 1. Integritas −2, Kepuasan +1, stempel MELANGGAR. Pembeli hanya bayar sesuai pesanan dan berkomentar senang.
- Stempel satu kata: **PAS** hijau, **KURANG** oranye, **DITOLAK** merah (permintaan sah), **MELANGGAR** merah, **DIBATASI** biru, **DITOLAK** biru (permintaan melanggar). Angka detail ada di gelembung dekat tamu.

## Layar depan dan simpanan

- Layar depan memakai desain senja dari mockup (Cover C): judul Kopdes Manager Story, tagline "Satu kopdes. Banyak godaan.", empat warga di depan kopdes.
- Ada simpanan: **Lanjutkan** (menampilkan hari dan Kas Kopdes) di atas, **Mulai Baru** di bawah. Mulai Baru meminta konfirmasi karena simpanan lama akan ditimpa.
- Belum ada simpanan: **Mulai Baru** di atas, Lanjutkan abu-abu.
- Game tersimpan otomatis di browser setiap pagi (awal hari). Lanjutkan membuka pagi hari terakhir yang tersimpan.
- Format simpanan: `localStorage['kopdesSave'] = {v: 1, s: {...}}`. Hanya kolom yang perlu dibawa antar hari yang disimpan (hari, kas, dompet, meter, pegawai, tunggakan, flags cerita, catatan, event terjadwal, warga pindah, status ormas, fitur yang sudah terbuka). Antrean pembeli, stok, dan isi meja dibuat ulang tiap pagi. Simpanan dengan versi lain diabaikan; naikkan `SAVE_VER` kalau struktur state berubah.
- Animasi layar depan: langit berganti biru ke oranye lalu kembali biru, berulang (24 detik per putaran), awan bergerak, lampu jendela kopdes menyala berkedip, warga bergerak idle, balon ucapan warga bergantian ("Beras ada, Pak?", "Bayar besok ya…"), judul jatuh dan memantul saat dibuka. Semua mati kalau HP disetel kurangi gerakan.
- Setelah game over atau ending, simpanan dihapus dan "Main lagi" kembali ke layar depan.
- Tombol ✕ di kanan atas HUD membuka konfirmasi "Keluar ke layar depan?" (kemajuan sejak pagi hilang, simpanan pagi tetap ada).

## Jendela toko dan jam dinding

- Langit di jendela toko dan jam dinding mengikuti jalannya hari. Pengunjung pertama = 0% (jam 08.00, biru muda), pengunjung terakhir = 100% (jam 17.00, jingga), apa pun jumlah pengunjungnya (paling banyak 8 langkah).
- Urutan warna: biru muda, biru terang, biru pucat, kuning hangat, oranye sore, jingga. Matahari kecil bergerak melengkung dari kiri ke kanan.
- Jam dinding: kedua jarum langsung loncat ke posisi baru setiap pengunjung baru datang, tanpa animasi putar.
- Setiap perubahan berjalan halus sekitar 2,5 detik.

## Bayar duluan acak

- Hari 6–14, peluang 20% per hari (maks satu): satu pembeli acak membayar barang untuk besok. Di baris pesanan, barang titipannya tampil sebagai "2 kg (besok)" (hanya pembeli dengan pesanan maks 2 barang, supaya muat). Uang masuk Kas Kopdes kalau dia dilayani; catatan otomatis di tab Catatan.
- Hari berikutnya orang yang sama pasti datang di paruh awal antrean, label "Katanya sudah dibayar". Tunjuk catatannya → PAS. Ditolak → DITOLAK merah, Kepuasan −2. Barangnya ikut dihitung di kiriman.
- Tidak ada bayar duluan di hari 15 (hari terakhir), jadi catatan tidak pernah hangus.
- Penipu acak mulai hari 11 (peluang 10%): mengaku sudah bayar tanpa catatan. Tunjuk "Wajib bayar kontan" → DITOLAK biru.

## Pegawai sebagai tamu

- Tamu cerita pegawai (Mbak Rini hari 9, Teh Imas hari 15) hanya datang kalau pegawai itu hadir hari itu. Kalau dia bolos atau sudah mundur, event-nya dilewati (tidak ada izin hari 10, tidak ada pinjaman dan izin hari 16–17). Pak Ujang dikecualikan.

- Kalau yang datang pegawai (Teh Imas hari 4, Mbak Rini pamit izin hari 9, Asep hari 10), papan nama dan meja menulis **pegawai**, bukan tamu ("Pegawai, tidak belanja").
- Mbak Rini pamit izin ambil rapor (untuk hari 10) di hari 9 sebagai pengunjung pertama, sebelum pembeli.

## Tab Pegawai

Urutan pegawai di semua layar (pagi, buku harian, malam) mengikuti tanggal masuk: Mbak Rini, Teh Imas, Pak Ujang, Asep. Format sederhana: nama pegawai di kiri, status hari ini di kanan: **Hadir**, **Tidak masuk** (gaji belum dibayar 1× atau 2×, izin, Mbak Rini saat tambahan seragam tidak dibayar, Pak Ujang selalu), atau **Mundur** (gaji belum dibayar 3×, tetap tampil di daftar).
- Pengunjung di layar siang bergerak idle: turun sedikit lalu kembali (bukan naik, supaya badan bawah tidak terlihat terpotong). Mati kalau HP disetel kurangi gerakan.

## Stok habis

Kalau stok satu barang habis, baris barang di layar siang menampilkan label merah **STOK HABIS** dan latar barisnya kemerahan. Di popup Siapkan, angka stok juga diganti label merah yang sama (telur: "gudang habis").

## Tutorial kas (hari 1)

Petugas Agrinanas menjelaskan angka di kanan atas adalah kas kopdes (modal awal 100 ribu, uang jualan masuk ke situ) sebelum menyebut setoran 650 ribu ke Pak Kades tiap 7 hari.

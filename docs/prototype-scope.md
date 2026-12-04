# Kopdes Story: scope prototipe (hari 1–10)

Dokumen ini adalah spesifikasi untuk prototipe berikutnya di `index.html`. Desain umum ada di [`design.md`](design.md), karakter di [`characters.md`](characters.md), dan event 30 hari di [`story-events.md`](story-events.md).

## Scope

**Masuk prototipe:**
- Paling banyak 8 pengunjung per hari, termasuk tamu cerita. Tamu gajian dan setoran selalu datang pertama.
- Tidak ada toko tutup lebih awal.
- Hari 1–10, layar pagi, siang, dan malam sesuai layout responsif yang sekarang.
- Aturan bertahap: dari "layani sesuai permintaan" sampai batas beras, kontan, batas minyak, dan telur retak.
- Tamu pengenalan untuk setiap hal baru, termasuk dua tamu tutorial di hari 1.
- Petugas kabupaten: tutorial, pengumuman aturan, dan gajian hari 5 dan 10.
- Setoran hari 7.
- Anton hari 3 dengan target DP Rp 1 juta hari 14 (prototipe berhenti sebelum DP ditagih).
- Tab Catatan di buku harian, bisa ditunjuk ke pembeli.
- Ormas versi baru: kunjungan 1 di hari 6 (minta barang), penolakan dihitung.
- Opsi malam dibuka tamu (kerja online hari 5, silaturahmi hari 6), aturan capek baru.
- Event bersambung: Bu Sumi, Mbah Inah, Kang Dedi, Mbak Rini minta tambahan.
- UI hanya menampilkan yang sudah dikenalkan (lihat [`design.md`](design.md), bagian "Yang belum dikenalkan tidak boleh kelihatan").
- Istilah: tidak ada "stasiun" atau "kerjakan sendiri", tombol cukup **"Siapkan"**.

**Belum masuk (hari 11 ke atas):** twist harian (Asep live), pinjol, tagihan Anton, ormas kunjungan 2–5, gaji telat, ending hari 30. Prototipe ditutup dengan layar "Prototipe selesai" setelah malam hari 10.

## Event hari 1–10

### Hari 1
- **Tanpa layar pagi.** Langsung mulai siang.
- **Aturan:** layani sesuai permintaan pembeli. Kasbon masih boleh.
- **Siang:**
  1. **Petugas kabupaten** (tamu pertama): menjelaskan kontrak. Ada aturan dari kabupaten, gajian tiap 5 hari, setoran tiap 7 hari, dan evaluasi di hari 30.
  2. **Pak Kades** (tamu kedua): ikuti aturan, siapkan barang di counter lalu serahkan, sisa stok malam dijual kulakan, dan tiap pagi ada kiriman stok.
  3. Sekitar 4 pembeli, cuma minyak dan beras, disiapkan dengan tombol "Siapkan".
- **Malam:** catatan harian, buku kas, listrik dan kebersihan. Kegiatan malam hanya tidur.

### Hari 2
- **Pagi:** grup WA, papan aturan, stok kiriman. Belum ada bagian pegawai.
- **Siang:**
  - **Bu Sumi** minta kasbon beras 3 kg: "Hari 4 saya bayar." Masih boleh, jadi pemain tinggal memutuskan percaya atau tidak.
    - **Tutorial Catatan:** kalau dikasih, Bu Sumi bilang "Dicatat ya, Pak, biar nggak lupa." Tab Catatan muncul di buku harian dengan entri utangnya.
    - Kalau ditolak: "Ah pelit!", Kepuasan sedikit turun.
  - **Pak Kades:** "Besok Mbak Rini mulai bantu pegang beras. Beras juga mulai dibatasi."

### Hari 3
- **Aturan baru:** beras maks 5 kg per orang.
- **Pagi:** kartu cerita "Pegawai baru: Mbak Rini". Bagian pegawai mulai muncul.
- **Siang:**
  - Mbak Rini masuk. Baris Beras menampilkan wajahnya dan tombol − +.
  - **Bu Tejo** minta beras 8 kg, lalu **Pak RT**: "Itu ada batasnya, Dik. Buka bukunya, tunjukin." Dia juga bilang besok Teh Imas mulai bantu.
  - **Anton:** "Ikut gw ke Jepang, bro. DP dulu Rp 1 juta hari 14." Kas Pribadi muncul.
- **Malam:** baris gaji Mbak Rini muncul.

### Hari 4
- **Pagi:** kartu "Pegawai baru: Teh Imas". Baris target "DP Anton: Rp 0 / Rp 1 juta · 10 hari lagi".
- **Siang:**
  - Teh Imas masuk dan memegang minyak.
  - **Bu Sumi** datang bayar beras dan memberi lebih, kalau di hari 2 dia dipercaya. Entri utangnya hilang dari Catatan.
  - **Pak Darto** beli minyak sambil bayar duluan beras 3 kg untuk istrinya. Entri baru di Catatan.
  - **Petugas kabupaten:** "Kemarin banyak yang ngutang ya, Pak? Mulai besok wajib kontan. Besok saya datang lagi, sekalian gajian."
- **Malam:** gaji Rini dan Imas.

### Hari 5
- **Aturan baru:** wajib bayar kontan (tidak ada kasbon atau gratis).
- **Siang:**
  - 💰 **Petugas kabupaten (gajian), tamu pertama:** rekap pelanggaran dan tagihan, gaji masuk ke Kas Pribadi, ada opsi kasih amplop. Dia juga mengabarkan minyak dibatasi mulai besok.
  - **Bu Darto:** "Coba dicek catatannya, Pak. Suami saya sudah bayar kemarin." Pemain membuka tab Catatan dan bisa menunjuknya.
  - Pembeli pertama yang minta kasbon dan harus ditolak dengan menunjuk aturan kontan.
  - **Mas Gilang** menawarkan kerja jadi admin olshop.
- **Malam:** opsi **kerja online** terbuka.

### Hari 6
- **Aturan baru:** minyak maks 2 L per orang.
- **Siang:**
  - **Mbah Inah** sakit dan minta minyak serta beras gratis.
    - Ditolak → besok pagi kabar ambulans, Kepuasan −8.
    - Dikasih → cucunya datang di hari 9.
  - **Ormas kunjungan 1:** minta beras 2 kg gratis "buat posko". Ditolak → dihitung penolakan ke-1, mereka mengancam: "Hati-hati di jalan pulang, Pak."
  - **Pak Kades:** "Malam ini main ke rumah dong."
- **Grup WA hari 7 (pagi):** Pak Kades: "Hari ini setoran perdana ya, Dik." Sehari sebelumnya, di malam hari 6, catatan harian juga mengingatkan.
- **Malam:** opsi **silaturahmi** terbuka.

### Hari 7
- **Siang:**
  - 🏛️ **Pak Kades menagih setoran, tamu pertama,** lewat popup: setor penuh, setengah, atau tolak.
  - **Pak Ujang** (tamu ngobrol): "Saya pegang grup WA aja ya, Pak."
  - **Petugas kabupaten:** "Besok ada kiriman telur. Yang retak jangan dijual."
- **Malam:** baris gaji Pak Ujang muncul, dengan keterangan "tak pernah masuk".

### Hari 8
- **Aturan baru:** telur retak dilarang dijual.
- **Pagi:** kartu "Telur mulai dijual". Kotak telur muncul di stok. WA pribadi dari Anton: "Sisihin dikit tiap malam, nggak ada yang ngitung."
- **Siang:**
  - Baris Telur muncul, belum ada pegawainya, jadi pakai tombol "Siapkan" dengan rak telur.
  - **Kang Dedi** menyogok Rp 50 ribu: "Besok minyak 4 liter ya." Terima atau tolak. Kalau diterima, janjinya masuk Catatan.
  - **Pak Darto:** "Ada orang kota mau borong beras, bayar dobel."
- **Malam:** baris **"Sisihkan dikit"** muncul.

### Hari 9
- **Siang:**
  - **Kang Dedi** minta minyak 4 L, padahal batasnya 2 L. Hanya terjadi kalau sogokannya diterima.
    - Dikasih 4 L → pelanggaran.
    - Ditolak → dia ngomel, besok mengadu di grup WA.
  - **Haji Asim** (tengkulak) mau beli apa saja dengan harga dua kali lipat.
  - **Cucu Mbah Inah** membawa amplop Rp 100 ribu, kalau Mbah Inah dulu ditolong. Terima atau tolak.
  - **Mbak Rini** minta tambahan Rp 30 ribu untuk seragam SD anaknya.
- **Malam:** baris "Tambahan Mbak Rini". Kalau tidak dibayar, besok dia bolos.

### Hari 10
- **Aturan:** tidak ada perubahan. Batas beras dan minyak tetap sama seperti sebelumnya.
- **Pagi:** kartu "Pegawai baru: Asep". Asep memegang telur.
- **Siang:**
  - 💰 **Petugas kabupaten (gajian kedua), tamu pertama.**
  - **Teh Euis** mengaku "kemarin sudah dibayar adik saya", padahal tidak ada di Catatan.
  - **Asep:** "Besok saya izin TikTok live ya, Pak." Pengenalan untuk twist hari 11.
- Kalau Mbak Rini bolos dan beras disiapkan sendiri seharian, malamnya hanya bisa tidur.
- **Malam:** baris gaji Asep, lalu layar "Prototipe selesai".

## Aturan umum hari 1–10
- **Capek:** setelah kerja online atau silaturahmi, malam berikutnya hanya bisa tidur. Begitu juga kalau pegawai bolos dan barangnya disiapkan sendiri seharian.
- **Pegawai tidak digaji:** 1× telat masuk, 2× bolos, 3× mundur.
- **Minta tambahan tidak dibayar:** bolos sehari, lalu normal (tidak dihitung gaji telat).
- **Ormas:** penolakan ke-1 hanya ancaman. Akibat penolakan berikutnya baru terasa di hari 11 ke atas.

## Yang tampil per hari

| Elemen | Mulai muncul |
| --- | --- |
| Layar pagi | Hari 2 |
| Tab Catatan | Hari 2 (kalau Bu Sumi dipercaya), atau hari 4 (Pak Darto) |
| Bagian pegawai di pagi, tombol − + | Hari 3 |
| Kas Pribadi, target DP Anton | Hari 3 |
| Baris gaji pegawai di malam | Hari 3 |
| Kerja online | Malam hari 5 |
| Silaturahmi | Malam hari 6 |
| Telur (stok, baris siang, aturan retak) | Hari 8 |
| Sisihkan dikit | Malam hari 8 |

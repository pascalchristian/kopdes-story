# CLAUDE.md — panduan handover untuk agent

Game: **Kopdes Manager Story** (Kopdes Story). Sim jenaka manajer Koperasi Desa Merah Putih di Desa Sukamundur. Gaya pixel ala Kairosoft, keputusan ala *Papers, Please*. HP portrait (360×640). Prototipe = hari 1–30.

Pemilik proyek: Pascal. **Selalu balas dalam Bahasa Indonesia.**

## Cara kerja dengan Pascal

- **"Diskusikan dulu" / "jangan implementasi dulu" / "draft dulu"** → jangan ubah kode. Berikan draft atau opsi, sertakan saran, lalu tunggu jawaban.
- **"Tampung"** → catat di `docs/feedback.md` (atau dokumen yang relevan), jangan implementasi.
- **Tes singkat saja.** Tes terarah untuk perubahan yang dibuat (Playwright, beberapa kasus). Tes lengkap hanya kalau diminta ("full test").
- **Playtest pakai agent** harus seperti pemain sungguhan: hanya lihat screenshot dan ketuk layar, tanpa baca kode, console, atau dokumen.
- Tunjukkan dialog baru dalam bentuk draft dulu kalau Pascal minta draft. Saat implementasi, cek dengan screenshot bahwa tiap kalimat muat di kotak dialog (maksimal 3 baris, sekitar 130 karakter). Kalau terpotong, pecah jadi dua kalimat.

## Alur kerja setiap perubahan

1. Edit prototipe (sumber kerja: `/home/claude/kopdes/index.html` di sesi lama; di repo: `index.html`).
2. Cek sintaks JS dan tes singkat.
3. Publish artifact prototipe (slug `38b66e65-c81b-4a20-a61b-d03fd779774a`, judul "Kopdes Story Prototipe") memakai versi live sebagai `base_version`.
4. Salin ke repo `index.html`.
5. Perbarui dokumen di `docs/` yang terdampak (terutama `dialog.md` kalau dialog berubah).
6. Commit dan push ke `origin` (github.com/pascalchristian/kopdes-story).

Cek sintaks cepat:
```bash
node -e "const s=require('fs').readFileSync('index.html','utf8');s.match(/<script>([\s\S]*?)<\/script>/g).forEach(x=>new Function(x.replace(/<\/?script>/g,'')));console.log('js ok')"
```

Harness tes (Playwright Python, Chromium di `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`):
```bash
cp index.html /tmp/t/test.html && sed -i 's/let S,timer;/let S,timer;window.ev=x=>eval(x);/' /tmp/t/test.html
```
Lalu `page.evaluate('x=>window.ev(x)', "...")` untuk menjalankan kode di dalam scope game, misalnya `localStorage.clear();newGame();clearInterval(timer);S.day=8;startDay()`. Klik `#go` sampai habis untuk masuk siang. `arrive()` memanggil pengunjung ke-`S.qi`, `serve(cur())` menyerahkan meja.

## Isi repo

| Path | Isi |
| --- | --- |
| `index.html` | Prototipe satu file (vanilla JS, ~920 baris). Tidak butuh build |
| `docs/design.md` | Desain dan angka balancing yang diterapkan |
| `docs/prototype-scope.md` | Scope dan event hari 1–15 (hari 16–30 dirujuk ke story-events) |
| `docs/dialog.md` | **Semua dialog story event hari 1–30** (sumber review dialog) |
| `docs/story-events.md` | Event 30 hari, alur Anton → Myanmar, pinjol, ormas, ending |
| `docs/characters.md` | Karakter |
| `docs/feedback.md` | Tampungan feedback, hasil playtest, simulasi, backlog |
| `mockup/`, `archive/` | Mockup UI dan versi lama |

## Arsitektur prototipe (index.html)

- **State** `S` (objek global). `defaultState()`, `newGame()`, `startDay()`, `saveGame()` (localStorage `kopdesSave`, `{v:1, s:{SAVE_KEYS}}`, disimpan di awal tiap hari).
- **Animasi:** Mulai Baru pakai `newGameFade()` (pudar hitam lalu siang hari 1). Pesan WA pagi muncul satu per satu dengan efek pop (`.wa.wapop`, sekali per hari lewat `S.waAnim`, ketuk grup WA = tampil semua).
- **Fase:** pagi (`renderPagi`/`pagePagi`, grup WA + papan aturan + kartu) → siang (`tick` tiap 50 ms, antrean `S.queue`, `arrive`, `serve`) → malam (`renderMalam`, `endDay`).
- **Data cerita:**
  - `G` = tamu cerita (`lines`, `dyn()`, `dec` kartu keputusan, `onLine`, `end`). Kunci yang muncul belakangan menimpa yang awal.
  - `SQ[hari]` = jadwal event per hari `[posisi, item]`; item bisa `guest`, `buy`, `free` (kasbon/gratis, `claim`, `story`), `pungli` (ormas), `tengkulak`, dengan `if:()=>...` opsional.
  - `WA[hari]` = grup WA pagi. `CAST` = warga (pembeli), `story:true` = tidak muncul acak. `NPC` = tampilan tamu/pegawai. `STAFF` = rini, imas, ujang, asep.
  - `S.later` = kejadian yang muncul di pagi hari tertentu. `S.carry` = kartu pagi besok. `S.notes` = catatan buku harian.
- **Penilaian dua dimensi** (`serve`): semua transaksi di meja (pembeli, kasbon, ormas, tengkulak, klaim) dinilai sama.
  - Integritas: melanggar −2 (lewat kuota, lebih dari pesanan, gratis mulai hari 3); DITOLAK biru (menolak permintaan melanggar) +1; lainnya 0 (PAS, DIBATASI, KURANG, permintaan sah ditolak).
  - Kepuasan: dapat semua +1, sebagian −1 (dibatasi sesuai aturan = 0, stempel DIBATASI), tidak dapat −2 (termasuk pergi karena kelamaan; DITOLAK biru (minta gratis, tengkulak, pengepul, minta lewat batas) = −1).
  - Stempel satu kata: PAS hijau, KURANG oranye, DITOLAK merah (sah) / biru (melanggar), MELANGGAR merah, DIBATASI biru.
  - Akibat cerita (ormas, WA tengkulak −4, Mbah Inah −8, Pak Bondan ingkar janji) tetap terpisah.
- **Kasbon = minta gratis.** Hanya Bu Sumi (cerita) yang dicatat dan membayar (hari 4, Kepuasan +3). Warga biasa keceplosan tidak akan bayar (`KB_SAY`, `KB_ALL`).
- **Stok:** satu inventori per barang. Kiriman: hari 1–2 semua permintaan ×1,25+1; hari 3–5 pembeli bayar ×1,25+1; hari 6+ (minyak langka) ×1,1+1. Ormas/tengkulak tidak dihitung. Rak telur hanya visual; telur retak = hiasan berlabel RETAK, tidak bisa diketuk.
- **Aturan** (`RULES`, `ruleObjs`): "Kasih sesuai pesanan" (hari 1+), "Wajib bayar kontan" (hari 3+), beras maks 5 kg/orang/hari (hari 4+), minyak maks 2 L/orang/hari (hari 6+; "per hari" supaya jelas pesanan bayar-duluan untuk besok tidak dihitung hari ini), "Dilarang beli untuk dijual lagi" (hari 12+, pembeli `resell`, pedagang Mang Acid/Ceu Odah). Tab Aturan di buku harian sejak hari 1.
- **Pegawai tidak digaji:** 1× dan 2× bolos, 3× mundur (tidak ada status telat). Pak Ujang tidak pernah masuk dan tidak pernah mundur. Tamu dan pesan WA pegawai yang bolos hari itu atau sudah mundur tidak muncul (filter di `genQueue`; Pak Ujang dikecualikan). Antrean maksimal 8 orang termasuk pengambil titipan. Pegawai izin (`isIzin`) tidak digaji: baris "(izin)" Rp 0, tidak dihitung tunggakan.
- **Asep live** (`liveNow()`, hari 11+ selama Asep hadir): pelanggaran di meja Integritas ×2.
- **Utang di HUD:** chip merah muda ikon rantai (`IC_U`, token `[U]` di sub opsi kartu) muncul setelah pinjam pertama (`flags.pinjol`), nilainya `flags.utang` (ubah lewat `setU(n)` supaya muncul gelembung dan delta: naik merah, turun hijau). Kartu penjelasan `debtIntro` sekali (`flags.utangIntro`), dipanggil lewat `introThen` bersama `walletIntro`.
- **Hari 14–15:** pinjol Mas Rendy (`flags.pinjol`), DP Anton (`flags.dp` / `flags.antonGone`), Teh Imas pinjam (`flags.imasLoan`, izin 16–17 lewat `flags.imasIzin`).
- **Setoran mingguan** `setor(d)`: 650/700/750/800rb (naik tiap 7 hari). Kartu: Setor penuh I +3 / Setor sebisanya (kas kurang, semua kas) −15 / Tolak −30. Kiriman buffer ×1,25 (hari 1–5), ×1,1 (6–15), ×1 (16+).
- **Selisih kas** (`S.selisih`): dari tombol Sisihkan, uang ormas hari 27, dan bagian Kas Kopdes saat bayar pinjol hari 28. Malam hari 25+ ada centang "Tutup selisih kas" (pribadi → kas); kalau dicentang, Sisihkan disembunyikan. Transfer ke Anton (`flags.lunas`; tombol dan catatan transfer baru muncul setelah Anton minta di hari 24, catatan `antonfee`; malam 24–26 → `flags.transfer`), lalu pilihan "Berangkat sama Anton" malam 27–29 → `endingMyanmar()` (warga K>75 / KBRI I>90 & tanpa selisih kas & tanpa amplop / disekap).
- **Ending** setelah malam hari 29, layar hari 30 (`LAST=30`, `ending()`): selisih>0 → mutasi Papua; I>75 & K>75 & setoran tidak pernah kurang (`flags.kurangSetor`) & tidak pernah terima amplop (`flags.sogok`) → Teladan; selain itu Aman. Layar ending 2 halaman: `endScreen({...,story,epi})` memanggil `storyPage(lines)` (halaman 1 layar hitam, baris dinamis dari `storyTail(pergi,go)`), lalu koran halaman 2 dengan epilog `epiLines(mode)` (`stay`/`pergi`/`go`; Aman/Papua yang pernah terima amplop: Bondan "diwawancarai petugas"). Game over: Integritas/Kepuasan 0, pinjol, ormas.
- **Hari 16–20:** kiriman buffer ×1 (Pak Kades), Bu Tejo/Bu Yati (`flags.yati16` full/cut → WA 17; catatan `type:'minta'` dari Bu Tejo bisa ditunjuk ke Bu Yati untuk memotong pesanan jadi 2 kg (foil, hasilnya KURANG biasa); item SQ `noteAdd`), aturan lansia minyak maks 3 L hari 18+ (`isOld`, `maxFor`, catatan daftar lansia), Kang Ujo hari 18 (`flags.ujo`), pinjol `flags.utang`/`flags.due` (kartu pagi "Bayar pinjol" seperti kartu Anton) + teror WA (`flags.teror`, Kepuasan −2/pagi), ormas kunjungan 3. Item SQ bisa punya `say:{full,short,limited,refused}` dan `flagFull`.
- **Hari 21–25:** setoran 3, Mas Rendy lalu pelunasan Anton (`flags.lunas`, catatan berangkat hari 27), Mas Rendy tagih/gali lubang ×1,5/tawar baru (jatuh tempo 26), Pak Ujang minta naik gaji (`flags.ujangNaik` → gaji Rp 40rb), urunan atap SD dari Kas Pribadi (`flags.sekolah` kalau Rp 1jt), Anton minta Rp 800rb (`ANTON_FEE`, catatan `antonfee`), hari 25 gaji ditahan (`S.gajiTahan`) + catatan selisih (`selisihNote`).
- **Hari 26–29:** Mas Rendy (bayar / mundur 28 + teror / pinjam Rp 1jt → Rp 1,5jt; gali lubang ×1,5 hanya hari 21), WA "DP hangus" kalau tidak transfer, ormas kunjungan 4 (kartu Rp 300rb dari Kas Kopdes, selisih kas +Rp 300rb) lalu tengkulak, hari 28 Mas Rendy dulu (bayar / pakai Kas Kopdes + selisih / beking ormas kalau `ormasYes`≥3 / tolak = game over) baru setoran 4, hari 29 sapaan perpisahan sesuai Kepuasan (`BYE`).
- **Tengkulak** ikut aturan "dijual lagi" mulai hari 12: tunjuk aturan = DITOLAK biru, jual berapa pun = MELANGGAR.
- **Evaluasi petugas** punya kriteria ke-4 setoran, hanya hari 10/15/25 (`flags.setorMiss`).
- **Ormas** (`ormasCount`): kunjungan 1 (hari 6) tidak dihitung; kunjungan 2–4 (`visit`) dihitung. Tolak ke-1 diancam, ke-2 dipalak Rp 150rb (kalau Asep live saat penolakan ke-2, lusanya ormas minta maaf dan uang kembali, `LATERK.balik`), ke-3 game over pagi berikutnya kecuali Asep live di ketiga penolakan (`ormasLive`, `flags.ormasViral`). `ormasYes` = jumlah memberi (beking hari 28).
- **Debug:** buka dengan ketuk pojok kiri atas 5× berturut-turut (sekali lagi untuk tutup). Menu dikelompokkan: Hari (mundur/skip), Lompat ke (11/16/21/26), Uang (Kopdes/Pribadi ±100rb, Pinjol ±250rb), Bar (±10), Ormas 3/3. Chip Kas Pribadi/Utang di HUD muncul begitu nilainya >0. Tombol lompat ke hari 16/21/26 (`dbgJump`), dan tiga tombol ormas (`dbgOrmas`, tanpa pindah hari): tolak 3/3 viral, tolak 3/3 game over, bayar 3/3 beking. Setelah dipakai (`flags.ormasDbg`), kunjungan ormas tersisa dilewati dan hasilnya muncul pagi hari 28. Tombol Pinjol ±250rb (`dbgPinjol`) mengubah utang; jatuh tempo ikut kunjungan Mas Rendy berikutnya (19/21/26/28).

## Konvensi konten

- **PT Agrinanas Pangan Nusantara** (pelesetan BUMN pengelola kopdes). Petugasnya "Petugas Agrinanas", nada korporat (KPI, SOP, offboarding, update). Jangan pakai nama perusahaan sungguhan. Jangan pakai kata "kabupaten" untuk pemberi aturan/harga/kiriman/gaji.
- Format uang di tampilan: **"Rp 50rb"**, "Rp 1jt" (`kasS`: rb tanpa desimal, dibulatkan ke atas; desimal hanya untuk jt, maks 3 angka). Obrolan bebas boleh "50 ribu".
- Sapaan untuk manajer: "Pak Manajer" (petugas), "Dik" (Pak Kades), "Bro" (Anton), "Le" (Mbah Inah, Mbah Karto).
- Istilah: "meja" (bukan counter). Stempel tanpa alasan di stempelnya; angka detail di gelembung.
- Dialog jangan membocorkan mekanik atau rumus (misalnya jangan bilang kiriman dihitung dari pembeli).
- Telur retak boleh disebut sebagai flavour, tanpa efek gameplay.
- Pak Bondan (juragan katering) = penyogok hari 8–9, lalu datang lagi acak hari 10–27 (25%/hari, 50% mulai hari 15, amplop selalu Rp 50rb, `G.bondanR`, `S.bdOffer`; terima = Integritas −4, −8 kalau live; tolak = +1; kalau terima, besok pasti datang via `S.bondanRet`, item buy `promise`; kalau janji tidak dipenuhi, `flags.bondanIngkar` → kunjungan berikutnya dibuka "Kemarin kerja sama kita kurang lancar…"). Satu-satunya penyogok. Kang Dedi = pembeli acak biasa.

## Keputusan terbuka

- Simulasi ulang batas ending setelah sistem dua dimensi.
- Sisa temuan playtest di `docs/feedback.md` (P3 alasan hasil tidak tampil, P4 "Bertahan 11 hari", P9–P11, P13, P15–P21).

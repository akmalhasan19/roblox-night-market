# Night Market Tycoon — Panduan Detail 2D / UI

> Dibuat: 9 Desember 2026 · Status: DRAFT pendamping blueprint · Terkait: Bagian 8.2 blueprint utama
> Semua isi file ini berstatus 🎯 (keputusan desain pemilik proyek + saran AI), bukan data platform.
> Format pencatatan: **naratif per layar/komponen + satu tabel ukuran aset** (pilihan pemilik, 9 Des 2026).
> Saudara file: `Night-Market-Tycoon-Model-3D-Guide.md` (Bagian 8.1) — kamus warna & mood dipakai bersama.

## 0. Log keputusan sesi UI

| Dimensi | Keputusan pemilik |
|---|---|
| Gaya panel | **Tiket karnaval**: tepi stripe merah-krem, lubang perforasi, stempel |
| Font | **Fredoka One** (judul) + **Gotham SS Medium** (angka/teks) — bawaan Roblox |
| Ikonografi | **Mini-3D**: ikon ala miniatur 3D shading lembut, dirender dari mesh dunia |
| Feedback | **Pop hangat**: squash-stretch kecil + glow emas, 150–250 ms, tidak berisik |
| Layout HUD | **Bawah-tengah**: info di atas tengah, aksi besar di bawah (jangkauan jempol) |
| Ukuran | **Jempol**: sentuh ≥44 px, aman dari notch, teks ≥14 pt, uji ponsel menengah |
| Thumbnail | **"Ramai orang"**: keramaian NPC + Street Goal menyala sebagai penjual utama |
| Cakupan panduan | Wireframe zona · Animasi & SFX · Copywriting (tabel aset tetap disertakan) |

---

## 1. Arah visual UI dalam satu paragraf

UI Night Market Tycoon adalah **tumpukan tiket dan papan karnaval yang kamu pegang di tangan**: setiap panel terasa seperti tiket fairground — tepi stripe merah-krem, sisi berlubang perforasi, stempel "TERBELI" yang menempel dengan bunyi lembut — sementara ikonnya adalah foto miniatur dari barang-barang dunia yang sama (wok, sate, lampion) yang dirender dengan satu rig cahaya hangat. Fredoka One yang bulat dan ceria menjadi suara judul; Gotham SS Medium yang tenang mengurus angka. Prinsip besarnya: **UI tidak bersaing dengan dunia malam yang hangat — UI adalah bagian dari dunia itu**, seperti petugas jadwal shift yang menempelkan tiket ke papan. Panel tidak pernah muncul tiba-tiba: semuanya pop dengan squash-stretch kecil dalam 150–250 ms, lalu diam. Meriah datang dari dunia 3D dan momen bersama (gong, confetti Street Goal), bukan dari UI yang terus berkedip.

---

## 2. Aturan global UI (berlaku untuk semua layar)

1. **Anatomi panel tiket.** Setiap panel = bingkai luar stripe merah-krem tebal 8–10 px (stripe 45°, 4 uliran) → tepi perforasi (deretan setengah lingkaran kecil, radius 4 px, jarak 12 px) → bidang dalam krem solid #F5E6C8 → header band warna merah dengan judul Fredoka One putih-krem → sudut kanan-atas kap tempel stempel kecil sebagai penutup (jika ada status). Struktur yang sama diulang di semua ukuran, dari toast kecil sampai layar penuh, supaya UI terasa satu keluarga.
2. **Keterbacaan di atas malam.** Teks utama selalu arang #2E2A26 di atas krem; teks krem #F5E6C8 hanya di atas merah atau emas; dilarang menaruh teks abu di atas dunia 3D langsung tanpa chip latar. Overlay malam (arang #2E2A26, opacity ±60%) dipakai di belakang semua layar penuh.
3. **Standar sentuh.** Target sentuh minimum 44×44 px (≈56×56 px untuk tombol aksi utama), jarak antar target ≥12 px, konten penting menjauh dari area notch 24 px dan area gestur sistem bawah 32 px. Teks minimum 14 pt; angka mata uang minimum 18 pt Gotham SS Medium. Semua diuji di ponsel kelas menengah (selaras Bagian 6.8 blueprint).
4. **State tombol wajib lengkap.** Default (warna penuh) · tekan (skala 0,95 + tone sedikit gelap, 80–120 ms) · hover (hanya di PC, naik 2 px) · nonaktif (desaturasi 40% + ikon gembok kecil) · proses (spinner mini di tengah tombol, dilarang tombol berkedip). Satu set 9-slice dipakai di semua ukuran.
5. **Pipeline ikon mini-3D.** Semua ikon dirender dari aset dunia, bukan digambar baru: satu rig Studio tetap (kamera 3/4 dari atas-kiri, jarak 4–6 stud, satu KeyLight hangat #FFD98A + fill lembut, latar krem polos) memotret mesh hidangan/prop yang sudah ada → ekspor 256×256/128×128. Untuk ikon yang tidak punya mesh (buff, mata uang), buat prop mini ≤500 tri khusus rig ikon. Satu rig = semua ikon otomatis satu gaya.
6. **Warna dari satu kamus.** Palet UI diturunkan penuh dari kamus warna panduan Model 3D Bagian 3; satu-satunya tambahan adalah hijau sukses yang meminjam hijau tanaman #4E7A3A — dilarang menambah hue baru (tidak ada biru error standar, tidak ada pink notifikasi).
7. **Teks lewat satu modul.** Semua string UI keluar dari satu modul teks (Bagian 8.5 blueprint, siap lokalisasi); dilarang hardcode string di skrip UI. Basis bahasa Inggris sederhana, Indonesia termasuk lokal pertama.
8. **Performa.** Animasi UI hanya satu-shot (TweenService), tidak ada loop tween per frame; pembaruan angka pakai throttling 100 ms; panel yang tidak tampil di-Visible=false, bukan transparan.
9. **Naming convention.** `NMT_UI_<Komponen>_<Varian>` — contoh: `NMT_UI_TombolUtama_A`, `NMT_UI_IkonMenu_Sate_A`, `NMT_UI_PanelTiket_Besar_A`.

---

## 3. Kamus warna UI (turunan langsung dari dunia)

| Peran | Warna | Dipakai untuk |
|---|---|---|
| Latar panel | Krem #F5E6C8 | Bidang dalam semua panel tiket |
| Stripe dekoratif | Merah #E23B3B + krem berselang | Bingkai luar, header band, progres |
| Teks utama | Arang #2E2A26 | Semua teks di atas krem |
| CTA utama | Merah #E23B3B | Tombol aksi terpenting di layar (maks. satu per layar) |
| CTA premium | Emas #F2B33D | Semua tombol berhubungan Robux (ikon Robux resmi selalu menyertai) |
| Sukses | Hijau tanaman #4E7A3A | Checkmark quest, konfirmasi, angka + |
| Info/netral | Kayu muda #8A6F4D | Sub-teks, chip sekunder |
| Overlay malam | Arang #2E2A26 @60% | Latar layar penuh & modal |

Identitas mata uang dibedakan **bentuk, bukan hanya warna** (aman untuk buta warna): Koin = cakram emas bergelombang halus; Lampion = bentuk lampion merah bercahaya emas. Bentuk Koin bulat vs Lampion lonjong terbaca bahkan dalam abu-abu.

---

## 4. Wireframe zona layar (layar utama)

Notasi: `==` = stripe border, `····` = tepi perforasi, `[ ]` = tombol/target sentuh.

### 4.1 HUD in-game (pilihan pemilik: bawah-tengah)

```
        [(Koin 999)]   [Timer Shift 2:14]   [(Lampion 12)]
        [===== Street Goal: ▓▓▓▓░░░░ 62% (gong) =====]
                                                     [⚙][Toko]
 [Quest harian]
 [✓✓○]
                                        [Kunjungan]
        [Upgrade]  [ ( MASAK/SAJIKAN ) ]  [Kelola Menu]
                          [Koleksi]
```

- **Atas tengah** adalah baris informasi: chip Koin dan Lampion (bentuk tiket mini, angka Gotham), timer Shift tepat di bawahnya, lalu strip Street Goal selebar ±60% layar — tipis (16 px), mengisi dengan glow emas, ujung kanan berikon gong mini.
- **Bawah tengah** adalah baris aksi: tombol utama MASAK/SAJIKAN (72 px, merah, teks berubah sesuai state gameplay), diapit Upgrade (kiri) dan Kelola Menu (kanan); Koleksi kecil di bawahnya.
- **Sudut**: Quest harian kiri-atas (stiker tiket kecil dengan 3 titik progres), Pengaturan + Toko kanan-atas, Kunjungan kanan-bawah atas tombol utama.
- Toast notifikasi muncul tepat di bawah chip mata uang (lihat 6.4). Tidak ada elemen HUD yang beranimasi permanen selain bohlam kecil pada chip Street Goal (kedip 1 Hz).

### 4.2 Upgrade (daftar "tiket sobek")

Panel tiket besar di tengah; tiap upgrade = satu baris tiket sobek: kiri ikon mini-3D upgrade, tengah nama + efek satu baris, kanan harga dalam perforasi khusus (angka + ikon koin). Tombol beli = "tempel stempel": saat dibeli, stempel merah "TERBELI" menghentak 150 ms di tiket tersebut, lalu baris berubah hijau sukses. Level berikutnya tetap tampil sebagai tiket abu-desaturasi dengan ikon gembok. Feel: membeli upgrade terasa memotong tiket, bukan menekan angka.

### 4.3 Kelola Menu (hidangan)

Grid 2 kolom tiket mini per hidangan: ikon mini-3D 256 px, bintang level (0–5), harga upgrade di perforasi bawah. Hidangan terkunci tampil siluet gelap + tanda "?" — bukan disembunyikan, supaya pemain melihat ke mana progres mengarah (mendukung FTUE "hidangan ke-2" di menit 1:30–3:00 blueprint 3.5). Hidangan baru membuka dengan animasi stempel + uap kecil.

### 4.4 Toko (passes & produk)

Dua tab atas: "Passes" dan "Paket" (developer products). Semua item = tiket premium: bingkai luar berganti emas, harga selalu memakai ikon Robux resmi di samping angka. Tanpa countdown, tanpa "hanya hari ini" — kebijakan 4.4 blueprint. Ikon pass & produk dirender mini-3D dari prop dunia terkait (Auto-Serve = pelanggan dengan tanda petir emas; Slot Lapak ke-2 = tiket lapak kedua). Deskripsi satu baris, jujur, tanpa huruf kapital semua.

### 4.5 Quest harian

Panel kecil terbuka dari stiker kiri-atas: maksimal 3 quest sekaligus, tiap quest = tiket kecil dengan ikon target + progres titik (○○●). Timer reset di bawah ("Reset malam ini 00:00"). Quest selesai → stempel hijau + koin pop. Dilarang lebih dari 3 quest tampil bersamaan — keramaian bukan alasan menumpuk daftar.

### 4.6 Koleksi (album)

Album buku halaman: 3 tab (Resep, Dekorasi, Lampion). Tiap halaman = kertas krem dengan stiker-stiker koleksi; yang belum didapat tampil sebagai siluet arang dengan nama samar. Item koleksi baru menempel dengan animasi "tempel + goyang kecil" + suara lampion. Feel: album stiker masa kecil — hal yang dicintai pemain kembali untuk dilihat, bukan checklist steril.

### 4.7 Festival (prestige) — satu-satunya layar "serius"

Layar penuh: overlay malam pekat, ilustrasi gerbang + tumpukan lampion menyala di tengah, teks konfirmasi dua langkah (Festival = reset level lapak, Bagian 3.4 blueprint): (1) panel penjelasan apa yang hilang & apa yang didapat, (2) panel konfirmasi akhir dengan tombol merah besar + teks "Ketuk sekali lagi untuk konfirmasi". Bingkai tetap tiket, tapi tanpa stripe ceria — versi merah-gelap. Feel: upacara, bukan belanja.

### 4.8 Kunjungan (mengunjungi lapak pemain lain)

HUD menyusut: hanya banner tipis atas "Berkunjung ke lapak <nama>" + tombol tutup kiri. Membeli dagangan = chip "Tip <nama>" muncul di bawah banner. Semua tombol milik pemilik lapak disembunyikan — kunjungan harus terasa seperti berjalan di pasar, bukan menu milik orang.

### 4.9 Hasil Shift & Street Goal

- **Hasil shift**: struk tiket kecil pop dari bawah-tengah (3 detik, otomatis tutup): nama shift, penghasilan dengan angka counting-up Gotham, 1 tombol "Upgrade" langsung (mengarahkan ke 4.2).
- **Street Goal tercapai**: take-over setengah layar 2 detik: gong besar + confetti satu-shot + hadiah bersama semua pemain server. Ini satu-satunya momen confetti di seluruh game — jadi tetap spesial.

### 4.10 FTUE coach marks (mendukung Bagian 3.5 blueprint)

Tutorial 10 menit pertama memakai coach mark: lingkaran sorot lembut + panah tiket kecil menunjuk zona HUD yang bersangkutan, teks satu kalimat, tanpa modal yang menutupi dunia. Setiap langkah log funnel event (`tutorial_step_N`, Bagian 6.7 blueprint).

---

## 5. Animasi & SFX

### 5.1 Aturan durasi & easing

| Aksi | Durasi | Easing | Catatan |
|---|---|---|---|
| Tap tombol | 80–120 ms | Quad-out, skala 0,95 | Balik saat lepas |
| Panel pop-in | 200 ms | Back-out (overshoot ±5%) | Pop + squash-stretch kecil |
| Panel tutup | 150 ms | Quint-in | Shrink + fade, tidak ada slide panjang |
| Koin pop / counting | 150–250 ms | Linear untuk angka | Angka counting-up, ikon squash sekali |
| Bar Street Goal isi | 300 ms | Linear + glow emas di ujung | Glow hanya di segmen terakhir |
| Confetti (Street Goal/Festival) | ≤2 s, satu-shot | Partikel dunia, bukan UI | Satu-satunya momen confetti |
| Stamp "TERBELI" | 150 ms | Back-in lalu hold | + suara stempel |

Batas keras: tidak ada animasi loop permanen selain bohlam chip (1 Hz); tidak ada parallax/bergetar UI; tidak ada animasi yang menahan input pemain >300 ms.

### 5.2 Pairing SFX (dari daftar Bagian 8.3 blueprint)

| Peristiwa UI | SFX | Volume relatif |
|---|---|---|
| Tap tombol biasa | Klik UI | 60% |
| Pembelian berhasil | Koin + stempel | 80% |
| Upgrade terpasang | Lonceng | 80% |
| Koleksi menempel | Kilau lampion | 70% |
| Shift selesai | Lonceng + jingle pendek | 85% |
| Street Goal tercapai | Gong + keramaian | 100% |
| Error/belum cukup koin | Duk rendah lembut | 50% — dilarang buzz keras |

Prinsip: dunia punya ambience pasar (8.3), jadi UI tidak boleh ikut berisik — suara UI selalu lebih pelan dari dunia.

---

## 6. Copywriting (modul teks, basis EN sederhana + contoh ID)

### 6.1 Suara brand

Penjual pasar malam yang ramah dan tak terburu-buru: sapa, arahkan, puaskan. Kalimat pendek, tanpa istilah teknis, tanpa huruf kapital semua, tanpa seru berlebihan (maks. satu "!" per layar). Angka selalu tampil sebagai angka, bukan kata. Dilarang: FOMO ("hanya 5 menit!"), menyalahkan pemain, bahasa kasar, emoji.

### 6.2 Tombol (maksimal 2 kata)

`Cook` (Masak) · `Serve` (Sajikan) · `Upgrade` · `Menu` · `Visit` (Kunjungi) · `Collection` (Koleksi) · `Quests` (Tugas) · `Shop` (Toko) · `Buy — R$` (Beli — R$) · `Confirm` (Konfirmasi) · `Cancel` (Batal).

### 6.3 Label sistem

Judul panel memakai pola "Nama + jumlah bila relevan": `Nightly Quests` (Tugas Malam Ini) · `Shift Result` (Hasil Shift) · `Street Goal` · `Festival Night` (Malam Festival) · `Your Stall` (Lapakmu).

### 6.4 Toast, empty state, error

| Kunci EN | Contoh ID | Momen |
|---|---|---|
| `Tip sent to {name}!` | Tip terkirim ke {nama}! | Kunjungan |
| `Stall upgraded: +10% cook speed` | Lapak naik level: masak +10% | Upgrade |
| `Not enough Coins — serve more customers` | Koin kurang — layani lagi pelanggan | Beli gagal |
| `Your stall looks empty. Try an upgrade?` | Lapakmu masih sepi. Coba upgrade? | Empty state |
| `Night's done! You earned {n} Coins` | Malam selesai! Kamu dapat {n} koin | Hasil shift |
| `Connection hiccup — your data is safe` | Koneksi tersendat — datamu aman | Reconnect |
| `Festival resets your stall levels. Recipes and decorations stay.` | Festival me-reset level lapak. Resep & dekorasi tetap. | Prestige langkah 1 |
| `Tap once more to light the lanterns.` | Ketuk sekali lagi untuk menyalakan lampion. | Prestige langkah 2 |

Setiap string membawa kunci lokal dan placeholder `{...}` — tidak ada string rakitan dari potongan (anti broken localization).

---

## 7. Tabel ukuran aset (pelengkap tabel 8.2 blueprint)

| Aset | Jumlah | Ukuran | Cara buat |
|---|---|---|---|
| Ikon hidangan | 8 → 20 | 256×256 | Render mini-3D dari mesh hidangan (rig ikon) |
| Ikon Koin & Lampion + chip | 2 + 2 | 128×128 | Render prop ikon khusus ≤500 tri |
| Ikon upgrade | 12 | 128×128 | Render mini-3D dari prop terkait |
| Ikon buff/status | 8 | 128×128 | Prop mini rig ikon |
| Tombol, panel, bar (9-slice) | 1 set | sumber 512×512, inset 24 px | Digambar; struktur tiket (Bagian 2.1) |
| Ikon game | 1 | 512×512 (spesifikasi resmi masih ❓) | Gerbang + lampion, terbaca di 64 px |
| Thumbnail A/B | 3–5 | 1920×1080 (16:9) | Screenshot rig Studio (Bagian 8) |
| Ikon pass & produk | 8–12 | 512×512 | Render mini-3D + bingkai tiket emas |
| Badge/pencapaian | 8 | 256×256 | Render mini-3D + stempel bundar |
| Font | 2 keluarga | — | Fredoka One + Gotham SS Medium (bawaan Roblox, tanpa lisensi) |

Semua unggahan melewati moderasi Roblox ✅ (praktik umum); total unggahan awal ±60 file (dihitung dari tabel di atas: 8 hidangan + 4 mata uang/chip + 12 upgrade + 8 buff + set 9-slice + 1 ikon game + 3–5 thumbnail + 8–12 pass/produk + 8 badge) — batas & biaya unggah tetap dicek sendiri ❓ (Bagian 14 poin 5 blueprint).

---

## 8. Thumbnail & ikon game (strategi "ramai orang")

Arah utama (pilihan pemilik): **keramaian adalah produknya**. Komposisi dasar: lapak-lapak penuh pelanggan NPC (pakai aturan styling Bagian 7 panduan Model 3D), strip Street Goal menyala, tali bunting memenuhi atas frame, makanan steam di depan, cahaya bohlam hangat; judul kecil di bawah (≤15% tinggi frame). 5 variasi A/B awal 🎯: (1) keramaian lebar dari gerbang, (2) keramaian dekat wok dengan api besar, (3) Street Goal menyala + confetti, (4) malam penuh lampion (Festival), (5) angkat bukti co-op: dua avatar melayani satu lapak. Rotasi satu per minggu (Bagian 11.2 blueprint), ukur play-through per variasi, pertahankan pemenang. Ikon game = penyederhanaan gerbang + 3 lampion: harus terbaca 64×64 di daftar game.

**Yang sengaja dihindari di thumbnail:** teks besar menyala, panah merah, wajah YouTube-style, angka "$$$$" — semua itu adalah bahasa visual kategori slop (Bagian 1 & 9.6 blueprint), dan thumbnail adalah sinyal pertama bahwa game ini bukan slop.

---

## 9. Urutan produksi UI (disinkronkan roadmap)

| Tahap | Minggu | Pekerjaan UI | Definisi selesai |
|---|---|---|---|
| 1 | 3 | Set 9-slice (tombol/panel/bar), chip Koin & Lampion, HUD 4.1, ikon Koin/Lampion | HUD terbaca di ponsel menengah; semua state tombol lengkap |
| 2 | 4 | Upgrade 4.2 + 12 ikon upgrade; Kelola Menu 4.3 + 8 ikon hidangan | Beli upgrade & buka hidangan jalan ujung-ke-ujung |
| 3 | 5 | Quest 4.5, Street Goal strip + layar gong 4.9, Koleksi 4.6 | Satu "Malam" penuh dengan UI lengkap |
| 4 | 6 | Toko 4.4 + ikon pass/produk, struk pembelian, ikon game | Semua pembelian tampil & tercatat idempoten (6.4 blueprint) |
| 5 | 8 | FTUE coach marks 4.10, badge 8, modul teks lengkap + review copy | FTUE 10 menit lolos uji 5 orang baru (Bagian 13 blueprint) |
| 6 | 9 | Thumbnail 5 variasi + A/B | Variasi terunggah, rotasi mingguan aktif |
| 7 | 10+ | Skins musiman panel (recolor), string lokal tambahan | Recolor tanpa mesh/aset baru |

**Definisi selesai per komponen UI:** struktur tiket konsisten · warna dari kamus Bagian 3 · target sentuh ≥44 px · teks ≥14 pt dari modul string · animasi ≤300 ms · suara dari pairing 5.2 · tampil benar di ponsel menengah. Komponen yang gagal salah satu kriteria diulang, bukan ditambal.

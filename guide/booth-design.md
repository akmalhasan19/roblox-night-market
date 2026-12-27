## 1. Desain 6 Kandidat Booth Night Market Tycoon

Semua booth dirancang untuk beroperasi di atas dasar plot 24×16 stud dengan meja counter tinggi 3 stud agar proporsional terhadap avatar R15 (5,40 stud) dan lega untuk tap/ProximityPrompt di layar HP landscape. Warna visual seluruh booth dan makanannya dikunci pada kamus warna NMT (Krem `#F5E6C8`, Merah Lampion `#E23B3B`, Kayu Gelap `#5A4632`, Emas `#F2B33D`, serta turunannya) agar pasar malam tetap satu gaya dan tidak jatuh ke estetika neon slop generik.

---

### Booth 1: Sate & Bakaran Malam *(Evaluasi & Penyempurnaan Starter)*

**Keputusan Evaluasi:** Pertahankan sebagai starter, tetapi **perbaiki stasiun Racik dan perjelas loop Minuman**. Di versi awal, "Racik → Bakar → Minuman" sudah tepat untuk mengajari combo dalam 90 detik pertama FTUE, tetapi stasiun Racik tidak boleh jadi langkah pasif yang membosankan atau menumpuk banyak prompt; jadikan stasiun ini pemilih bahan cepat lewat **1 `ProximityPrompt` + panel pilihan tombol besar (`>=56 px`)**, sementara panggangan menjadi pusat tensi tunggal agar pemula tidak kewalahan di menit awal.

1. **Nama Booth & Daya Tarik Visual:** **Sate Malam (Night Skewer Grill)**. Siluet tusukan sate di atas bara arang gelap (`#2E2A26`) dengan pendar merah-emas (`#E23B3B` / `#F2B33D`), kepulan asap vertikal, dan kanopi stripe merah-krem (`#E23B3B`–`#F5E6C8`) langsung terbaca dalam 0,5 detik sebagai ikon pasar malam Asia sekaligus *BBQ Skewers* bagi pemain global.

2. **Peran Progresi & Estimasi Harga Buka:** **Starter — Gratis (0 Koin)**. Dirancang untuk mengantar pemain mencapai upgrade pertama dan menu ke-2 dalam 1:30–3:00 menit awal sesuai kurva FTUE.

3. **Jumlah Stasiun & Jenis Aktivitas (3 Stasiun Kerja + 1 Counter Serah):**
* **Meja Racik (1 Prompt + Picker Mobile-Safe):** Memilih bahan mentah (**Sate Ayam** / **Sate Kambing** / **Jagung Bakar**) lewat 1 `ProximityPrompt` ("Racik") yang membuka panel tombol besar `>=56 px` — durasi racik 1,0–1,5 detik agar langsung terasa tanggap.
* **Panggangan Arang (2 Slot, Masak Pasif + Kipas Opsional):** Taruh bahan, tunggu matang. Ada interaksi opsional **Kipas Bara** (tap saat indikator api muncul untuk mempercepat matang +25% dan memberi bonus tip kecil, selaras pilar aktif+pasif).
* **Meja Minuman / Dispenser Es Malam (1 Tap, Tanpa Risiko Gagal):** Menuang **Es Limun Malam** instan (2,2 detik) tanpa risiko gosong khusus untuk melatih pelanggan memesan combo 2 item sejak shift pertama.
* **Counter Serah:** Menyerahkan pesanan tunggal atau baki combo ke antrean.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** Jika makanan dibiarkan di panggangan melampaui jendela siap setelah matang (4,0–6,5 detik tergantung menu), makanan berubah **Gosong** (warna menggelap + asap hitam, tanpa potong saldo Koin). Slot panggangan tersumbat sampai makanan gosong dibuang (hold singkat 0,25 detik).
* **Co-op vs Solo:** Saat solo, 2 slot panggangan + meja minuman tanpa risiko sangat nyaman dikelola. Saat 1–2 Helper masuk, alurnya langsung terbelah natural: **Helper 1 menjaga panggangan & menyelamatkan bakaran sebelum gosong**, **Helper 2 mengurus minuman & membuang tusukan gagal**, sementara **Owner fokus ambil pesanan, plating combo, dan menekan upgrade** (Helper tetap tidak punya akses menu/upgrade).

5. **Daftar 4 Menu Final Starter (`sate_malam`):**
* **Sate Ayam** (`sate_ayam`) — Stasiun `grill`, harga **20 Koin**, racik **1,0 dtk**, bakar **4,5 dtk**, jendela gosong lega **6,5 dtk** (peringatan **2,5 dtk**). Menu pengenalan.
* **Es Limun Malam** (`es_limun`) — Stasiun `drink`, harga **12 Koin**, racik **0,0 dtk**, tuang **2,2 dtk**, risiko gosong **nol** (`nil`). Pemicu order combo (Sate/Jagung + Es Limun).
* **Sate Kambing** (`sate_kambing`, menggantikan `Sate Sapi Bara`) — Stasiun `grill`, harga **35 Koin**, racik **1,5 dtk**, bakar **6,5 dtk**, jendela gosong sedang **5,5 dtk** (peringatan **2,5 dtk**). Menu tulang punggung shift 2–3.
* **Jagung Bakar** (`jagung_bakar`) — Stasiun `grill`, harga **50 Koin**, racik **1,0 dtk**, bakar **8,0 dtk**, jendela gosong sempit **4,0 dtk** (peringatan **2,0 dtk**). Tinggi risiko gosong, tapi kontras warna emas `#F2B33D` membuatnya sangat mencolok di panggangan.

> **Catatan Total Menu MVP:** Karena Booth 1 (`Sate Malam`) dikunci pada **4 menu starter**, total menu MVP menjadi **10 menu (4 + 3 + 3)**: 4 menu `Sate Malam` + 3 menu `Wok Api Malam` + 3 menu `Kedai Boba & Es Malam`.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh (dari 8 modul dasar):** `NMT_Lapak_Dasar_A`, `NMT_Lapak_Counter_A`, `NMT_Lapak_AtapStripe_A`, `NMT_Lapak_PapanNama_A`, `NMT_Lapak_Lampion_A`, `NMT_Menu_Sate_A`, `NMT_Menu_Lemonade_A`.
* **Mesh Baru Wajib:** Hanya **Panggangan Arang memanjang** (`NMT_Lapak_GrillSate_A`, ~800 tri), **Dispenser Gelas kaca sederhana** (`NMT_Lapak_Dispenser_A`, ~600 tri), dan **Jagung Bakar** (`NMT_Menu_Jagung_A`, ~450 tri). **Sate Kambing** cukup recolor tekstur dari `NMT_Menu_Sate_A`.

---

### Booth 2: Wok Api Malam *(Night Wok Express)*

1. **Nama Booth & Daya Tarik Visual:** **Wok Api Malam (Flame Wok Stall)**. Ini mesin klik thumbnail dan klip 15–30 detik TikTok/Shorts: semburan partikel api emas-merah (`#F2B33D` + `#E23B3B`) yang melonjak dari wajan cekung hitam (`#2E2A26`) di bawah lampion gantung, disertai kepulan uap dan animasi wajan bergoyang. Sangat ikonik bagi pasar global (*Asian Street Stir-Fry*).

2. **Peran Progresi & Estimasi Harga Buka:** **Early Unlock** — kisaran **3×–4× pendapatan rata-rata 1 shift Sate Malam** (estimasi acuan `3,5×`, tercapai di akhir Malam ke-1 atau awal Malam ke-2, ~15–20 menit bermain).

3. **Jumlah Stasiun & Jenis Aktivitas (3 Stasiun Kerja + 1 Counter Serah):**
* **Rak Bahan & Mangkuk (Tap Pilih Basis):** Ambil porsi mentah (Mie / Nasi / Pangsit).
* **Stasiun Wok Api Besar (2 Slot — Masak Aktif/Ritme):** Berbeda total dari Sate yang pasif. Setelah bahan masuk wok, pemain wajib menekan **"Aduk / Api Wok!"** 1–2 kali ketika bar mencapai zona emas (`#F2B33D`, grace window minimal 1,0–1,5 dtk). Berhasil = api menyembur, waktu masak terpangkas, dan langsung memicu bonus tip (eksekusi langsung mini-skill *api wok* di Blueprint).
* **Meja Saus & Plating (Tap Cepat):** Tambahkan sentuhan akhir (saus/garnish hijau `#4E7A3A`) untuk menaikkan nilai jual sebelum diantar ke counter.
* **Counter Serah:** Area antrean & serah baki.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** Jika pemain **melewatkan jendela Aduk/Api Wok** atau membiarkan masakan terlalu lama, makanan **Hangus & Lengket di Wajan**. Wok mengeluarkan asap gelap dan tidak bisa dipakai lagi sampai pemain (atau Helper) melakukan aksi **Kerok/Bilas Wok (2,5 detik)** di ember air samping kompor.
* **Co-op vs Solo:** Solo masih sangat seru karena ritme 2 wok seperti mini-game aktif yang memacu adrenalin saat jam sibuk. Dalam co-op, booth ini jadi **arena estafet terbaik**: Helper 1 memegang 2 wok dan terus memicu api wok beruntun (tanpa pernah ninggalin kompor), Helper 2 mengambil bahan & melakukan plating/bilas wajan, Owner mengatur serah terima & upgrade kecepatan kompor.

5. **Daftar 3–4 Menu (3 Menu di MVP):**
* **Mie Goreng Wok** — 1× aduk, total 5 dtk, risiko sedang, harga 1,5× basis. Menu standar cepat.
* **Pangsit Goreng Krispi** — 1× aduk, total 4 dtk, cepat hangus jika telat diangkat, harga 1,3×. Sering dipesan sebagai combo bersama Mie/Nasi.
* **Nasi Goreng Lampion** — 2× aduk beruntun, total 7 dtk, risiko tinggi lengket, harga 2,6×. Menu favorit untuk mengejar bar Street Goal.
* **Kwetiau Api Pedas** *(Pasca-MVP / live-ops)* — 2× aduk dengan jendela waktu lebih ketat, total 8 dtk, harga 3,2×. Menu *high-risk high-reward* khusus pemain agresif atau tim co-op.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh:** 5 modul lapak dasar + `NMT_Lapak_Kompor_A`, `NMT_Lapak_Wok_A`, dan `NMT_Menu_MieWok_A` yang sudah masuk daftar wajib MVP.
* **Mesh Baru Wajib:** Hanya **Ember Bilas/Meja Saus** (`NMT_Lapak_RakSaus_A`, ~700 tri) dan **1–2 mesh hidangan** (`NMT_Menu_Pangsit_A` ~450 tri; Nasi Goreng & Kwetiau cukup memakai siluet gundukan piring `NMT_Menu_MieWok_A` dengan swap tekstur warna dan hiasan telur/cabai merah `#E23B3B`). Sangat hemat!

---

### Booth 3: Kedai Boba & Es Malam *(Lantern Boba Bar)*

1. **Nama Booth & Daya Tarik Visual:** **Kedai Boba & Es Malam (Lantern Boba Bar)**. Kontras visual total dari booth berapi: tanpa asap, digantikan jajaran **tabung dispenser kaca bercahaya bohlam hangat (`#FFD98A`)** berisi teh krem (`#F5E6C8`), karamel kayu (`#8A6F4D`), teh merah lampion (`#E23B3B`), dan matcha hijau tanaman (`#4E7A3A`). Secara global, estetika *boba/tea bar* adalah magnet besar bagi pemain Roblox kasual dan sosial.

2. **Peran Progresi & Estimasi Harga Buka:** **Early–Mid Unlock** — kisaran **6×–8× pendapatan 1 shift** (estimasi acuan `7×`, tercapai setelah 1–2 sesi bermain penuh, menjadi tujuan belanja pertama yang mengubah total gaya bermain).

3. **Jumlah Stasiun & Jenis Aktivitas (3 Stasiun Kerja + 1 Counter Serah):**
* **Panci Rebus Boba (Batch Resupply):** Mekanik baru! Alih-alih memasak per pelanggan, pemain merebus 1 panci boba/sirup (6 detik) untuk mengisi stok **5 porsi sekaligus**. Saat stok habis di tengah jam sibuk, booth melambat drastis.
* **Dispenser Tuang Presisi (Tap-Start & Tap-Stop):** Berbeda dari masak tunggu, pemain mengisi gelas dengan menekan tombol untuk mulai menuang lalu menekan lagi di **zona target penuh** (grace window aman 1,2 detik agar ramah latensi ponsel).
* **Meja Topping & Sealer (Tap Cepat):** Memilih topping cepat (Boba / Krim / Irisan Lemon) via 1 prompt + panel pilihan besar (`>=56 px`) lalu menyegel tutup gelas (1 detik).
* **Counter Serah:** Menyerahkan gelas tunggal atau nampan 2–3 minuman combo.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** Ada 2 risiko non-api: (1) **Tumpah (Overfill)** jika dispenser tidak dihentikan setelah penuh — genangan cair muncul di meja dan memblokir dispenser sampai dilap (2 detik); (2) **Salah Topping / Panci Boba Gosong** jika panci batch dibiarkan mendidih kering terlalu lama setelah selesai.
* **Co-op vs Solo:** Saat solo, tantangannya adalah manajemen tempo: rebus batch boba sebelum antrean ramai, lalu tuang cepat. Saat co-op, rasanya seperti barista kedai sibuk sungguhan: **1 Helper jadi "Back-of-House"** (jaga stok panci boba tidak pernah kosong & lap tumpahan), **1 Helper menuang dispenser**, **Owner memasang topping & serah terima**.

5. **Daftar 3–4 Menu (3 Menu di MVP):**
* **Es Limun Segar** — Tanpa butuh stok panci boba, tuang cepat 2,5 dtk, harga 1,2×. Penyelamat saat stok boba kosong & item combo.
* **Teh Susu Boba Klasik** — Butuh 1 stok boba + tuang + seal, 4 dtk, harga 2,2×. Menu utama paling sering dipesan.
* **Teh Lampion Berry** — Butuh tuang presisi lebih cepat + garnish merah, 4,5 dtk, harga 2,5×. Magnet pesanan combo (2 gelas berbeda).
* **Matcha Krim Emas** *(Pasca-MVP / live-ops)* — Butuh stok boba + tuang lambat + 2 lapis topping (boba & krim), 6 dtk, risiko salah topping/tumpah tertinggi, harga 3,6×.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh:** 5 modul lapak dasar + `NMT_Lapak_Panci_A` (dipakai ulang sebagai panci rebus boba!) + dasar mesh `NMT_Menu_Lemonade_A`.
* **Mesh Baru Wajib:** Hanya **Bar Dispenser 3-Keran** (`NMT_Lapak_BobaDispenser_A`, ~1.200 tri) dan **Mesin Cup Sealer kecil** (`NMT_Lapak_CupSealer_A`, ~600 tri). **Keempat menu memakai 1 mesh gelas dasar yang sama** (`NMT_Menu_Cup_A`, ~400 tri) dengan variasi warna isi, bola boba di dasar, dan topping di atas!

---

### Booth 4: Lapak Manis Karnaval *(Sweet Carnival Stand)*

1. **Nama Booth & Daya Tarik Visual:** **Lapak Manis Karnaval (Sweet Carnival)**. Inilah booth yang paling mengangkat identitas **"karnaval malam"** di Model 3D Guide: gerobak mesin popcorn kaca menyala emas (`#FFD98A`), corong pemutar gulali kapas (warna krem-blush turunan `#F5E6C8` + `#E23B3B`), dan tumpukan kantong stripe merah-krem yang sangat fotogenik.

2. **Peran Progresi & Estimasi Harga Buka:** **Mid Unlock** — kisaran **10×–14× pendapatan 1 shift sebelumnya** (target retensi Hari ke-2 / Hari ke-3).

3. **Jumlah Stasiun & Jenis Aktivitas (3 Stasiun Kerja + 1 Counter Serah):**
* **Mesin Popcorn Otomatis (Auto-Producer + Kuras):** Mesin terus memproduksi popcorn otomatis selama dinyalakan (maks 3 porsi di dalam tabung). Pemain tinggal ambil kantong tanpa menunggu—*asal* tidak dibiarkan meluap!
* **Pemutar Gulali Kapas (Hold/Spin Pendek):** Tahan 3 detik untuk menggulung awan kapas di stik kayu.
* **Wajan Datar Crepe (Masak Cepat + Lipat):** Panggang adonan tipis 4 detik lalu beri isian buah merah/krim.
* **Counter Serah (Dengan Timer Kesegaran):** Tempat wajib serah cepat.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** Memperkenalkan mekanik risiko yang belum ada di 3 booth pertama: **Meleleh / Kempis (Decay Timer)** dan **Mesin Meluap (Overflow)**. Gulali kapas yang sudah diputar dan Crepe hangat dengan krim punya batas waktu **25 detik** di tangan/counter sebelum kempis/meleleh dan rusak. Sementara Mesin Popcorn yang lupa dimatikan/dikuras saat penuh akan **meletup meluap** dan butuh dibersihkan 3 detik.
* **Co-op vs Solo:** Solo terasa seperti permainan tempo cepat (panen popcorn dulu, baru buat gulali/crepe tepat saat pelanggan datang agar tidak kempis). Di co-op, pembagiannya seru: **Helper 1 menjadi "Runner & Penjaga Mesin Popcorn"** (pastikan mesin tidak meluap dan antar makanan cepat sebelum meleleh), **Helper 2 memutar gulali**, **Owner fokus di wajan Crepe yang bernilai tinggi**.

5. **Daftar 3–4 Menu:**
* **Popcorn Kantong Stripe** — Instan jika mesin sudah penuh (0,5 dtk ambil), harga 1,4×. Menu combo wajib hampir semua pelanggan karnaval.
* **Gulali Kapas Lampion** — 3 dtk putar, risiko **kempis** dalam 25 dtk, harga 2,2×.
* **Crepe Gulung Krim** — 5 dtk panggang + lipat, risiko **gosong di wajan + meleleh di tangan**, harga 3,5×.
* **Paket Karnaval (Combo Khusus / Jumbo Popcorn Caramel)** — Butuh karamelisasi tambahan di wajan crepe + popcorn, 6 dtk, harga 4,5×.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh:** 5 modul lapak dasar + **3 mesh hidangan yang sudah tercantum di panduan 3D**: `NMT_Menu_Popcorn_A` (600 tri), `NMT_Menu_GobetKapas_A` (450 tri), dan `NMT_Menu_Crepe_A` (450 tri).
* **Mesh Baru Wajib:** **Mesin Popcorn kaca** (`NMT_Lapak_MesinPopcorn_A`, ~1.400 tri), **Mesin Gulali** (`NMT_Lapak_MesinKapas_A`, ~900 tri), dan **Wajan Crepe Datar** (`NMT_Lapak_CrepePan_A`, ~700 tri). Beban aset stasiun tergolong sedang-tinggi (3 mesin unik).

---

### Booth 5: Kedai Ramen & Bakso Malam *(Night Broth & Noodle Bar)*

1. **Nama Booth & Daya Tarik Visual:** **Kedai Ramen & Bakso Malam (Night Broth Bar)**. Menghadirkan atmosfer *yatai* / gerobak bakso malam yang hangat dan intim: dandang kaldu raksasa mengepul terus-menerus, tirai kain pendek (*noren*) merah-krem di bawah kanopi, dan mangkuk kaldu emas (`#F2B33D`) dengan garnish hijau (`#4E7A3A`) yang kontras kuat di pencahayaan malam.

2. **Peran Progresi & Estimasi Harga Buka:** **Mid–Late Unlock** — kisaran **18×–24× pendapatan 1 shift** (atau terbuka di Wilayah 2 / pasca-Festival pertama untuk mendorong retensi 7–28 hari).

3. **Jumlah Stasiun & Jenis Aktivitas (4 Stasiun Kerja + 1 Counter Serah — Booth Pertama 4 Stasiun):**
* **Dandang Kaldu Besar (Perpetual Simmer):** Harus dijaga agar tetap panas dan tidak meluap (isi ulang air kaldu berkala).
* **Panci Rebus Mie (2 Slot Saringan, Cepat):** Rebus mie/bakso dalam saringan (3,5 detik).
* **Stasiun Rakit Mangkuk (Assembly):** Gabungkan mie rebus + ciduk kuah dari dandang + pilih 1 paket topping (Bakso / Telur Emas / Daging Pedas).
* **Kukusan Bambu Samping (Batch Pasif):** Mengukus dimsum/pangsit kuah sebagai item pendamping cepat.
* **Counter Serah:** Meja makan dengan mangkuk mengepul.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** (1) **Mie Lembek (Overboiled)** jika saringan mie telat diangkat (>4 dtk), harus dibuang; (2) **Kaldu Meluap (Boil-Over)** saat dandang terlalu panas di jam sibuk — busa meluap memadamkan kompor sementara sehingga perlu dikecilkan/dilap (3 dtk) sebelum bisa menyiduk kuah lagi.
* **Co-op vs Solo:** Karena memiliki 4 stasiun, booth ini menantang saat solo (memaksa pemain membeli upgrade kecepatan/kapasitas), tetapi **bersinar luar biasa saat 3 pemain (1 Owner + 2 Helper)**: Helper 1 menjaga saringan mie & kukusan, Helper 2 menjaga dandang kaldu & menyiduk kuah, Owner merakit topping & menyerahkan mangkuk.

5. **Daftar 3–4 Menu:**
* **Dimsum Kukus Malam** — Ambil dari kukusan batch (1 dtk), risiko rendah, harga 1,5×. Item combo utama.
* **Bakso Kuah Hangat** — Rebus 3 dtk + kuah + bakso, risiko sedang, harga 2,8×.
* **Ramen Kaldu Emas** — Rebus mie ketat (3,5 dtk, cepat lembek) + kuah + telur, harga 4,0×.
* **Ramen Pedas Spesial** — Rebus + kuah + 2 topping (daging + minyak merah `#E23B3B`), harga 5,2×.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh:** 5 modul lapak dasar + `NMT_Lapak_Kompor_A` + `NMT_Lapak_Panci_A` (di-scale/varian jadi dandang & panci mie) + dasar mangkuk dari seri Wok.
* **Mesh Baru Wajib:** **Saringan Mie & Dandang Ganda** (`NMT_Lapak_RebusanMie_A`, ~1.100 tri), **Kukusan Bambu Bertingkat** (`NMT_Lapak_Kukusan_A`, ~800 tri), **Meja Topping Mangkuk** (`NMT_Lapak_RakTopping_A`, ~700 tri), plus 2–3 mesh mangkuk/dimsum (`≤600 tri` tiap mesh).

---

### Booth 6: Kebab & Rotisserie Sultan *(Night Rotisserie Grill)*

1. **Nama Booth & Daya Tarik Visual:** **Kebab & Rotisserie Sultan (Night Rotisserie)**. Punya siluet paling gagah dan berbeda untuk *endgame*: **tiang panggang daging vertikal berputar (Rotisserie)** yang menyala hangat oleh elemen pemanas merah-emas (`#E23B3B` + `#FFD98A`), membedakannya seketika dari kompor datar mana pun di sepanjang jalan pasar malam. Sangat populer secara global (*Street Doner / Shawarma / Kebab*).

2. **Peran Progresi & Estimasi Harga Buka:** **Late / Prestige Unlock** — kisaran **30×–40× pendapatan 1 shift** (atau terbuka sebagai hadiah pencapaian **Festival Prestige #1** agar ada insentif kuat untuk mereset level lapak).

3. **Jumlah Stasiun & Jenis Aktivitas (4 Stasiun Kerja + 1 Counter Serah):**
* **Tiang Rotisserie Vertikal (Hold-to-Carve):** Pemain menahan tombol 2,5 detik untuk mengiris tumpukan daging matang dari tiang berputar (berhenti otomatis saat penuh 1 baki daging).
* **Meja Gulung & Saus (Assembly):** Ambil roti pipih/nasi, masukkan irisan daging + pilih saus (Bawang Krem `#F5E6C8` / Pedas Merah `#E23B3B`).
* **Pemanggang Press (Panini/Flat Grill, 2 Slot):** Memanggang gulungan kebab agar renyah (4 detik — berisiko gosong!).
* **Penggorengan Kentang/Side (Batch Timer):** Menggoreng kentang krispi dalam keranjang untuk pesanan *Platter Combo*.
* **Counter Serah:** Menyerahkan kebab bungkus atau baki platter besar.

4. **Mekanik Risiko Gagal / Gosong & Momen Co-op:**
* **Risiko:** Kombinasi tekanan endgame: (1) **Lapisan Luar Rotisserie Gosong** jika terlalu lama dibiarkan berputar tanpa diiris/dioles saat jam sibuk — harus dikikis 2 detik sebelum daging baru bisa diiris; (2) **Kebab Gosong di Mesin Press** jika telat diangkat (>3,5 dtk); (3) **Kentang Gosong** jika keranjang goreng lupa diangkat.
* **Co-op vs Solo:** Di solo, pemain harus memprioritaskan order besar dan sangat terbantu oleh upgrade/Auto-Serve. Di co-op 3 orang, inilah **puncak kekacauan seru (chaotic fun)** ala *Overcooked* versi ramah mobile: Helper 1 mengiris rotisserie & menjaga penggorengan kentang, Helper 2 memegang mesin press & menyelamatkan kebab sebelum gosong, Owner merakit saus & menyerahkan platter ke pelanggan VIP.

5. **Daftar 3–4 Menu:**
* **Kentang Goreng Rempah** — Batch 3 porsi dari keranjang goreng, risiko gosong sedang, harga 1,8×. Pemicu combo platter.
* **Kebab Gulung Klasik** — Iris daging + gulung + press 4 dtk, harga 3,5×.
* **Kebab Pedas Bara** — Iris daging + saus merah + press cepat (jendela gosong sempit 3 dtk), harga 4,8×.
* **Platter Sultan (Combo Besar)** — Daging iris ganda + roti panggang + kentang goreng, harga 6,5×. Pendorong utama bar Street Goal server.

6. **Efisiensi Produksi 3D (Solo Dev):**
* **Reuse Penuh:** 5 modul lapak dasar + `NMT_Menu_Kebab_A` (480 tri, sudah direncanakan di panduan 3D) + `NMT_Lapak_RakSaus_A` (dari Booth Wok).
* **Mesh Baru Wajib:** **Mesin Rotisserie Vertikal** (`NMT_Lapak_Rotisserie_A`, ~1.500 tri + animasi putar sederhana), **Mesin Press Kebab** (`NMT_Lapak_PressGrill_A`, ~900 tri), **Keranjang Penggorengan** (`NMT_Lapak_Fryer_A`, ~1.000 tri), dan **Kentang + Platter** (`NMT_Menu_Kentang_A` ~450 tri, `NMT_Menu_Platter_A` ~700 tri).

---

## 2. Tabel Perbandingan Ringkas

| Nama Booth | Tier Unlock | Jumlah Stasiun | Mekanik Risiko | Serunya Solo (1–5) | Serunya Co-op (1–5) | Beban Aset 3D | Rekomendasi: MVP / Pasca-MVP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Sate Malam** | Starter (Gratis) | 3 kerja + 1 counter | Gosong di panggangan (1 sumber risiko) | 5/5 | 4/5 | **Sangat Rendah** (mayoritas modul dasar) | **MVP (Starter, 4 menu)** |
| **Wok Api Malam** | Early (3–4× shift) | 3 kerja + 1 counter | Telat aduk → wajan hangus/lengket (butuh bilas) | 4/5 | 5/5 | **Rendah** (reuse Kompor, Wok, Mie) | **MVP (Unlock #1, 3 menu)** |
| **Kedai Boba & Es Malam** | Early–Mid (6–8× shift) | 3 kerja + 1 counter | Tumpah (overfill) + stok batch boba habis/gosong | 4/5 | 5/5 | **Rendah** (reuse Panci & 1 mesh gelas) | **MVP (Unlock #2, 3 menu)** |
| **Lapak Manis Karnaval** | Mid (10–14× shift) | 3 kerja + 1 counter | Decay timer (meleleh/kempis) + mesin popcorn meluap | 4/5 | 4/5 | **Sedang–Tinggi** (3 mesin unik baru) | **Pasca-MVP (Update Pekan 10–11)** |
| **Kedai Ramen & Bakso Malam** | Mid–Late (18–24× shift) | 4 kerja + 1 counter | Mie lembek + dandang kaldu meluap padamkan api | 3/5 | 5/5 | **Sedang** (dandang, kukusan, mangkuk) | **Pasca-MVP (Wilayah 2)** |
| **Kebab & Rotisserie Sultan** | Late / Prestige (30–40× shift) | 4 kerja + 1 counter | Lapisan spit gosong + press gosong + fryer gosong | 3/5 | 5/5 | **Tinggi** (rotisserie animasi, press, fryer) | **Pasca-MVP (Update Festival Prestige)** |

---

## 3. Rekomendasi Roadmap MVP vs Pasca-MVP

### Pilihan 3 Booth Terbaik untuk MVP (Minggu 1–9, Budget ~336 Jam)

1. **Starter: Sate Malam** *(Masak Pasif + Gosong + Combo Dasar — 4 menu: Sate Ayam, Es Limun Malam, Sate Kambing, Jagung Bakar)*
2. **Unlock #1: Wok Api Malam** *(Masak Aktif/Ritme Api Wok + Wajan Lengket — 3 menu)*
3. **Unlock #2: Kedai Boba & Es Malam** *(Manajemen Stok Batch + Tuang Presisi + Tumpah, Tanpa Api — 3 menu)*

**Kenapa kombinasi 3 booth ini paling optimal secara desain & produksi:**

* **Kontras Gameplay Maksimal:** Dalam 3 booth saja, pemain merasakan tiga spektrum memasak yang benar-benar beda: *Wait & Pull* (Sate), *Active Rhythm Timing* (Wok), dan *Batch Supply & Precision Pour* (Boba). Tidak ada satu pun yang terasa seperti *reskin*.
* **Kontras Visual di Jalan Bersama:** Di server berisi 12–16 plot, jalan pasar malam langsung terlihat hidup dan beragam—ada lapak berasap arang, lapak berapi wok menyembur, dan bar minuman kaca bercahaya emas.
* **Paling Hemat Aset 3D & Selaras Blueprint:** Ketiga booth ini memanfaatkan hampir seluruh 8 modul lapak dasar yang sudah terencana (`Dasar`, `Counter`, `Kanopi`, `Papan Nama`, `Lampion`, `Kompor`, `Wok`, `Panci`) dan hanya membutuhkan **~5 prop stasiun baru** serta **10 menu total MVP (4 starter + 3 Wok + 3 Boba)**. Semua ikon UI 2D tinggal dirender otomatis lewat satu rig mini-3D dari mesh tersebut.

### Booth yang Ditunda ke Pasca-MVP & Alasannya

* **Lapak Manis Karnaval → Tunda ke Update Mingguan Pekan 10–11:** Butuh 3 mesin ber-mesh unik (popcorn, gulali, crepe) dan sistem *item decay timer* di tangan/counter yang perlu balancing ekstra agar tidak menyebalkan di HP. Sangat cocok dijadikan konten *Live-Ops* besar pertama pasca soft launch untuk mengerek retensi D7/D28.
* **Kedai Ramen & Bakso Malam → Tunda ke Update Wilayah 2 (Pekan 12+):** Punya 4 stasiun kerja di plot 24×16 stud yang butuh *playtest* jarak ProximityPrompt ekstra ketat di ponsel, plus sistem rakit mangkuk bertahap. Jadikan daya tarik utama saat membuka jalan/wilayah ke-2.
* **Kebab & Rotisserie Sultan → Tunda ke Update Ekspansi Festival Prestige:** Beban aset 3D tertinggi (termasuk rotisserie berputar) dan intensitas co-op paling berat. Lebih efektif dirilis setelah KPI soft launch lolos gate (D1 ≥10%, sesi ≥12 menit) sebagai pendorong utama pemain menekan tombol Prestige Festival.

---

## 4. Kritik Jujur & Potensi Scope Creep

1. **Ledakan Jumlah Menu (24 Menu vs Target 10 Menu MVP):** Jika kamu memaksakan 4 menu di 6 booth sekaligus, itu berarti 24 mesh 3D, 24 render ikon mini-3D, 24 entri data balancing, dan puluhan uji combo—langsung menghancurkan jadwal 336 jam dan kuota prosedural 50/24 jam. **Aturan keras MVP:** kunci di **10 menu total (4 starter `Sate Malam` + 3 `Wok Api Malam` + 3 `Kedai Boba & Es Malam`)**; menu tambahan di booth lanjutan baru ditambahkan saat *live-ops* mingguan.

2. **Jebakan "Salah Topping" & ProximityPrompt Berdempetan di HP:** Di plot 24×16 stud dengan avatar R15 tinggi 5,40 stud, menaruh 4–5 mangkuk topping terpisah dengan ProximityPrompt masing-masing akan memicu *mis-tap* parah di layar ponsel landscape (target sentuh wajib ≥44 px dengan jarak ≥12 px). **Solusi:** Jangan buat prompt per bahan. Gunakan **1 ProximityPrompt per stasiun**; saat ditekan pada stasiun racik/topping, munculkan panel tombol pilihan besar (`>=56 px`) di HUD atau langsung rakit otomatis sesuai pesanan pelanggan terdepan.

3. **Mekanik Presisi (Hold-to-Fill / Timing Wok) Bentrok dengan Latensi Server:** Karena `CookingService` wajib *server-authoritative*, mekanik timing sempit (<0,5 detik) akan terasa "curang" bagi pemain ponsel dengan ping 150–250 ms (di layar klien pas hijau, sampai server sudah lewat dan tumpah/gosong). **Solusi:** Beri *grace window* minimal **1,0–1,5 detik** pada zona aman dispenser dan jendela aduk wok, atau gunakan pola *tap untuk mulai → tap lagi dalam zona lebar*, bukan *frame-perfect hold*.

4. **Scope Creep Arsitektur di `PlotService` (Multi-Booth vs 1 Lapak):** Blueprint awal merancang 1 lapak yang meng-upgrade menu secara linear. Beralih ke sistem ganti-ganti booth di plot yang sama menambah kompleksitas persistensi `PlayerData` (data upgrade per booth, perpindahan model stasiun di server, migrasi skema `Version`). **Solusi:** Di MVP, **larang fitur bebas geser posisi stasiun**; setiap booth memakai **tata letak stasiun preset yang terkunci** (yang bisa dikustomisasi pemain hanyalah dekorasi kosmetik di slot tetap). Itu memangkas risiko bug replikasi dan *pathfinding* NPC secara drastis.

5. **Risiko Griefing Halus pada Mekanik "Meleleh" & "Tumpah":** Meski saldo Owner aman dari potongan, seorang Helper yang iseng bisa sengaja menumpahkan dispenser berkali-kali atau membiarkan panggangan gosong untuk menyumbat seluruh slot. **Solusi:** Pastikan Owner punya tombol instan **"Keluarkan Helper"** (1–2 tap) di panel lapak, dan beri *cooldown* / *rate-limit* server di `CookingService` agar aksi gagal beruntun tidak bisa di-spam dalam hitungan detik.

6. **Disiplin Palet NMT pada Makanan Manis & Minuman:** Di panduan 3D sempat muncul warna "pink lembut" untuk gulali kapas, padahal aturan warna proyek melarang penambahan hue baru di luar 4 warna inti dan turunannya. Pastikan semua warna minuman Boba dan camilan manis diturunkan dari Krem `#F5E6C8`, Merah Lampion `#E23B3B` (bisa diturunkan jadi merah muda hangat/coral tipis), Kayu `#8A6F4D`/`#5A4632`, Emas `#F2B33D`, dan Hijau Tanaman `#4E7A3A`—hindari biru elektrik, ungu neon, atau magenta.

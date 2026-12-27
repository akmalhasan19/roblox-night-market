# Blueprint Game Roblox: "Night Market Tycoon" (nama kerja)

> Dibuat: 9 Desember 2026 · Status: DRAFT untuk disetujui · Pemilik: kamu
> Basis: riset pasar & dokumentasi resmi Roblox per Desember 2026.
> Profil pembuat: pemula Roblox Studio, tanpa budget tunai, kuota AI cukup, ±28 jam/minggu, MCP sudah tersambung ke Google Antigravity, target global, rating 13+ (semua umur).

## 0. Cara memakai dokumen ini

Setiap fakta ditandai tingkat kepercayaannya:

| Tanda | Arti |
|---|---|
| ✅ | Dari dokumentasi/pengumuman resmi Roblox (dibaca Des 2026) |
| ⚠️ | Dari blog analitik / pihak ketiga. Anggap indikasi, bukan fakta |
| ❓ | Belum terverifikasi. Kamu perlu cek sendiri (daftar di Bagian 14) |
| 🎯 | Target / asumsi desain buatanku, bukan data platform |

Urutan baca: Bagian 1–2 (keputusan), 5 (uang), 9 (aturan/kepatuhan), 10 (jadwal). Sisanya referensi saat membangun.

---

## 1. Ringkasan eksekutif

**Konsep:** Tycoon/idle bertema **pasar malam kaki lima internasional**. Tiap pemain punya satu lapak di jalan bersama. Pemain melayani pelanggan, meng-upgrade lapak, mengundang teman berkunjung, dan bersama-sama mengejar target "Festival" server tiap ±15 menit.

**Kenapa ini (ringkas):**
- Loop tycoon/idle paling mudah dibangun dan di-debug dengan AI (logika sebagian besar angka + UI).
- Slop paling tebal ada di template viral (collect/steal/hatch). Dari 105 klon "Steal a ___", satu game memegang ±92% pemain ⚠️. Tema pasar malam + dunia bersama + co-op menjauhkan kita dari kerumunan itu.
- Roblox kini menilai retensi 28 hari, bukan 7 hari ✅. Dunia persisten, event rutin, dan kunjungan sosial adalah alat retensi.
- Tanpa gacha berbayar → risiko kebijakan lebih kecil (Bagian 9.5).

**Hasil yang realistis:** target pertama bukan "kaya", tapi **payout DevEx pertama (30.000 Robux ≈ $114)** lalu menjaga **≥500–1.000 DAU**. Median creator DevEx hanya sekitar $1.500/tahun ⚠️, jadi disiplin KPI dan kill-criteria (Bagian 5.5) wajib.

**Total waktu:** 12 minggu × 28 jam ≈ 336 jam. Tiket masuk: 8–9 minggu sampai soft launch.

---

## 2. Dasar keputusan

### 2.1 Kriteria dari kamu

| Kriteria | Dampak pada pilihan |
|---|---|
| Break-even cepat | Loop sederhana, konten bisa ditambah modular → pilih tycoon/idle |
| Potensi ROI tinggi | Tema & mekanik yang mendukung cosmetics + sosial + event (pemain mau belanja) |
| Tekanan slop rendah | Hindari template viral; bangun identitas visual & sosial yang khas |
| Pemula + AI | Hindari netcode kompetitif (olahraga/shooter) dan atmosfer horor (butuh skill audio/level) |
| Tanpa budget | Tidak ada iklan berbayar di awal; aset gratis/AI; jalur publikasi 16+ dulu |

### 2.2 Ide yang dibandingkan (ringkasan)

| Ide | Verdict |
|---|---|
| **A. Idle-tycoon vertikal niche + sosial (dipilih)** | Paling cepat break-even, cocok pemula + AI |
| B. Co-op survival 3–5 pemain | Skala besar tapi butuh atmosfer/audio/level; ditunda |
| C. Collect/hatch/trade bertema | Paling padat slop & winner-take-all; hindari |
| D. Olahraga kompetitif | Saingan sedikit tapi build sulit & break-even lambat; proyek kedua |

### 2.3 GATE VALIDASI NICHE (wajib, ±30–60 menit, sebelum menulis kode)

Aku **tidak bisa menelusuri katalog Roblox** dari sini, jadi kejenuhan di level tema belum terbukti. Lakukan:

1. Cari di Roblox dan situs pelacak (mis. Rotrends, RoWatcher, Statroblox) dengan kata kunci: `night market`, `street food`, `food stall tycoon`, `yatai`, `pasar malam`, `food street`.
2. Catat game dengan inti serupa: CCU, tanggal rilis, tanggal update terakhir, rating.
3. **Heuristik 🎯:** jika ada game dengan inti serupa **>3.000 CCU** yang masih aktif diperbarui, pivot ke tema cadangan di 2.4. Jika hanya ada game kecil/mati, lanjut.
4. Simpan hasilnya di tabel kecil (nama, CCU, update terakhir, kelemahan yang bisa kamu manfaatkan).

Catatan: tycoon bertema makanan/ritel sudah ada (mis. Restaurant Tycoon 2, Retail Tycoon 2 ⚠️). Pembeda kita harus nyata: dunia bersama + shift + Festival co-op + identitas visual lampion malam.

#### Hasil Gate (9 Desember 2026, pencarian manual oleh pemilik proyek + pengecekan tracker + konfirmasi lanjutan CCU & fitur sosial oleh pemilik proyek)

Tidak ditemukan tycoon bertema **pasar malam / food stall / carnaval**. Pesaing terdekat:

| Game | Inti permainan | CCU | Sosial |
|---|---|---|---|
| Restaurant Tycoon 3 | Tycoon restoran | >1 ribu dan <6 ribu (konfirmasi pemilik proyek, 9 Des 2026); pelacak: rata-rata 7 hari 5.630, turun ±14% (7 hari) dan ±31% (30 hari), update terakhir 13 Sep 2026 ⚠️ (Rotrends, RoWatcher). Puncak tercatat 42–67 ribu, dua pelacak tidak sepakat | Solo — tanpa fitur sosial sama sekali (dikonfirmasi pemilik proyek, 9 Des 2026) |
| Warung Madura Tycoon (Confy Studio) | Mengelola warung di lingkungan Indonesia: masak sate/gorengan, rekrut pekerja, "Rush Hour" dan cuaca ✅ (deskripsi halaman) | >1 ribu dan <6 ribu (konfirmasi pemilik proyek, 9 Des 2026) | Solo, tanpa co-op (laporan pemilik proyek) |
| Form A Func Tycoon (@w01ffdev) | Pesta ruang tamu → festival: pesan DJ, jual tiket dan camilan, tempatkan peralatan ✅ (deskripsi halaman) | >1 ribu dan <6 ribu (konfirmasi pemilik proyek, 9 Des 2026) | Solo (laporan pemilik proyek) |

**Keputusan: LULUS BERSYARAT, tema tetap pasar malam global.**

- Celah yang terkonfirmasi: **ketiga pesaing sama-sama solo** — Restaurant Tycoon 3 kini dikonfirmasi tanpa fitur sosial sama sekali (9 Des 2026) — jadi **dunia bersama + co-op masih kosong**. Pemimpin kategori (Restaurant Tycoon 3) sedang menurun dan jarang diperbarui.
- Syarat tinjau ulang: jika CCU salah satu pesaing ternyata **>3.000 dan naik**, atau muncul tycoon makanan dengan dunia bersama, ulangi gate ini. (Restaurant Tycoon 3 saat ini >3.000 tetapi sedang turun dan jarang diperbarui, jadi syarat ini belum terpicu.)
- Hindari tumpang tindih nama/fitur: Form A Func memakai konsep "festival" dan camilan, jadi **Festival kita dipertahankan sebagai prestige/event**, bukan inti penjualan. Warung Madura memakai "Rush Hour"; beri nama berbeda untuk jam sibuk kita.
- CCU tidak ditampilkan di halaman publik Roblox, jadi angka tetap berasal dari observasi pemilik proyek: **ketiga game >1 ribu dan <6 ribu** active users (9 Des 2026). Rentang ini cukup untuk keputusan gate; angka persis per game bersifat opsional — jika kamu mendapatkannya, tambahkan langsung ke tabel di atas.

### 2.4 Tema cadangan (sistem sama, ganti skin)

1. **Boba & Tea House**: kedai teh bergaya kota, "pesanan custom" sebagai mekanik.
2. **Harbor Lighthouse Village**: desa nelayan, tangkap + olah + jual, kapal pengunjung.
3. **Mushroom Cavern Café**: kafe bawah tanah bioluminesen, bahan dipanen dari gua.

Semua sistem (ekonomi, data, event, toko) dirancang **tidak bergantung tema**, jadi pivot hanya mengganti aset, nama item, dan UI. 🎯 Perkiraan ±60–70% kode bisa dipakai ulang.

---

## 3. Desain game

### 3.1 Pitch satu paragraf

> Kamu membuka lapak makanan di pasar malam yang tidak pernah tidur. Layani pelanggan, nyalakan wok di momen yang tepat, upgrade dapur, undang teman ke lapakmu, dan bersama seluruh server nyalakan lampion Festival sebelum fajar.

### 3.2 Pilar desain

1. **Rasa progres instan:** 90 detik pertama sudah dapat uang pertama dan upgrade pertama.
2. **Aktif + pasif:** ada skill kecil (api wok) yang memberi bonus, tapi game tetap enak ditinggal (offline earnings).
3. **Dunia bersama:** jalan pasar dilihat semua pemain; lapak orang lain bisa dikunjungi & dibeli dagangannya.
4. **Co-op, bukan PvP:** tidak ada pencurian antar pemain.
5. **Aman untuk semua umur:** tanpa kekerasan, tanpa konten dewasa, tanpa gacha berbayar.
6. **Identitas visual sendiri:** palet lampion hangat, malam hari, hindari estetika "slop" generik.

### 3.3 Lapisan loop

| Lapisan | Durasi | Isi |
|---|---|---|
| Aksi | 5–30 detik | Pelanggan datang → pesanan muncul → masak/tap → koin pop |
| Shift | 3 menit | "Open Hour" dengan jam sibuk; hasil shift ditampilkan, lalu belanja upgrade |
| Sesi | 15–25 menit | 5 shift = 1 "Malam"; ada Street Goal server |
| Harian | — | Quest pelanggan VIP, hadiah login yang tidak menghukum, resep harian |
| Mingguan | — | Update konten (resep/dekorasi/wilayah baru) |
| Musiman | 2–4 minggu | Festival bertema + item kosmetik terbatas |

🎯 Target sesi rata-rata ≥12 menit saat soft launch, ≥19 menit sebagai ambisi (Roblox/GameAnalytics: game dengan sesi 19+ menit tergolong "hit" ✅/⚠️).

### 3.4 Sistem inti (MVP)

| Sistem | Deskripsi |
|---|---|
| Lapak (plot) | 12–16 plot per server; dekorasi & tata letak disimpan |
| Pelanggan | Muncul antre, pesanan ikon; pelanggan VIP langka dengan quest |
| Memasak | Tap/tahan untuk memasak; mini-skill "api wok" memberi bonus tip |
| Upgrade | Kecepatan masak, kapasitas antrean, kompor ekstra, staf otomatis |
| Menu | MVP 8 hidangan; hidangan baru membuka pelanggan & harga lebih tinggi |
| Offline earnings | Pendapatan saat offline, batas 4 jam 🎯 |
| Street Goal | Target server tiap ±15 menit; semua lapak berkontribusi; hadiah bersama |
| Kunjungan | Kunjungi lapak teman/pemain lain; beli dagangan = tip untuk pemilik |
| Festival (prestige) | Reset level lapak, simpan resep & kosmetik, dapat pengganda permanen + buka wilayah baru |
| Koleksi | Album resep, dekorasi, lampion (didapat lewat progres, bukan acak berbayar) |
| Toko | Passes, produk pengembang, kosmetik (Bagian 4) |

### 3.5 FTUE: 10 menit pertama (kritis untuk D1 & algoritma)

Roblox menghitung sinyal seperti play-through rate dan *first-play bounce rate* (pemain yang keluar cepat) dari pengguna yang menemukan game lewat Recommended ✅.

| Menit | Peristiwa |
|---|---|
| 0:00–0:20 | Spawn langsung di lapak sendiri, tanpa menu panjang |
| 0:20–1:30 | Pelanggan pertama, tutorial 3 langkah, koin pertama + efek |
| 1:30–3:00 | Upgrade pertama terbeli; terbuka hidangan ke-2 |
| 3:00–6:00 | Shift pertama dengan jam sibuk; hasil shift + hadiah |
| 6:00–10:00 | Melihat jalan bersama, Street Goal pertama, ajakan "undang teman" |

Catat setiap langkah sebagai funnel event (Bagian 6.7).

### 3.6 Di luar scope (sengaja DIPOTONG)

Chat suara, PvP, trading item antar pemain (butuh moderasi dan kebijakan item), item acak berbayar, avatar kustom, level cerita/dialog panjang, multi-server global economy. Boleh dipertimbangkan setelah KPI terbukti.

---

## 4. Ekonomi & monetisasi

### 4.1 Mata uang

| Mata uang | Cara dapat | Dipakai untuk |
|---|---|---|
| **Koin** (soft) | Gameplay, offline | Upgrade, menu, dekorasi dasar |
| **Lampion** (premium-lunak) | Pencapaian, Festival, daily, beli lewat Robux dengan harga tetap | Kosmetik, skip waktu, slot tambahan |

Satu aturan emas: **ekonomi dihitung di server**; klien hanya menampilkan.

### 4.2 Produk Robux (titik awal, uji A/B)

⚠️ Rentang harga umum game pass di Roblox sekitar 99–999 Robux; angka di bawah 🎯 hanya titik awal.

| Produk | Jenis | Harga awal 🎯 | Catatan |
|---|---|---|---|
| Auto-Serve | Pass | 299 | Otomatis melayani; jangan hilangkan seluruh aktivitas |
| 2x Tip | Pass | 399 | Pengganda tip permanen |
| Slot Lapak ke-2 | Pass | 499 | Kapasitas, bukan pay-to-win keras |
| VIP Lantern Street | Pass | 199 | Area/hiasan eksklusif, tampilan |
| Lampion Pack S/M/L | Developer product | 49 / 149 / 399 | Jumlah tetap (bukan acak) |
| Skip Shift / Rush Boost | Developer product | 25–75 | Konsumsi berulang |
| Kosmetik lapak (cat, papan nama, lampion) | Developer product / pass | 49–249 | Terbukti jadi pendorong belanja di game top ⚠️ |
| Langganan "Night Pass" | Developer subscription | ❓ | Cek ketersediaan & bagi hasil di Creator Hub |

⚠️ Satu analisis pihak ketiga menyebut kosmetik/ekspresi diri jadi pendorong belanja terbesar di game top, dan pay-to-win tidak menonjol. Desain toko kita mengikuti itu: kosmetik di depan, boost di belakang.

### 4.3 Creator Rewards

Creator Rewards (menggantikan Engagement-Based Payouts sejak 24 Juli 2025) membayar 5 Robux per hari jika game kita termasuk yang dimainkan ≥10 menit oleh *active spender* ✅. Hadiah punya masa tahan 60 hari ✅. Artinya: retensi dan waktu bermain ikut menghasilkan uang, bukan hanya pembelian.

### 4.4 Yang SENGAJA dihindari

- **Item acak berbayar (egg/crate/gacha).** Jika dijual dengan Robux wajib: menampilkan semua hasil + peluang numerik (persentase total 100%), tombol "Info/Details" yang jelas, pembatasan per pengguna via `PolicyService` (`ArePaidRandomItemsRestricted`, `IsPaidItemTradingAllowed`) ✅. Acak yang didapat gratis lewat gameplay tidak wajib pengungkapan ✅. Jadi: acak hanya untuk hadiah gratis; yang berbayar = hasil tetap.
- **Mekanik "scroll feed" berhadiah** (video pendek + autoplay + reward): dibatasi Roblox di katalog Kids/Select setelah kasus Steal an Egg ⚠️/✅. Jangan buat.

### 4.5 Penghasilan bersih (kasar)

- Kurs DevEx standar **$0,0038 per Earned Robux**; 30.000 Robux = $114 ✅.
- Kurs **U.S. 18+ $0,0054** untuk belanja pemain AS terverifikasi 18+ di game eligible ✅ (Bagian 9.4).
- Roblox menyebut porsi developer sekitar **25% dari tiap dolar belanja pemain** setelah biaya platform dan DevEx ✅.

---

## 5. Break-even, KPI, dan kill-criteria

### 5.1 Definisi break-even

Karena kamu tidak ada biaya tunai, "break-even" di sini =
1. payout DevEx pertama (30.000 Earned Robux), lalu
2. pendapatan bulanan melampaui biaya langganan/alat yang kamu pakai (jika ada), dan
3. nilai waktu: sadari bahwa ±336 jam tidak akan "balik modal" di bulan-bulan awal.

### 5.2 Simulasi kasar (🎯 asumsi ilustratif)

Asumsi: konversi payer harian ≈0,66% dan ARPPU ≈300 Robux (dari data satu game nyata; **bukan benchmark platform**). Kurs standar $0,0038.

| DAU | Pendapatan bersih/bulan | Jika semua dari AS 18+ eligible |
|---|---|---|
| 500 | ≈ $114 | ≈ $163 |
| 1.000 | ≈ $229 | ≈ $325 |
| 2.000 | ≈ $457 | ≈ $650 |

Dengan biaya bulanan $100–300, titik impas sekitar **440–1.300 DAU**. Angka ini sangat sensitif pada konversi & ARPPU aktual. Perbarui setelah ada data nyata.

Konteks distribusi: creator DevEx menerima total ±$1,7 miliar (Jul 2025–Jun 2026), top 10 rata-rata $65,7 juta, median ±$1.500 ⚠️.

### 5.3 Benchmark platform (GameAnalytics, Roblox) ⚠️

| Metrik | P25 | Median | P75 | P90 |
|---|---|---|---|---|
| D1 retention | 8,4% | 10,3% | 12,9% | 15,9% |
| D7 retention | 1,0% | 1,5% | 2,5% | 3,9% |
| D30 retention | 0,3% | 0,5% | 0,9% | 2,0% |

Median ARPPU ≈ $0,70; top 10% ≈ $2,33; top 5% ≈ $4,80 ⚠️.

### 5.4 Target kita 🎯

| Metrik | Gate lanjut (soft launch) | Bagus | Catatan |
|---|---|---|---|
| D1 | ≥ 10% | ≥ 13% | Median → P75 |
| D7 | ≥ 1,5% | ≥ 2,5% | |
| Sesi rata-rata | ≥ 12 mnt | ≥ 19 mnt | |
| Konversi payer | ≥ 0,7% | ≥ 1% | Titik awal, validasi dengan data sendiri |
| First-play bounce | turun tiap iterasi | — | Sinyal negatif di algoritma ✅ |

### 5.5 Kill-criteria / pivot

Setelah **3 siklus iterasi (±6 minggu live)**:
- D1 < 8% **atau** sesi rata-rata < 8 menit → pivot tema (Bagian 2.4) memakai sistem yang sama, atau berhenti.
- Jika sistem sehat tapi impresi rendah → fokus ke thumbnail/ikon dan klip sosial, bukan iklan.

Catat keputusan di log (Lampiran C) agar tidak terjebak sunk cost.

---

## 6. Arsitektur teknis

### 6.1 Stack

| Lapisan | Pilihan |
|---|---|
| Engine | Roblox Studio (versi terbaru) |
| Bahasa | Luau, `--!strict` untuk modul inti |
| Data | DataStore dengan session locking; disarankan modul komunitas **ProfileStore** (cari thread DevForum "ProfileStore"; cek versi & lisensi terbaru ❓) atau wrapper sendiri mengikuti panduan resmi |
| AI | Antigravity + Studio MCP server bawaan Roblox ✅ |
| Versi | Backup `.rbxl` rutin + riwayat versi Studio. Opsional: Rojo + Git jika kamu ingin file-based |
| Analitik | Creator Hub Analytics + event kustom (6.7) |

### 6.2 Struktur proyek

```
ReplicatedStorage/
  Shared/           -- konfigurasi, tipe, util, balance tables (read-only)
  Remotes/          -- RemoteEvent/RemoteFunction (nama konsisten)
ServerScriptService/
  Services/
    DataService         -- load/save, session lock, receipt log
    EconomyService      -- semua perubahan Koin/Lampion (satu pintu)
    PlotService         -- alokasi plot, tata letak, persistensi
    CustomerService     -- spawn, antrean, pesanan
    CookingService      -- validasi aksi masak, bonus api wok
    OfflineService      -- hitung pendapatan offline
    PrestigeService     -- Festival (prestige)
    StreetGoalService   -- target server & hadiah
    VisitService        -- kunjungan & tip
    ShopService         -- passes, products, ProcessReceipt
    QuestService        -- harian/mingguan
    AnalyticsService    -- funnel & economy events
StarterPlayerScripts/
  Controllers/      -- UI, input, efek, kamera
StarterGui/         -- UI (fonts bawaan Roblox)
```

Aturan: **satu service = satu tanggung jawab**; tidak ada logika uang di klien.

### 6.3 Skema data pemain (contoh)

```lua
--!strict
export type PlayerData = {
        Version: number,
        Coins: number,
        Lanterns: number,
        Prestige: number,
        Region: string,
        Menu: { [string]: number },          -- id hidangan -> level
        Upgrades: { [string]: number },
        Plot: { Layout: { any }, Cosmetics: { string } },
        Collection: { [string]: boolean },
        Quests: { Daily: { any }, Weekly: { any }, ResetAt: number },
        LastSeen: number,                    -- os.time() dari server
        ProcessedReceipts: { [string]: boolean },
        Settings: { [string]: any },
        Flags: { [string]: boolean },        -- onboarding dll.
}
```

Selalu simpan `Version` dan sediakan migrasi data.

### 6.4 Pola data & pembelian (dari panduan resmi) ✅

- Baca DataStore sekali di awal sesi; simpan berkala, saat pemain keluar, saat pembelian diproses, dan saat server mati. Simpan semua dalam satu tabel.
- Antrean per-key dengan exponential backoff + jitter; gunakan **session locking** (GUID di metadata `UpdateAsync`).
- Jika load gagal: pakai data default, tandai profil error, **jangan pernah ditulis balik**, beri tahu pemain.
- `BindToClose` hanya ±30 detik: simpan paralel.
- Beri offset acak pada autosave pertama agar server tidak menyimpan serentak.
- **ProcessReceipt**, urutan: (1) pastikan data pemain sudah termuat tanpa error; (2) cek `PurchaseId` sudah tercatat atau belum (sudah dicatat & tersimpan → `PurchaseGranted`; tercatat tapi belum tersimpan → `NotProcessedYet`); (3) beri item di memori, catat `PurchaseId`, simpan; (4) kembalikan `PurchaseGranted` hanya jika simpan sukses.

### 6.5 Offline earnings (contoh)

```lua
--!strict
local MAX_OFFLINE_SECONDS = 4 * 60 * 60  -- 🎯 batas 4 jam
local OFFLINE_RATE = 0.5                 -- 🎯 50% dari pendapatan aktif

local function computeOffline(data: PlayerData, incomePerSecond: number, now: number): number
        local away = math.clamp(now - data.LastSeen, 0, MAX_OFFLINE_SECONDS)
        return math.floor(incomePerSecond * away * OFFLINE_RATE)
end
```

Gunakan `os.time()` di server. Jangan percaya waktu dari klien.

### 6.6 Anti-exploit & validasi remote

- Klien hanya "meminta"; server memvalidasi tipe, rentang, jarak, kepemilikan, dan cooldown.
- Rate-limit setiap `RemoteEvent` per pemain.
- Batasi sanity check (mis. koin per detik tidak boleh melebihi batas teoretis) dan catat anomali.
- Jangan simpan pengganda sensitif di klien. Jangan kirim data ekonomi mentah ke semua pemain.

### 6.7 Analitik & eksperimen

- Gunakan event kustom/funnel untuk: `tutorial_step_N`, `first_coin`, `first_upgrade`, `first_shift_complete`, `visit_friend`, `street_goal_join`, `purchase_*`, `festival_prestige`.
- Catat dua hal tiap iterasi: perubahan apa yang dibuat dan metrik apa yang bergerak.
- Fitur eksperimen/A-B di Creator Hub: ❓ cek ketersediaan dan metrik yang didukung.

### 6.8 Performa (mayoritas pemain di ponsel)

- Aktifkan `StreamingEnabled`.
- Mesh ≤ 10.000 segitiga (default batas pembuatan mesh Assistant ✅), hindari Union, gunakan MeshPart dan material sederhana.
- Batasi jumlah NPC pelanggan aktif per plot. Tier 2: render pelanggan sebagai visual kosmetik di klien, logika pesanan sebagai data di server.
- Uji di ponsel kelas menengah sebelum launch.
- Target 🎯: stabil ≥30 FPS di ponsel menengah, waktu muat singkat.

---

## 7. Workflow AI + MCP (Antigravity ↔ Roblox Studio)

### 7.1 Setup (resmi) ✅

1. Di Studio: **Assistant → … → Manage MCP Servers → Enable Studio as MCP server** (indikator hijau menunjukkan jumlah klien terhubung).
2. **Assistant Settings → MCP Servers → Quick connect →** aktifkan **Antigravity** (klien lain yang didukung: Codex CLI, Claude Code, Claude Desktop, Cursor, Gemini CLI, VS Code).
3. Atau JSON manual di konfigurasi MCP klien, entri `Roblox_Studio` di `mcpServers`:
   - Windows: `command: cmd.exe`, `args: ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"]`
   - macOS: `command: /Applications/RobloxStudio.app/Contents/MacOS/StudioMCP`
4. Restart Studio dan klien. Pastikan indikator hijau.
5. Klien harus mendukung transport `stdio`.

Catatan: server MCP Rust komunitas/resmi lama (`studio-rust-mcp-server`) sudah **diarsipkan**; gunakan yang bawaan Studio ✅.

### 7.2 Tool yang tersedia ✅ (ringkas)

| Kelompok | Tool |
|---|---|
| Skrip | `script_read`, `multi_edit`, `script_search`, `script_grep` |
| Aset | `generate_mesh`, `generate_material`, `generate_procedural_model`, `generate_animation`, `search_asset`, `insert_asset`, `upload_image`, `store_image` |
| Data model | `search_game_tree`, `inspect_instance`, `subagent` |
| Luau | `execute_luau` |
| Playtest | `start_stop_play`, `get_console_output`, `get_studio_state`, `screen_capture` |
| Input | `character_navigation`, `user_keyboard_input`, `user_mouse_input` |
| Lain | `save_place` (menyimpan, **tidak** mempublikasikan), `list_roblox_studios`, `http_get`, `skill`, `submit_feedback` |

Batas: `script_search` maks 10 hasil, `script_grep` maks 50, animasi maks 10 detik; semua panggilan butuh `studio_id`. Prosedural model dibatasi **50 per 24 jam (rolling)** dan mesh default maks 10.000 segitiga ✅.

### 7.3 Keamanan kerja

- Klien MCP **bisa membaca dan mengubah place yang terbuka** ✅ → sambungkan hanya klien yang kamu percaya.
- Simpan backup `.rbxl` sebelum sesi AI besar. Gunakan riwayat versi.
- **Jangan menaruh rahasia** (kunci API) di skrip.
- Model/skrip dari Creator Store bisa berisi kode berbahaya (backdoor): cek semua `Script` di dalamnya sebelum dipakai ❓/praktik umum.

### 7.4 Strategi kuota AI

- Pakai model terkuat untuk **perencanaan & arsitektur** (sekali per fitur), model lebih murah untuk eksekusi rutin.
- Beri konteks kecil dan terarah: file `AGENTS.md` (Lampiran A) + modul relevan saja.
- Satu fitur per sesi, selesai dan teruji sebelum lanjut.
- Pengguna melaporkan batas pemakaian Assistant bawaan terasa ketat dan kegagalan generasi tetap memakan kuota ⚠️, jadi jangan jadikan Assistant satu-satunya jalur.

### 7.5 Siklus kerja per fitur

1. **Plan:** tulis spesifikasi 5–10 baris (input, output, aturan, kasus tepi).
2. **Build:** AI membuat modul; kamu baca diff-nya.
3. **Test:** AI menjalankan playtest via `start_stop_play` + `get_console_output`; kamu uji sendiri di ponsel/emulator.
4. **Review:** cek keamanan (validasi remote), performa, dan data.
5. **Save:** `save_place`, lalu catat di log (Lampiran C).

Kamu tidak perlu menjadi programmer Luau ahli, tapi **harus bisa membaca** logika dan mengetes. Ikuti kurikulum inti Roblox (membangun obby bersama Assistant) di minggu pertama ✅.

---

## 8. Daftar aset lengkap

### 8.1 Model 3D

| Kategori | Item | MVP | Pasca-launch | Sumber |
|---|---|---|---|---|
| Lapak | Modul: dasar, meja, atap, papan nama, lampion, kompor, wok, panci | 8 modul | +dekor musiman | Assistant `generate_mesh` / procedural; Creator Store |
| Hidangan | Model/ikon makanan | 8 | +4 per update | Mesh sederhana atau ikon 2D di billboard |
| Lingkungan | Jalan, bangunan latar, tiang lampu, tenda, pohon, tong, tangga | 1 wilayah | +1 wilayah/bulan | Prosedural + Creator Store |
| Pelanggan | NPC bervariasi (rig R15 dengan HumanoidDescription/aksesori acak) | 8 tampilan | +VIP | Roblox rig; cek kebijakan aset ❓ |
| Dekorasi koleksi | Lampion, banner, patung kecil | 12 | +8 per musim | Mesh sederhana |
| Fasilitas | Panggung Festival, area Street Goal | 1 | — | Prosedural |

Spesifikasi: mesh ≤10k segitiga, tekstur kecil, material sederhana, satu atlas per kelompok jika memungkinkan. Keputusan gaya (9 Des 2026 🎯): semi-realistik kartun, mood karnaval-malam, palet lampion hangat, geometri hemat ponsel, PBR/normal map hanya untuk hero props (Gerbang Pasar, Panggung Festival, Papan Street Goal), hidangan mesh mini, landmark gerbang pasar.

> **Detail bentuk, gaya, dan feel per model** ada di file pendamping: `Night-Market-Tycoon-Model-3D-Guide.md` (panduan naratif per kategori + kamus warna + urutan produksi per minggu roadmap).

### 8.2 2D / UI

| Item | Jumlah | Catatan |
|---|---|---|
| Ikon hidangan | 8 → 20 | 256×256 |
| Ikon mata uang, upgrade, buff | 20–30 | konsisten satu gaya: mini-3D, dirender dari mesh dunia (rig ikon) 🎯 |
| Tombol, panel, progress bar (9-slice) | 1 set | |
| Ikon game | 1 | 512×512 (cek spesifikasi ❓) |
| Thumbnail | 3–5 variasi | 16:9, untuk A/B |
| Ikon pass & produk | 8–12 | 512×512 |
| Badge/pencapaian | 8 | |
| Font | bawaan Roblox | Fredoka One untuk judul + Gotham SS Medium untuk angka/teks; tanpa lisensi tambahan 🎯 |

Semua gambar yang diunggah melewati moderasi Roblox ✅ (praktik umum). Biaya unggah/listing pass: ❓ cek di Creator Hub.

Keputusan gaya UI (9 Des 2026 🎯): panel tiket karnaval (stripe tepi + perforasi + stempel), ikon mini-3D via satu rig render, feedback pop hangat 150–250 ms, HUD bawah-tengah, target sentuh ≥44 px, thumbnail "ramai orang" untuk A/B.

> **Detail bentuk, gaya, dan feel UI per layar** ada di file pendamping: `Night-Market-Tycoon-UI-2D-Guide.md` (anatomi panel tiket, wireframe tiap layar utama, aturan animasi & pairing SFX, modul copywriting, tabel ukuran aset, urutan produksi per minggu roadmap).

### 8.3 Audio

| Item | Jumlah | Sumber |
|---|---|---|
| Musik latar (lo-fi malam, 2–3 trek) | 3 | Creator Store (berlisensi) atau karya sendiri |
| Ambient pasar | 1–2 | Creator Store |
| SFX: koin, masak/wok, klik UI, upgrade, lonceng, lampion, Festival | 15–20 | Creator Store / buat sendiri |

Jangan mengunggah musik berhak cipta orang lain. Batas/biaya unggah audio: ❓ cek.

### 8.4 VFX & pencahayaan

- Partikel: uap, percikan api, koin pop, kilau upgrade.
- Cahaya: Atmosphere malam, Bloom ringan, ColorCorrection hangat, lampu titik pada lampion (batasi jumlah lampu aktif demi performa).
- Animasi: memasak, melayani, idle pelanggan (AI `generate_animation` hingga 10 detik ✅).

### 8.5 Teks & lokalisasi

- Semua string lewat satu modul teks (siap lokalisasi).
- Aktifkan fitur lokalisasi/terjemahan otomatis Roblox untuk target global ❓ cek cakupan bahasa & biaya.

### 8.6 Metadata toko

Judul (unik, jangan mirip game lain), deskripsi dengan kata kunci wajar, tag/genre, maks pemain per server (mis. 12–16), kuesioner rating konten, tautan komunitas (Group), Discord, daftar kode redeem.

---

## 9. Akun, kepatuhan, dan aturan platform

### 9.1 Akun & identitas

- Verifikasi usia (wajib di Roblox) + **2-Step Verification** ✅.
- Buat **Group** untuk memiliki game (memudahkan kolaborasi dan pemisahan dana) ✅ (grup tetap harus berasal dari penghasilan sah untuk DevEx).

### 9.2 Syarat DevEx ✅

- Usia ≥13 tahun.
- ≥30.000 Earned Robux.
- Email terverifikasi.
- Akun portal DevEx.
- Formulir pajak AS: **W-9** (wajib pajak AS) atau **W-8** (non-AS). Sebagai non-AS, kamu mengisi W-8.
- Patuh pada ToU dan Community Standards.
- **Satu permintaan per bulan**, tidak bisa dibatalkan. Estimasi proses ±10 hari kerja (pertama kali), ±5 hari (berikutnya). Selesaikan registrasi portal dalam 1 minggu setelah undangan.
- Dukungan negara: lihat Developer Exchange Terms of Use ❓ (pastikan Indonesia didukung dan syaratnya).
- Konsultasikan kewajiban pajak lokal dengan penasihat pajak.

### 9.3 Jalur publikasi: INI YANG MENGUBAH RENCANA KITA ✅

| Jalur | Siapa yang bisa memainkan | Syarat | Biaya |
|---|---|---|---|
| **16+** | Pengguna ber-age-check 16+ | Akun ≥2 hari + verifikasi usia | **Tidak ada evaluasi, tidak ada biaya** |
| **Semua umur (di bawah 16: Kids 5–8, Select 9–15)** | Termasuk 13–15 | Evaluasi + kuesioner rating konten; akun kreator terverifikasi (≥18: KTP/ID resmi) + 2FA; **biaya refundable sekali per game ATAU langganan Plus/Premium aktif 2 bulan berturut-turut**; ambang 100 pemain unik yang terlibat (age-checked) dalam 60 hari | Ya (jumlah biaya: ❓ cek di Creator Hub → Publish Settings) |

Rincian jalur semua umur:
- Tahap awal game hanya ditampilkan ke pengguna ber-age-check 16+ (uji).
- Roblox memeriksa keaslian pemain (usia akun, riwayat bermain, belanja) dan moderasi/keselamatan.
- Biaya dikembalikan 90 hari setelah eligible. Ada review dipercepat 50.000 Robux (refundable).
- Konten Kids: Minimal/Mild. Select: Minimal/Mild/Moderate.

**Implikasi:** kamu ingin 13+ ("semua umur"). Itu berarti jalur semua umur. Tanpa budget, rencananya:

1. **Soft launch di jalur 16+** (gratis) untuk memvalidasi retensi & konversi.
2. Jika KPI Gate (5.4) lolos → siapkan biaya/langganan dan ajukan jalur semua umur. Biaya refundable, tapi kamu perlu menalangi di awal.
3. Audiens awal akan lebih dewasa, yang bagus untuk belanja & kurs AS 18+ (9.4).

> Koreksi dari jawabanku sebelumnya: aku bilang Roblox Plus wajib. Dokumentasi resmi menyebut **biaya sekali (refundable) ATAU langganan Plus/Premium 2 bulan**.

### 9.4 Kurs DevEx U.S. 18+ ($0,0054) ✅

Berlaku untuk Earned Robux dari passes, produk pengembang, langganan, dan private server yang dibeli pemain **AS terverifikasi 18+**, di game yang memenuhi syarat karakter:
- 100% waktu bermain aktif dengan avatar platform **R15 standar/advanced** (proyek diset **R15 Only**; tidak boleh ada jalan ke R6), atau karakter kustom humanoid/non-humanoid yang memenuhi spesifikasi; game tanpa karakter terlihat juga masuk.
- Animasi R15, bukan R6. Roblox melakukan pengecekan kepatuhan berkelanjutan dan tujuannya mendukung konten yang "novel".

**Aksi:** pakai **R15 Only dari hari pertama** (tanpa biaya) agar eligible. Jangan menjanjikannya, karena Roblox yang menilai.

### 9.5 Kebijakan monetisasi

- **Item acak berbayar:** hindari (Bagian 4.4). Jika kelak dipakai: tampilkan peluang numerik, cek `PolicyService`, sediakan alternatif untuk pengguna terbatas.
- **Reward feed video:** jangan buat (4.4).
- Ikuti Community Standards dan Terms of Use; Roblox boleh menolak DevEx jika melanggar ✅.

### 9.6 Orisinalitas & IP

- Jangan menyalin game lain (nama, thumbnail, tata letak, kode). Roblox menurunkan visibilitas game yang sangat mirip ⚠️ dan pengembang besar menggugat klon ✅/⚠️.
- Nama hidangan generik, tanpa merek dagang. Tanpa IP berlisensi.
- Aset AI: periksa hasil, hindari gaya "generik AI"; Roblox mengakui risiko AI slop dan menyatakan game dengan retensi panjang yang naik ✅.

### 9.7 Indonesia & keselamatan anak ✅

Roblox mewajibkan verifikasi usia di Indonesia dan memisahkan akun di bawah 16 ke tier khusus. Ini sejalan dengan jalur 16+/semua umur di atas. Pantau perubahan regulasi (PP Tunas).

---

## 10. Roadmap 12 minggu @ 28 jam/minggu

| Minggu | Fokus | Deliverable | Kriteria selesai |
|---|---|---|---|
| **1** | Setup + belajar + validasi | Studio + MCP + Antigravity tersambung; kurikulum inti; **Gate Validasi Niche (2.3)**; `AGENTS.md` | Bisa membuat part, skrip sederhana, playtest via MCP |
| **2** | Vertical slice | 1 lapak, 1 pelanggan, 1 hidangan, koin | Loop 90 detik jalan, tanpa crash |
| **3** | Ekonomi & data | Upgrade, menu, UI dasar, simpan/muat data, offline earnings | Data aman antar-sesi; tidak ada duplikasi koin |
| **4** | Dunia bersama | Plot per server, jalan, kunjungan, replikasi | 8–12 pemain stabil di satu server |
| **5** | Co-op & prestige | Shift, Street Goal, Festival prestige, quest harian | Satu "Malam" selesai ujung ke ujung |
| **6** | Monetisasi & analitik | Toko, passes, produk, `ProcessReceipt`, event funnel | Semua pembelian tercatat & tersimpan idempoten |
| **7** | Art pass 1 | Lingkungan, lampion, lampu, audio, VFX | Terlihat sebagai satu gaya; ≥30 FPS ponsel menengah |
| **8** | FTUE, balancing, QA | Onboarding 10 menit, anti-exploit, uji ponsel, bug bash | Checklist pra-launch (Bagian 13) hijau |
| **9** | **Soft launch (jalur 16+)** | Publikasi, ikon/thumbnail, kode redeem, Discord | Mulai mengumpulkan KPI; perbaiki bug kritis |
| **10–11** | Iterasi retensi | Update mingguan (wilayah/resep/dekor), eksperimen thumbnail | D1/D7 membaik tiap pekan |
| **12** | Keputusan | Review KPI vs Gate (5.4) | Lanjut (ajukan jalur semua umur) / pivot / hentikan |

Buffer: sisakan ±10% jam untuk bug tak terduga. Jika tertinggal >1 minggu, potong scope (3.6), jangan memperpanjang polesan.

---

## 11. Launch & pertumbuhan (tanpa budget)

### 11.1 Sinyal yang dinilai algoritma ✅

Recommended for You menilai pemain yang datang lewat rekomendasi: play-through rate, *first-play bounce*, sesi berkualitas, hari bermain per pengguna, dan belanja. Retensi 28 hari kini jadi pusat ✅. Jadi iklan tidak bisa "membeli" ranking organik; yang dihitung hanya perilaku pemain yang ditemukan lewat rekomendasi ✅.

### 11.2 Taktik organik

1. Ikon & thumbnail: uji 3–5 variasi (satu per minggu), ukur play-through.
2. Klip pendek 15–30 detik (Festival, momen api wok) untuk TikTok/Shorts/Reels. Roblox juga mengembangkan tab "Moments" berbasis klip ✅.
3. Kode redeem + Discord kecil; reward undangan teman (co-op memberi keuntungan sosial dan sinyal organik).
4. Kreator konten kecil (nano) lewat kemitraan bagi hasil/hadiah in-game, bukan bayaran tunai.
5. Update mingguan dengan changelog; Roblox mencatat game baru cepat naik (28% top 100 berumur <90 hari per Agustus 2026 ✅), tapi game yang berhenti update cepat mati ⚠️.

### 11.3 Iklan (hanya jika perlu)

Ads Manager: biaya per play rata-rata sekitar $0,008 (objektif Maximize Plays) ✅, dan ads membantu bootstrapping, bukan penggerak utama ✅. Analisis komunitas menyebut di bawah ±5.000 Robux/hari efeknya nyaris nol ⚠️. Dengan nol budget → **tunda iklan** sampai ada penghasilan Robux yang bisa diinvestasikan dan KPI lolos gate.

### 11.4 Kalender live-ops (contoh)

| Pekan | Konten |
|---|---|
| 1 | Resep baru + 4 dekor |
| 2 | Event "Hujan Lampion" (Street Goal khusus) |
| 3 | Wilayah baru (street ke-2) |
| 4 | Festival musiman + kosmetik terbatas |

---

## 12. Risiko & mitigasi

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Tema ternyata padat | Impresi rendah | Gate 2.3 + tema cadangan 2.4 |
| Game dinilai AI slop / klon | Distribusi turun | Identitas visual & sosial, update rutin, tidak menyalin |
| D1/D7 rendah | Distribusi mati | FTUE ketat, funnel event, kill-criteria 5.5 |
| Jalur semua umur butuh biaya | Menahan audiens <16 | Soft launch 16+, tangani biaya setelah KPI lolos |
| Bug duplikasi/hilang data | Kehilangan kepercayaan | Session lock, idempotent receipt, uji tekanan |
| Exploit klien | Ekonomi rusak | Server-authoritative, rate-limit, sanity check |
| Kuota AI habis | Pekerjaan tertahan | Strategi 7.4, rencana tertulis, kerja manual untuk bagian kecil |
| Platform melambat (DAU −9%, bookings −12% YoY di Q3 2026 ⚠️) | Potensi lebih kecil | KPI per game, bukan asumsi pasar |
| Penolakan DevEx / pajak | Uang tertahan | Lengkapi W-8 lebih awal, simpan bukti pendapatan |
| Burnout (28 jam/mgu) | Proyek mati | Ritme tetap, cut scope lebih awal |

---

## 13. Checklist

**Sebelum membangun**
- [ ] Gate Validasi Niche selesai & dicatat
- [ ] Akun terverifikasi usia + 2FA
- [ ] Studio terbaru, MCP tersambung, indikator hijau
- [ ] `AGENTS.md` dibuat (Lampiran A)
- [ ] Group dibuat untuk kepemilikan game

**Sebelum soft launch**
- [ ] R15 Only aktif
- [ ] Semua remote tervalidasi & rate-limited
- [ ] Data aman (session lock, error profile tidak ditulis ulang)
- [ ] `ProcessReceipt` idempoten dan teruji
- [ ] Tidak ada item acak berbayar
- [ ] FTUE 10 menit teruji pada orang baru (≥5 orang)
- [ ] Uji di ponsel menengah; StreamingEnabled
- [ ] Kuesioner rating konten diisi
- [ ] Ikon, thumbnail, deskripsi, tag siap
- [ ] Event analitik terpasang

**Setelah launch**
- [ ] Pantau D1/D7/sesi/konversi harian
- [ ] Catat tiap iterasi di log
- [ ] Update mingguan terjadwal
- [ ] Keputusan minggu ke-12

---

## 14. Hal yang harus kamu cek sendiri (belum terverifikasi) ❓

1. **Jumlah biaya refundable** jalur semua umur (Creator Hub → game → Publish Settings → Manage Audience).
2. Dukungan **DevEx untuk Indonesia** dan kewajiban pajak lokal.
3. Ketersediaan **developer subscription** + bagi hasilnya.
4. Fitur **eksperimen/A-B** dan metrik yang tersedia.
5. Batas & biaya **unggah audio, gambar, pass**.
6. Cakupan **lokalisasi otomatis**.
7. Versi & lisensi terbaru **ProfileStore**.
8. ~~Persaingan tema nyata (Gate 2.3)~~ → **selesai** (9 Des 2026): CCU ketiga pesaing >1 ribu dan <6 ribu (observasi pemilik proyek), dan Restaurant Tycoon 3 dikonfirmasi tanpa fitur sosial sama sekali.
9. Aturan penggunaan **NPC/rig** dan aset katalog dalam game.

---

## Lampiran A. Template `AGENTS.md` (letakkan di konteks AI)

```markdown
# Aturan proyek: Night Market Tycoon (Roblox, Luau)

## Prinsip
- Server-authoritative. Klien hanya meminta; server memvalidasi semuanya.
- Semua perubahan Koin/Lampion hanya lewat EconomyService.
- Gunakan `--!strict` dan tipe eksplisit di modul inti.
- Satu service = satu tanggung jawab. Tidak ada logika uang di klien.
- Jangan yield di loop panas. Gunakan task.spawn/task.wait dengan hati-hati.

## Data
- Struktur data pemain di ReplicatedStorage/Shared/Types. Selalu ada Version + migrasi.
- Muat sekali, simpan berkala + saat keluar + saat pembelian + BindToClose (paralel).
- Gagal muat = profil error, JANGAN simpan balik.
- ProcessReceipt: cek data termuat → cek PurchaseId → beri + catat + simpan → PurchaseGranted hanya jika tersimpan.

## Remote
- Validasi tipe, rentang, kepemilikan, jarak, cooldown. Rate-limit per pemain.

## Larangan
- Tidak ada item acak berbayar. Tidak ada reward feed video. Tidak ada R6.
- Jangan menyalin aset/kode dari game lain. Cek semua skrip dari Creator Store.

## Cara kerja
- Tulis rencana singkat sebelum kode. Satu fitur per sesi. Jalankan playtest + baca console.
- Setelah selesai: ringkas perubahan, risiko, dan cara mengetesnya.
```

## Lampiran B. Contoh prompt

1. **Perencanaan:** "Baca AGENTS.md. Rancang PlotService: alokasi 12 plot per server, simpan tata letak, pulihkan saat join. Beri daftar modul, fungsi publik, event Remote, dan kasus tepi. Jangan menulis kode dulu."
2. **Implementasi:** "Implementasikan EconomyService sesuai rencana. Semua perubahan mata uang lewat satu fungsi `Apply(player, currency, delta, reason)` dengan validasi dan log."
3. **Uji:** "Jalankan playtest, simulasikan 3 pemain join/leave, dan laporkan error console serta potensi duplikasi koin."
4. **Review keamanan:** "Audit semua RemoteEvent: validasi tipe, rate-limit, dan sanity check. Daftar celah dan perbaikannya."
5. **Optimasi:** "Cari sumber lag di server saat 12 pemain aktif; usulkan perubahan paling murah dulu."

## Lampiran C. Log keputusan & iterasi (template)

| Tanggal | Perubahan | Hipotesis | Metrik yang diamati | Hasil | Keputusan |
|---|---|---|---|---|---|
| | | | | | |

## Lampiran D. Sumber utama

- Roblox: Developer Exchange (syarat, kurs, proses) — https://create.roblox.com/docs/en-us/production/monetization/developer-exchange
- Roblox: kurs U.S. 18+ — https://create.roblox.com/docs/en-us/production/monetization/18-plus-devex-rate
- Roblox: Kids and Select (jalur publikasi) — https://create.roblox.com/docs/en-us/production/publishing/kids-and-select
- Roblox: kebijakan item acak berbayar — https://create.roblox.com/docs/en-us/production/monetization/paid-random-items
- Roblox: data & pembelian pemain — https://create.roblox.com/docs/en-us/cloud-services/data-stores/player-data-purchasing
- Roblox: Studio MCP server — https://create.roblox.com/docs/en-us/studio/mcp
- Roblox: Assistant — https://create.roblox.com/docs/en-us/assistant/guide
- Roblox: Discovery — https://create.roblox.com/docs/discovery
- Roblox: Creator Rewards — https://create.roblox.com/docs/en-us/creator-rewards
- Roblox Newsroom: Optimizing Discovery (28 hari) — https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox
- GameAnalytics: benchmark Roblox — https://www.gameanalytics.com/benchmarks-hub
- RoWatcher: 105 klon "Steal a ___" — https://rowatcher.com/news/105-games-cloned-steal-a-one-holds-92-of-the-players
- RoWatcher: 10 game berpenghasilan tertinggi 2026 (estimasi pihak ketiga) — https://rowatcher.com/news/the-10-highest-earning-roblox-games-in-2026-and-what-they-mean-for-the-platform

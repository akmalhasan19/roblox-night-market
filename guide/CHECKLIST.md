# CHECKLIST — Night Market Tycoon

> Turunan dari Blueprint Bagian 13 (`Roblox-Game-Blueprint-Night-Market-Tycoon.md`).
> **Aturan pencatatan:** Hanya item yang sudah **terverifikasi** yang dicentang `[x]`. Item yang ditunda atau masih menunggu konfirmasi pemilik dibiarkan `[ ]`.
> Terakhir diperbarui: 27 Desember 2026.

## Sebelum membangun

- [x] **Gate Validasi Niche selesai & dicatat** — Selesai 9 Des 2026, lulus bersyarat (3 pesaing terdekat solo, dunia bersama + co-op kosong); dicatat di Blueprint Bagian 2.3 dan `guide/LOG.md`.
- [ ] **Akun terverifikasi usia + 2FA** — *Menunggu konfirmasi pemilik* (termasuk penyimpanan **backup codes 2FA** & **nomor HP pemulihan**).
- [x] **Studio terbaru, MCP tersambung, indikator hijau** — Terverifikasi terhubung ke place `Night Market Tycoon` (`placeId: 110209085425031`), perintah read/edit/playtest berjalan normal.
- [x] **`AGENTS.md` dibuat (Lampiran A)** — Tersedia di root proyek (`AGENTS.md`), lengkap dengan aturan prinsip, data, remote, co-op `Helper`, kamus warna, budget geometri, dan konfirmasi target place.
- [ ] **Group dibuat untuk kepemilikan game** — *Ditunda sesuai keputusan proyek*: dibuat sebelum minggu 9 (menjelang soft launch).

## Sebelum soft launch

- [x] **R15 Only aktif** — Terverifikasi lewat playtest R15 (`Humanoid.RigType = Enum.HumanoidRigType.R15`) dengan preset **Consistent Gameplay** aktif (`BodyHeightScale = 0,8765`, `HipHeight = 1,8006` stud, tinggi aktual `5,40` stud).
- [ ] **Semua remote tervalidasi & rate-limited** — *Sebagian*: `ReplicatedStorage/Remotes/PrepStationEvent` sudah tervalidasi + rate-limited di server (Sesi 4); `ShopUpgradeEvent` sudah divalidasi penuh di server (tipe, rentang, peran `Owner`, rate-limit, pembayaran hanya via `EconomyService.Apply`) dan diuji anti-exploit di Sesi 7; remote gameplay lain (Helper, dll.) belum dibuat.
- [x] **Data aman (session lock, error profile tidak ditulis ulang)** — `DataService` produksi (Minggu 3 Sesi 5): session lock GUID + crash recovery, retry backoff+jitter, error profile read-only (0 write), autosave + `BindToClose` paralel, migrasi `Version`; `DataService_Test` 9/9 lulus dengan API Services Studio aktif (`Mode=DataStore`). Ditambah `OfflineService` + `EconomyService.ApplySystemLumpSum` aman (`OfflineService_Test` 8/8, total 17/17 lulus). Diverifikasi ulang Sesi 7: pembelian `cook_speed` Lv1 & `es_limun` Lv2 bertahan setelah rejoin (`Coins=1188`, `PlayerData` cloud 393 byte).
- [ ] **`ProcessReceipt` idempoten dan teruji** — `ShopService` masih stub.
- [ ] **Tidak ada item acak berbayar** — Kebijakan sudah dikunci di Blueprint 4.4 & `AGENTS.md`; verifikasi final setelah `ShopService` selesai (minggu 6).
- [ ] **FTUE 10 menit teruji pada orang baru (≥5 orang)** — Belum diimplementasikan/diuji (target minggu 8).
- [ ] **Uji di ponsel menengah; `StreamingEnabled`** — *Progres parsial (belum dicentang)*: `Workspace.StreamingEnabled = true` (`MinRadius 64`, `TargetRadius 1024`) sudah terverifikasi di place dan uji awal greybox sudah dilakukan di Galaxy A16; uji performa lengkap (≥30 FPS dengan aset, NPC, VFX) dilakukan di minggu 7–8. Catatan Sesi 7: playtest UI/upgrade di iPhone 17 Pro & Galaxy A16 Landscape berjalan 0 error runtime, tetapi ditemukan `MenuModal` terpotong atas 14 px (`Tutup` 8 px) dan `JumpButton` menumpuk tombol beli pada Galaxy A16 — perbaiki sebelum uji performa penuh.
- [ ] **Kuesioner rating konten diisi** — Belum diisi. *(Sekaligus cek `Creator Hub → Publish Settings → Manage Audience` untuk biaya refundable jalur semua umur — menunggu konfirmasi pemilik.)*
- [ ] **Ikon, thumbnail, deskripsi, tag siap** — Belum dibuat (target minggu 8–9).
- [ ] **Event analitik terpasang** — `AnalyticsService` masih stub.

## Setelah launch

- [ ] **Pantau D1/D7/sesi/konversi harian**
- [ ] **Catat tiap iterasi di log** *(Catatan: `guide/LOG.md` sudah aktif dipakai sejak praproduksi; item ini dicentang setelah pemantauan iterasi live berjalan.)*
- [ ] **Update mingguan terjadwal**
- [ ] **Keputusan minggu ke-12**

## Catatan konfirmasi pemilik (belum dicentang)

- [ ] **Backup codes 2FA & nomor HP pemulihan akun** — konfirmasi sudah disiapkan & disimpan aman.
- [ ] **Manage Audience (`Creator Hub → Publish Settings → Manage Audience`)** — konfirmasi nominal biaya refundable jalur semua umur (Blueprint Bagian 14 poin 1).
- [ ] **Group kepemilikan game** - ditunda sampai sebelum minggu 9.

## Progres terverifikasi - Minggu 4 Sesi 8 (27 Des 2026)

- [x] **Generalisasi 12 plot (`Plot_01..12`)** - `CookingService.SetupPlot`, `CustomerService.StartForPlot`, dan teardown bersih untuk seluruh 12 plot; `MultiPlot_Test` lulus (12 plot, 5 prompt/plot = 60 prompt, 72 slot antrean di luar jalan/gang, `minPromptPair=14.00`, `minPromptToForeignPlot=7.50`, isolasi peran Owner Plot_01 ditolak di Plot_02, teardown 12 plot -> 0 booth & 0 NPC); `PlotService._RunPoolSelfTest()` 19 check lulus; simulasi Plot_02 barat (5 prompt, 4 billboard) 0 error.
- [x] **`ShiftService` mid-shift 180 dtk** - `joinTimestamp`/`activeSecondsInShift` + `joinedMidShift` (>10 dtk setelah shift berjalan), rekap menyertakan durasi aktif (mis. `"(gabung tengah shift . 42 dtk aktif)"`), state per pemain dibersihkan saat teardown via `Bootstrap`.
- [x] **Pembulatan harga menu (`UpgradeCatalog`)** - `math.floor((base*(100+15*(menuLevel-1))+50)/100)`; terverifikasi `jagung_bakar` Lv 2 = 58 di HUD MenuModal (Galaxy A16 & iPhone 17 Pro).
- [x] **Billboard `PANGGANGAN` & `COUNTER SERAH`** - `PANGGANGAN`: Size 4.8x1.55, `StudsOffset (0,2.8,0)`, `StudsOffsetWorldSpace = 0`, `MaxDistance 42`, 2 slot; `COUNTER SERAH`: `StudsOffset (0,2.7,0)`, `StudsOffsetWorldSpace = 0`; terverifikasi di plot timur (Plot_01) dan barat (Plot_02).
- [x] **Layout HUD & modal mobile (Galaxy A16 + iPhone 17 Pro Landscape)** - `ManagementButtons` rata kanan di bawah `ShiftBox` (214x56, y=62, gap 8), backdrop modal transparansi 0.45 + `Active=true`, modal responsif `min(480, vp.X-210)` x `min(desired, vp.Y-24)` pada area efektif ScreenGui, `ScrollingFrame` scrollbar 4, tombol >= 56 px; 0 clip & 0 overlap dengan `JumpButton`/`DynamicThumbstickFrame` di kedua perangkat (Galaxy A16 685x338 inset 58; iPhone 17 Pro 750x381 inset 58; area efektif 685x280 / 750x323).
- [ ] **Batas 12 pemain di cloud (`Players.MaxPlayers`)** - `Players.MaxPlayers` read-only via API (nilai Studio saat ini 60); perlu pengaturan manual di Creator Dashboard (Experience Settings/Places -> Max Players = 12) sebelum uji multi-pemain. Kode pemain ke-13+ sudah menangani mode pengunjung read-only (`NMT_PlotFull=true`, `NMT_ActionHint` "Semua 12 lapak sedang terisi - kamu dalam mode pengunjung") tanpa crash.

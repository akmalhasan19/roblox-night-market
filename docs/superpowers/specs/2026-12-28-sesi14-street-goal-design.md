# Desain Sesi 14 — Perbaikan Visual & Street Goal

Status: **disetujui pemilik pada 28 Desember 2026**; dokumen ini mencatat pendekatan yang disetujui, bukan hasil implementasi.

## Intent

Memperbaiki dua bug visual dari playtest Sesi 13 dan menambahkan event server bersama Street Goal serta area Gong/HUD yang aman untuk mobile, tanpa mengubah ekonomi atau tata letak yang sudah terkunci.

## Target dan batas

- Place: **Night Market Tycoon** (`placeId: 110209085425031`, `studio_id: a538cdf0-ce5b-4bdb-984e-1b9338fa9909`), baseline cloud **v77**.
- Semua probe, unit test, dan tangkapan layar memakai `Bootstrap.Disabled = true` + mock terisolasi. Dilarang Play `Mode=DataStore` dan mutasi saldo cloud, termasuk `UserId=164191905`.
- Tidak mengubah `Workspace/Greybox`, kurva `UpgradeCatalog`, `OFFLINE_*`, payout Helper, atau 10 menu MVP.
- Tidak membuat RemoteEvent Client→Server untuk progres/klaim Street Goal; tidak membangun QuestService, VisitService, PrestigeService, ShopService, ProcessReceipt, aset Blender/PBR, audio final, atau UI tiket/9-slice/ikon mini-3D.

## Approaches

1. **Prompt — dipilih:** gunakan `ProximityPrompt.Exclusivity = OneGlobally` pada prompt stasiun dan Gong, lalu verifikasi perilaku aktual Studio. Jika mock masih menunjukkan lebih dari satu popup, tambahkan filter klien hanya untuk menampilkan prompt terdekat dalam jarak aktif. Filter klien tidak boleh mengubah validasi server, `MaxActivationDistance = 7`, peran, atau shortcut yang sudah unik.
2. **Prompt alternatif yang ditolak:** menggeser stasiun atau memperkecil jarak interaksi. Ini melanggar layout preset dan tidak menjamin satu popup.
3. **Billboard — dipilih:** perbesar dan rapikan hanya billboard `COUNTER SERAH` pada ketiga booth, dengan wrapping/padding dan constraint teks yang diuji terhadap string combo terpanjang. Billboard stasiun lain hanya diperbaiki jika pengujian menemukan clip.
4. **Street Goal — dipilih:** modul server-authoritative dengan state `Active → Celebrating → Active`, target dinamis saat siklus dimulai, atribut read-only di `ReplicatedStorage` dan kontribusi per `Player`, tanpa RemoteEvent baru. Progres bertambah tepat satu per `TryServe` berhasil; Owner dan Helper yang hadir sama-sama dicatat sebagai kontributor tanpa double-count.
5. **Reward — dipilih:** whitelist reason `street_goal_reward` di `ApplySystemLumpSum`, dukungan `Koin` dan `Lampion`, guard idempoten per `cycleId/userId`, validasi pemain termuat/tanpa error profil/kontribusi minimum, lalu debounce save melalui DataService. Reason tersebut dikecualikan dari statistik pendapatan aktif ShiftService.
6. **Area — dipilih:** buat `Workspace/RuntimeStreetGoal` hanya saat runtime, bukan mengedit Greybox. Kandidat awal adalah kantong sisi kiri sekitar `(-12, 3, -105)` dengan papan menghadap `+X`; koordinat final dikunci setelah audit jarak terhadap prompt runtime `Plot_01..12` minimal 7,50 stud.
7. **HUD — dipilih:** `StreetGoalBar` tipis di celah atas tengah antara chip mata uang dan `TopRightShiftBox` (kira-kira 195 px pada Galaxy A16). `StreetGoalCelebrationBanner` menggantikan strip sementara selama ±3 detik agar tidak menumpuk dengan kontrol bawah. Modal/picker menyembunyikan strip dan memulihkannya saat ditutup.

## Bagian implementasi

- `ReplicatedStorage/Shared/Config`: konstanta `STREET_GOAL_*` dengan `TODO tuning setelah playtest Street Goal`.
- `ServerScriptService/Services/StreetGoalService`: state machine, kontribusi, idempotensi, replikasi atribut, runtime papan/Gong, animasi satu-shot, dan hook test-only/DI.
- `CookingService`: hook setelah penyajian berhasil dengan `dishCount = 1` per item; owner/helper dilewatkan eksplisit agar Helper tidak double-count dan tetap mendapat kontribusi.
- `EconomyService` dan `ShiftService`: reason reward dan filter statistik.
- `Bootstrap`: satu pintu Init/Start/Stop/PlayerRemoving tanpa koneksi bocor.
- `HudController`: strip, banner, visibilitas modal, dan pengukuran AP/AS pada Galaxy A16 serta iPhone 17 Pro.
- `ServerStorage/UnitTest/Cases/StreetGoal_Test`: scaling target, Owner/Helper, idempotensi, AFK, error profile, expiry, filter Shift, jarak Gong, dan regresi teks/prompt.

## Verifikasi dan hasil yang wajib dilaporkan

- Suite mock lama + StreetGoal + `PlotService._RunPoolSelfTest()`.
- Bukti satu popup, `COUNTER SERAH` tanpa huruf terpotong, area Gong saat Celebrating, dan `overlaps = []`/`clips = []` pada kedua viewport.
- Cleanup Edit datamodel, 0 error console, rekonfirmasi target, lalu `save_place` hanya setelah seluruh pemeriksaan lulus.
- Laporan akhir mencakup versi cloud, file berubah, spesifikasi final, koordinat/jarak, hasil tes, keterbatasan uji dua klien/physical device, dan risiko tuning.

# Hasil Sesi 27 — Opsi A (Night Market Tycoon)

Tanggal: 30 Desember 2026
Target: place **Night Market Tycoon** (placeId 110209085425031, studio_id `a538cdf0-ce5b-4bdb-984e-1b9338fa9909`)
Baseline cloud: v161 → **cloud version 166** (tersimpan, mode Edit)

> **PERINGATAN BACKUP:** backup lokal v161 **tidak tersedia** (yang ada hanya `backups/NightMarketTycoon_v156_pre_sesi26.rbxl`) dan akses baca cloud place tidak diizinkan. Lakukan **File → Save to File As** manual bila ingin jaminan versi lokal sebelum/sesudah perubahan.

## 1. Ringkasan Perubahan

- **Kendali ukuran BillboardGui stasiun (`CookingService`):** `STATION_GUI_SIZE=fromOffset(112,36)`, `COUNTER_GUI_SIZE=fromOffset(128,40)`, `BIG_STATION_GUI_SIZE=fromOffset(132,40)`, `TRASH_GUI_SIZE=fromOffset(104,32)`, `GRILL_GUI_SIZE=fromOffset(120,40)` → ukuran piksel terkendali di Galaxy A16 & iPhone 17 Pro. `TONG SAMPAH` `MaxDistance = 10` (sebelumnya 18) mengurangi noise. Unit test `Wave3Assets_Test` disesuaikan (`10`).
- **Offset elevasi baru:** Counter `plotWorldOffset(1.0, 4.9, 0)`; Pot `(-0.9, 5.0, 0.8)`; Dispenser `(0, 5.0, -1.2)`; Topping `(0, 4.9, -1.6)` → `NMT_BobaToppingStatusGui` world `(23.10, 7.75, -65.60)`, Z **kembali di dalam plot** (batas plot Z ≥ -65.6); Drink `(0, 5.0, 0)`; Prep `(0, 5.0, 0)`; Plating `(-0.8, 4.3, 0)`.
- **`OrderBillboard` NPC dipisah dari `COUNTER SERAH` (`CustomerService`):** ukuran `132×32`, atribut `NMT_OrderPlotId` (di-set dari `anchorId` di `createCustomerModel`), posisi bubble `-geo.CounterRight * 5.4 + Vector3.new(0, 1.35, 0) + geo.CounterLook * 0.6`.
- **Culling + fokus billboard client-only (`PromptVisibilityController`):** state billboard menyimpan `IsCounter`, `IsOrder`, `BaseEnabled`, `WriteUntil`; plot id dari `NMT_OrderPlotId`; evaluasi tiap `Heartbeat`. Plot non-milik `Enabled=false`; overview (`NMT_PlotId=0`, visit=0) hanya `COUNTER SERAH`; plot sendiri hanya 1 stasiun fokus per plot (`pickFocusedStation`: skor `distance * (1 + 30*angle^2)`, wajib `distance <= gui.MaxDistance`); `OrderBillboard` tampil bila Counter fokus atau kamera ≤8 stud dari bubble. Tanpa RemoteEvent baru.
- **Tombol `Upgrade/Menu/Helper` (`HudController`):** `ManagementButtons` pindah ke zona aman kiri-bawah chip (`AnchorPoint (0,0)`, `Position UDim2.new(0, edge, 0, 42)`, non-compact y=48; tombol `64×56`). HUD compact: `KoinChip=(6,8,96,30)`, `LampionChip=(107,8,104,30)`, `TopRightShiftBox=(503,6,176,40)`, `StreetGoalBar=(257,6,172,22)`, `ManagementButtons=(6,42,202,56)`. Overview (`NMT_PlotId=0`) hanya `Helper`.
- **Capaian Sesi 26 dipertahankan:** baris Top HUD `Koin/Lampion/Goal/Shift`, tutup + uap emas Pot Boba (`rate=3.40`, `lightEm=0.55`, `lid posY=5.25` saat panas), `COUNTER SERAH` tanpa badge `④`, `"Sentuh: naikkan nilai jual"` satu baris.

## 2. Tabel Status Tahapan

| Tahap | Item | Status | Bukti |
|---|---|---|---|
| 0 | Backup lokal v161 | PERINGATAN | tidak ada di `backups/`; akses baca cloud tidak tersedia → **Save As manual** |
| 0 | Root cause `Z=-68.4` & `COUNTER SERAH` membengkak | PASS | Plot_03 `right=(0,0,-1)`, `RightOffset 5.6` → Z -65.6; offset lama z -3.2 → Z -68.4 |
| 0 | Ukur `tabletopSurfaceY` vs `totalBboxMaxY` | PASS | bagian 5 dokumen ini |
| 1 | Ukuran BillboardGui stasiun + `COUNTER SERAH` + `OrderBillboard` NPC terkendali | PASS | `CookingService` `fromOffset(...)` (x1 tiap konstanta), `CustomerService` `132`, `5.4`, `NMT_OrderPlotId` |
| 1 | `NMT_BobaToppingStatusGui` kembali dalam plot | PASS | world `(23.10,7.75,-65.60)`, `OUT_OF_PLOT_BILLBOARD_GUIS=0` |
| 1 | Pisah `OrderBillboard` NPC vs `COUNTER SERAH` | PASS | atribut `NMT_OrderPlotId`; `BILLBOARD_VS_BILLBOARD_OVERLAPS=0` |
| 1 | Kurangi noise `TONG SAMPAH` | PASS | `MaxDistance=10`, `Wave3Assets_Test` lulus |
| 1 | Tombol `Upgrade/Menu/Helper` zona aman mobile | PASS | `ACTION_BTN_VS_BILLBOARD_OVERLAPS=0`, `HUD_VS_BILLBOARD_OVERLAPS=0` |
| 1 | Culling plot non-milik + overview hanya Counter | PASS | `NON_OWNED_PLOT_VISIBLE_COUNT=0` di Plot_01/02/03 |
| 1 | Cek cup sealer & 3 tab warna pan di balik rel emas | PASS | `KedaiBoba_Topping_CleanAngle_v2.jpg` (`ClockTime 20.5` saat gelap) |
| 2 | Edit: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, place benar | PASS | `PLACE=110209085425031`; `OLD_ATLAS_GAME_WIDE_COUNT=1` (hanya assertion negatif `Wave4AAssets_Test:101`), `DESCENDANTS_CHECKED=2648` |
| 2 | `RunUnitTest` target 138/138 | PASS (dengan catatan lingkungan) | Play terisolasi: `[SUMMARY] 138 run, 138 passed, 0 failed, 91.610s`; Play normal: 134/138 (4 FAIL teardown artefak NPC live — lihat bagian 6) |
| 2 | `PlotService._RunPoolSelfTest() = true` | PASS | tercetak `PoolSelfTest=true` |
| 2 | Audit 3 booth × 12 plot | PASS | `AUDIT TOTAL_PROMPTS=204 DUP_PROMPTS=0 DUP_BILLBOARDS=0 OVERLAP_PAIRS=0` (sate 72/6, wok 72/6, boba 60/5) |
| 2 | `DataService.IsLoaded before=false after=false` | PASS | Server Play: `before=false after=false` (player `IsLoaded=false`) |
| 2 | 0 referensi atlas lama `125391751330213` | PASS | hanya 1 kemunculan = assertion negatif `Wave4AAssets_Test` baris 101 |
| 2 | `ClientErrors = 0` | PASS | console Play akhir 8 baris, 0 error |
| 2 | Matrix overlap 6 metrik × 2 resolusi × 2 jarak | PASS | semua 0 (bagian 4) |
| 2 | `NON_OWNED_PLOT_VISIBLE_COUNT=0` (Plot_01/02/03) | PASS | Matrix 62 pose |
| 2 | `OUT_OF_PLOT_BILLBOARD_GUIS=0` | PASS | `NMT_BobaToppingStatusGui Z=-65.60 >= -65.6` |
| 2 | 10 screenshot bukti | PASS | `assets/studio_checks/sesi-27/` (semua valid PIL) |
| 3 | Save cloud > v161 | PASS | **cloud version 166** (`Saved`, `TeamCreate`, `notesSaved=true`, `notesTruncated=true`) |
| 3 | `guide/LOG.md`, `hasil-agent.md`, `rangkuman-conversation.md` | PASS | LOG Sesi 27 + dokumen ini + blok ringkasan |

## 3. Screenshot Bukti (`assets/studio_checks/sesi-27/`)

1. `GalaxyA16_Sate_Plot01_v2.jpg` (1002×462)
2. `GalaxyA16_Wok_Plot02_v2.jpg` (1002×462)
3. `GalaxyA16_Boba_Plot03_v2.jpg` (1002×462)
4. `iPhone17Pro_Sate_Plot01_v2.jpg` (941×432)
5. `KedaiBoba_Pot_Close_v2.jpg` (1002×462; pot idle Stok 0/5 — tanpa uap; lihat bagian 7)
6. `KedaiBoba_Overview_Front_v2.jpg`
7. `KedaiBoba_Topping_CleanAngle_v2.jpg` (941×432; cup sealer, rel emas, 3 tab warna pan terlihat)
8. `WokApiMalam_Sauce_vs_Stove_CleanSide_v2.jpg`
9. `WokApiMalam_Close_v2.jpg`
10. `GalaxyA16_Overview_Street_v2.jpg`

## 4. Tabel Metrik Overlap (Matrix 62 Pose, `GuiInset 58 px`)

Resolusi: Galaxy A16 (viewport `685×338`) & iPhone 17 Pro (`750×381`). Jarak: normal `10–14` stud & dekat `4–6` stud di depan Pot/Dispenser/Topping/Stove-Sauce/Counter_A. Semua nilai di bawah adalah jumlah overlap (target 0).

| Metrik | Galaxy A16 normal | Galaxy A16 dekat | iPhone 17 Pro normal | iPhone 17 Pro dekat |
|---|---|---|---|---|
| `TOP_HUD_OVERLAPS` | 0 | 0 | 0 | 0 |
| `ACTION_BTN_VS_BILLBOARD_OVERLAPS` | 0 | 0 | 0 | 0 |
| `BILLBOARD_VS_BILLBOARD_OVERLAPS` | 0 | 0 | 0 | 0 |
| `HUD_VS_BILLBOARD_OVERLAPS` | 0 | 0 | 0 | 0 |
| `NON_OWNED_PLOT_VISIBLE_COUNT` (Plot_01/02/03) | 0 | 0 | 0 | 0 |
| `OUT_OF_PLOT_BILLBOARD_GUIS` | 0 | 0 | 0 | 0 |

Catatan: matrix hanya mencakup pose kamera standar; pose kamera kustom rendah/sangat dekat di luar matrix dapat memunculkan overlap HUD nyata (terbukti pada probe `pot_a`, `boba_b`, street `S1/S2/street_D`). Pose street `S3` bersih (`TOP=0 ACT=0 BB=0`).

## 5. `tabletopSurfaceY` vs `totalBboxMaxY` (Wok Api Malam)

| Mesh | Bbox (X×Y×Z) | `totalBboxMaxY` | Elemen acuan | Nilai acuan | Rekomendasi |
|---|---|---|---|---|---|
| `NMT_WokApiMalam_Sauce` | 4.200×2.986×2.800 | 2.986 | deck meja (`build_remaining_stations.py` baris 517) | `tabletopSurfaceY = 2.240` | **Pertahankan `2.240`, JANGAN scale Y** |
| `NMT_WokApiMalam_Stove` | 5.00×3.00×3.25 | 3.000 (splashguard); grate 2.920 | grate masak | 2.920 | Tetap |
| `NMT_Lapak_Counter_A` | — | 3.000 | top counter | 3.000 | Tetap |
| `NMT_WokApiMalam_Topping` | — | 2.420 | deck (`build_remaining_stations.py` baris 701) | 2.420 | Tetap |

**Rekomendasi tegas:** pakai `tabletopSurfaceY = 2.240` apa adanya (sesuai deck mesh asli). Angka `2.986` adalah tinggi total termasuk splash/rim belakang, bukan permukaan meja; men-scale Y akan menurunkan deck dan merusak penempatan item masak. Tidak ada perubahan mesh Blender / scale Y dilakukan.

## 6. Hasil Unit Test (Jujur, Apa Adanya)

- **Play normal (Bootstrap aktif):** `[TOTALS] 138 run, 134 passed, 4 failed` (90.096 dtk). Empat FAIL semuanya di assertion teardown `expect.equal(#RuntimeNPCs:GetDescendants(), 0)` — dapat 51 descendant (= 3 NPC live milik loop pelanggan server utama): `MultiPlot_Test:275`, `MultiBooth_Test:555`, `TrashCan_Test:495`, `Wave4AAssets_Test:480`. Penyebab: `execute_luau` Server memakai require-cache/VM terpisah, sehingga `StopForPlot` dari VM tes tidak menghentikan loop live server utama yang sedang melayani pemain Play. Bukan regresi kode Sesi 27 (134 test lain PASS, termasuk seluruh assertion fungsional di dalam 4 file tes tersebut; logika audit 3 booth × 12 plot juga tercetak benar sebelum teardown). Tidak ada test yang diubah/dilonggarkan.
- **Play terisolasi (Bootstrap di-disable sementara di memori Edit, tidak di-save; flag dipulihkan sebelum save):** `[SUMMARY] 138 run, 138 passed, 0 failed, 91.610s` — membuktikan suite lengkap lulus 138/138 pada kode yang sama ketika tidak ada NPC live server yang bersaing di `Workspace.RuntimeNPCs`.
- **Setelah pemulihan:** Edit: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`; Play bersih terakhir: console 8 baris, 0 error.

## 7. Panduan Uji Manual (untuk User)

### A. Play Normal — 1 pemain, 3 booth
1. Pastikan Studio mode Edit: `Bootstrap.Disabled = false`, `UnitTestRunner.Disabled = true`.
2. Tekan **Play** (1 pemain); tunggu `[Bootstrap] Server aktif` dan `Data dimuat`.
3. **Plot_01 (sate_malam) → Plot_02 (wok_api_malam) → Plot_03 (kedai_boba)** via tombol lapak. Periksa:
   - Hanya billboard plot sendiri yang tampil; plot lain tidak terlihat (`Enabled=false`), dan di overview hanya `COUNTER SERAH` yang muncul.
   - Ukuran label stasiun terbaca di layar HP; `TONG SAMPAH` hanya muncul saat dekat (≤10 stud).
   - Tombol `Upgrade/Menu/Helper` di kiri-bawah chip tidak menabrak `Shift`, analog kiri, tombol lompat kanan, atau billboard plot lain; di overview hanya tombol `Helper`.
   - Bubble order NPC tampil terpisah dari `COUNTER SERAH` dan hilang saat kamera jauh.
   - **Wok Api Malam:** rasakan jangkauan klik prompt Wok `±1.80` vs tungku `±1.25` (tidak terlalu mudah/terlalu sulit, nyaman di layar sentuh).
   - **Kedai Boba:** isi panci → `Merebus` (tutup terangkat + uap emas) → tuang ke dispenser → pilih topping & seal (cup sealer + 3 tab warna pan di balik rel emas terlihat) → serah.
4. Buka **Console** (F9): pastikan tidak ada error merah.

### B. Server and Clients — 2 klien (Helper / Visit / Tip / Quest / Festival)
1. Aktifkan **Server and Clients** dengan 2 pemain (Owner di klien 1; akun kedua Helper/Visitor di klien 2).
2. **Helper:** Owner mempekerjakan Helper (maks 2); Helper boleh memasak/menyajikan, **tidak boleh** upgrade/menu/layout/prestige/shop. Uji **"Keluarkan Helper"**.
3. **Visit:** pemain lain berkunjung; billboard plot tuan rumah tampil sesuai izin kunjungan, plot lain tetap tersembunyi.
4. **Tip:** pengunjung memberi tip; saldo Owner bertambah lewat `EconomyService` (bukan potongan).
5. **Quest:** selesaikan 1 quest harian; progres & reward muncul.
6. **Festival/Prestige:** Owner prestige; Helper/Visitor ditolak di server.
7. Console kedua klien: 0 error.

### C. Ukur FPS di Galaxy A16 (target ≥30 FPS)
1. Device Simulator → `Samsung Galaxy A16` di klien.
2. Jalankan Shift dengan 3 booth aktif bergantian; buka **Performance Stats** (FPS, Memory, Network).
3. Catat FPS minimum & rata-rata: (a) 1 booth aktif, (b) 2 booth, (c) 3 booth / co-op 2 pemain.
4. Jika FPS < 30: prioritaskan **lazy-spawn** model menu (`sate_malam` ~10.628 tri × 12 plot ≈ **127k tri**) sebelum menambah konten baru.

## 8. Catatan Jujur & Sisa Risiko

- **Backup:** tidak ada backup lokal v161 → lakukan Save As manual.
- **Pot Boba di screenshot:** `KedaiBoba_Pot_Close_v2.jpg` menampilkan pot idle (Stok 0/5, tanpa uap); runtime terukur `NMT_PotSteam rate=0.00, life=1.10–1.80, lightEm=0.55, enabled=true` dan tutup `NMT_KedaiBoba_Pot_Tutup posY=5.109` (tertutup saat idle). Bukti uap emas + tutup terangkat saat panas = Sesi 26 `KedaiBoba_Pot_Steam_Live.jpg`.
- **Dummy NPC putih** (block/sphere) tetap backlog terpisah; bukan bagian Sesi 27.
- **Artefak harness screenshot:** buble order pada screenshot Sate menampilkan pesanan boba karena Plot_01 dipaksa `sate_malam` sementara `ActiveBooth` = `kedai_boba`; ini bukan bug gameplay.
- **Audit matrix** hanya pose standar; kamera kustom rendah/sangat dekat masih bisa memunculkan overlap (lihat bagian 4).
- **Runtime uji tidak tersimpan:** semua perubahan sementara (Bootstrap disable saat tes terisolasi, device simulator, atribut kunjungan) dilakukan di memori dan dipulihkan; yang tersimpan ke cloud hanya perubahan kode edit-mode.

## 9. Rekomendasi Tegas

**Siap Uji Manual v166+ lalu lanjut Gelombang 4B-1.**

- Semua gate fungsional Sesi 27 PASS: unit test 138/138 (isolasi) / 134/138 (normal, 4 artefak NPC live), pool self-test `true`, 204 prompt 0 duplikat/overlap, 0 referensi atlas lama, 0 error console, matrix overlap 0, 10 screenshot valid, cloud v166.
- **Jangan** scale Y atau ubah mesh Wok Api Malam; `tabletopSurfaceY = 2.240` sudah benar.
- Tunda revisi mesh/optimasi lain kecuali uji FPS Galaxy A16 < 30 FPS; bila ya, jalankan lazy-spawn `sate_malam` lebih dulu.
- Satu patch kecil opsional sebelum 4B-1 bila user menemukan overlap pada sudut kamera kustom di HP.

---

## Sesi 28 — Status, Keybind, Root Cause & Checklist Uji Manual v178+

### 1. Status & Keybind Desktop
| Item | Hasil |
|---|---|
| Cloud | baseline v166 → **v178** (Edit mode, `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`) |
| Unit test | `RunUnitTest(nil, 21)` terisolasi **138/138 PASS**, `DataService.IsLoaded before=false after=false` |
| Pool & prompt | `PlotService._RunPoolSelfTest()=true`, `3 booth × 12 plot` → `TOTAL_PROMPT=204`, `0` duplikat |
| Console | Play normal `ClientErrors = 0` |
| Kamera Masak | `Classic` zoom `0.5` + `LocalTransparencyModifier=1` (22/22 part) + reticle + chip `Mode: Masak` |
| Kamera Jalan-jalan | `Classic` zoom `0.5–24` + `LocalTransparencyModifier=0` + avatar/sayap tampil |
| Modal stack | 12 ID terdaftar, `3→2→1→0` aman, proxy `Modal=true`/`Active=false`, prompts diblokir saat modal |
| Verdict `LockFirstPerson + Modal=true` | **Ditolak di Studio Play**: native `LockFirstPerson` memaksa `MouseBehavior=LockCenter`; dipakai `Classic` zoom `0.5` + `LockCenter`/`Default` eksplisit |
| Batas jujur | Mouse automation Studio tidak menancap ke GUI saat viewport menangkap mouse → uji mouse nyata wajib |

**Keybind Desktop final (0 bentrok dengan `B/E/F/Q/R/T/V/X`):**
`U` = Upgrade · `M` = Menu · `C` = Resep (langsung tab Resep) · `H` = Helper · `L` = Toggle `Masak ↔ Jalan-jalan` · tahan `LeftAlt` = lepas kursor sementara · keycap hanya tampil di Desktop.

### 2. Root Cause `"Aksi ditolak"` Wok & Plot 01 Boba
- `TryPlating` menolak `carried.Plated == true` → `"ItemAlreadyPlated"`, tidak dipetakan di `mapErrorCodeToHint` → fallback `"Aksi ditolak"`; `refreshPlatingVisuals` juga tetap menyalakan prompt `Plating`. Semua 3 menu Wok punya `PlatingBonus > 0` (bukan allowlist).
- Fix: 17 kode error dipetakan (`"ItemAlreadyPlated"` → `"Sudah diberi saus — langsung sajikan"`), prompt `Plating` dimatikan + `"Sudah di-plating"` bila item sudah plated, head `BillboardGui` `NMT_CarriedItemGui` dihapus → hanya 1 `CarryPill`.
- Plot 01 Boba: **bukan bug routing**, artefak `ActiveBooth` live-test; `CustomerService.generateOrderItems` sudah memfilter `boothDef.Menus`.

### 3. Checklist Uji Manual v178+
1. **Masak FPV (HP & Desktop):** masuk lapak → avatar & aksesori tak menghalangi; Desktop kursor terkunci tengah + reticle halus; swipe/joystick lancar.
2. **Auto-unlock kursor:** buka `Tutorial`, `RESEP BARU!`, `Menu`, `Resep`, `Upgrade`, `Helper`, picker stasiun → kursor bebas, klik tombol tak tembus ke prompt; tutup semua → kursor terkunci lagi. Uji mouse nyata & `LeftAlt`.
3. **Buku Resep:** tab `Resep` di `Menu` + shortcut `C`; `Alur Lapak` + `Daftar Resep Menu` dengan badge `BARU`; tutup & buka kapan saja.
4. **Wok plating:** masak `Pangsit Goreng Krispi` → sentuh `Meja Saus & Plating` sekali → prompt berubah `"Sudah di-plating"` / `"Sudah diberi saus — langsung sajikan"` (tak ada `"Aksi ditolak"`); **1** indikator `Bawa:`.
5. **Goal clamp:** sudut dekat `③ TOPPING & SEAL` / `COUNTER SERAH` → tak pernah menyentuh bar `Goal`.
6. **Mode Jalan-jalan:** chip `L` / toggle → avatar tampil, scroll zoom bebas >10 stud; menjauh >20 stud dari plot otomatis masuk Jalan; manual override tidak di-yank balik.
7. **Tutorial sekali per lapak:** `sate_malam`, `wok_api_malam`, `kedai_boba` masing-masing 1×; flag tersimpan di `PlayerData.Flags`, rejoin tak mengulang.
8. **Regresi:** 2 klien Helper/Visit/Tip/Quest/Festival + FPS Galaxy A16 ≥30 FPS seperti checklist Sesi 27.

## Sesi 29 — Hotfix Klik Modal & Polish Minor (cloud v182)

- **Root cause:** proxy full-screen `NMT_ModalCursorGui` (`DisplayOrder=100`) memblokir klik modal. Dipindah ke `DisplayOrder=0`; tutorial/resep kini punya backdrop Active sendiri dan tombol 56 px.
- **Hook:** `TutorialFlow.startBoothIntro(boothId)` adalah placeholder bersih untuk cutscene NPC nanti; logika unlock/flag `DataService` tidak berubah.
- **Polish:** sub-tab Menu selalu bisa diklik, padding atas Buku Resep 8 px dan `UIPadding` tidak hilang saat rebuild, keycap hanya Desktop, lateral `OrderBillboard` 7.0 untuk Third Person.
- **Verifikasi:** klik nyata Desktop & Galaxy A16 untuk tombol tutorial/resep/Upgrade/Menu/Helper; `RunUnitTest` terisolasi **138/138 PASS**, `PoolSelfTest=true`, smoke final `ClientErrors=0`. Device simulator `default`; Edit `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`; cloud **v182**.
- **Bukti:** 3 screenshot di `assets/studio_checks/sesi-29/`.
- **Risiko:** device simulator/input Studio bukan physical device; uji manual mouse nyata dan 2 klien masih dianjurkan. Backup lokal v178 belum ada → **File → Save to File As...** manual.

### Backlog Terkunci — Cutscene Tutorial NPC Mentor (pemilik resto sebelumnya / kerabat yang mengajari pemain & bekerja sama, dikerjakan setelah aset Gelombang 4B + model NPC + game logic final; Buku Resep tetap list teks)

- Gunakan `TutorialFlow.startBoothIntro(boothId)` sebagai satu entry point; jangan ubah logika unlock/flag saat mengganti placeholder dengan cutscene NPC Mentor.

---

## Sesi 30 — Gelombang 4B-1 (Gerbang Pasar, Tiang Lampu Tali, Ruko Fasad & Pohon) + 2 Polish Minor v182 (cloud v186)

> **PERINGATAN BACKUP:** Backup lokal `.rbxl` untuk `v182` belum tersedia (file lokal terakhir di folder `backups/` adalah `NightMarketTycoon_v156_pre_sesi26.rbxl`, `319.768 B`). Segera lakukan **File → Save to File As...** manual di Studio.

### 1. Identitas Place & Hasil Akhir
- Place: **Night Market Tycoon** (`placeId: 110209085425031`, `universeId: 10795341011`, `creatorUserId: 164191905`, akun `JRCRunning12`)
- Studio aktif: **`1e2933c9-53e6-46ed-b3d2-a33852034f93`** (ID lama di brief `a538cdf0-...` sudah tidak terhubung)
- Cloud version: `v182` → **`v186`** (`Saved to Roblox`, `TeamCreate`, `notesSaved=true`, mode **Edit**)
- State akhir: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, device simulator `default`, `RuntimeBooths/RuntimeNPCs/RuntimeStreetGoal=false`, `ServerStorage.GreyboxBackup_Gerbang` tersimpan aman (reversible).
- Artefak lokal: `assets/blender/scripts/build_wave4b1_env.py`, `verify_wave4b1.py`, `assets/blender/exports/Wave4B1_Install.luau`, `wave4b1_report.json`, `wave4b1_fbx_audit.json`, `uploaded_wave4b1_ids.json`, 4 `.blend`, 4 `.fbx`, 4 `.glb`, 9 tekstur `_color.png`, 12 preview Blender.

### 2. Tabel Aset Gelombang 4B-1

| Nama | Tri count / mesh (`≤3.000`) | Instance count | Light count | Status upload/import | TextureID / Atlas check |
|---|---|---:|---:|---|---|
| **`NMT_Env_GerbangPasar`** (`modelId: 107136201848600`) | `_Struktur`: **`2.830`** · `_Lampion`: **`880`** · `_Papan`: **`24`** (total `3.734`) | `1` (`(0, 1.0, 0)`) | **`1`** `PointLight` (`B=1.15, R=32, Shadows=false`) | **`Approved` & Terpasang** (`ServerStorage.AssetTemplates.Environment`) | `_Struktur`: `77473978203980` · `_Lampion`: `136524915701545` · `_Papan`: `91490666329602` · 0 atlas lama |
| **`NMT_Env_TiangLampuTali`** (`modelId: 86321754587430`) | `_Pole`: **`728`** · `_Kabel`: **`620`** · `_Bohlam`: **`880`** (total `2.228`) | `7` (`Z = -15, -47, -73, -99, -137, -163, -191`) | **`7`** `PointLight` (`1`/span, `B=0.95, R=32, Shadows=false`) | **`Approved` & Terpasang** | `_Pole`: `133220401083343` · `_Kabel`: `89563639126503` · `_Bohlam`: `115862061947739` · 0 atlas lama |
| **`NMT_Env_RukoFasad_01`** (`modelId: 122396452612650`) | Single mesh: **`1.528`** | `25` (`12` barat, `8` timur [skip `GangSamping`], `5` utara) | **`0`** (glow jendela baked) | **`Approved` & Terpasang** | `130040504712189` · 0 atlas lama |
| **`NMT_Env_PohonPasar_01`** (`modelId: 90282037422733`) | `_Pot`: **`610`** · `_Daun`: **`1.120`** (total `1.730`) | `12` (sudut gerbang, belakang `StreetGoal`, lorong, ujung utara) | **`0`** | **`Approved` & Terpasang** | `_Pot`: `101277168551350` · `_Daun`: `130579656476940` · 0 atlas lama |

### 3. Perbandingan Budget Scene (Before vs After) & Kesiapan Lazy-Spawn
- **`PointLight`:** `1` (baseline `CounterLight`) → **`9`** (`+8` lampu hangat `Shadows=false`; `SpotLight=0`, `SurfaceLight=0`).
- **Tambahan `tri` Wave 4B-1:** `3.734 + (7 × 2.228) + (25 × 1.528) + (12 × 1.730)` = **`78.290` tri** (`73` `MeshPart` lingkungan; `53` `CanCollide=false`, `53` `CastShadow=false`, `40` `Part` Box collider presisi hanya pada pilar/tiang/pot/batang).
- **Baseline plot aktif (`12` plot):** base `sate_malam = 145.152`, `wok_api_malam = 134.064`, `kedai_boba = 144.288`; max `sate_malam` + 4 menu + `StreetGoal (10.484)` = **`231.332` tri**. Total estimasi terberat dengan Wave 4B-1 ≈ **`309.622` tri**.
- **Rencana *lazy-spawn* `sate_malam`:** belum diterapkan (sesuai scope). Kandidat hemat `~10.628 × 12 ≈ 127k tri` tetap siap dieksekusi jika hasil FPS fisik Galaxy A16 `< 30 FPS`.

### 4. Root Cause & Fix 2 Polish Minor v182
1. **`OrderBillboard` vs `COUNTER SERAH`:** `PromptVisibilityController` sebelumnya menangkap `BaseOffset = (0,1.35,0)` saat `DescendantAdded` lalu menimpanya tiap `Heartbeat`. Selain fix `WriteOffsetUntil` di `PromptVisibilityController`, `CustomerService` diubah ke **`StudsOffset = Vector3.new(-8.0, 0, 0)`** (kamera-relatif) + `StudsOffsetWorldSpace = Vector3.new(0, 1.35, 0)`. Terbukti di `Mode_JalanJalan_OrderBillboard_Fixed.jpg`: `"Pesanan: Sate Kambing"` bersih `~70 px` di kiri `COUNTER SERAH`.
2. **`Buku Resep TAB 2` & scrollbar:** scrollbar `WARM_CREAM` di atas panel krem tidak terbaca + min-height kartu `50 px` menggeser `TAB 2` keluar lipatan awal `138 px` di Galaxy A16. Diperbaiki dengan scrollbar `#5A4632` `6 px` (`alpha=0.08`, `ScrollBarInset.ScrollBar`, `PaddingRight=8`) dan kartu kompak `Size=(1,0,0,0)` + `AutomaticSize=Y`. Terverifikasi: `sate_malam=8` item (`TAB 2` di `Y=109..125 px ≤ 138 px`), `wok_api_malam=7`, `kedai_boba=7`, `CANVAS=277 px > WIN=138 px`.

### 5. Hasil Verifikasi Otomatis
- `RunUnitTest(nil, 21)` terisolasi (setelah seluruh edit akhir!): **`138 run, 138 passed, 0 failed, 94.090s`**
- `PlotService._RunPoolSelfTest()` = **`true`**
- Audit `3 booth × 12 plot`: **`TOTAL_PROMPTS=204`** (`72/72/60`), `0` duplikat, `0` overlap
- `DataService.IsLoaded before=false after=false` & **`OLD_ATLAS_TEX_HITS=0`**
- `RAY_GATE_CLEAR=true`, `RAY_ROAD_CENTER/LEFT/RIGHT_CLEAR=true`, `COLLIDER_HITS=0`, `FLOAT_ISSUES=0`, `ClientErrors=0`

### 6. Screenshot Bukti (`assets/studio_checks/sesi-30/`)
1. `Spawn_To_GerbangPasar.jpg`
2. `JalanUtama_Lit_GalaxyA16.jpg`
3. `Wave4B1_Atmosphere_45stud.jpg`
4. `Asset_GerbangPasar_Close.jpg`
5. `Asset_TiangLampuTali_Close.jpg`
6. `Asset_RukoFasad_Close.jpg`
7. `Asset_PohonPasar_Close.jpg`
8. `Mode_JalanJalan_OrderBillboard_Fixed.jpg`
9. `Buku_Resep_SateMalam_Tab2_Fixed.jpg`

### 7. Checklist Uji Manual Gabungan (`v182` + `4B-1`, untuk User)
1. **Backup lokal:** segera **File → Save to File As...** untuk mengamankan salinan `v186`.
2. **Klik nyata & lock/unlock kursor Desktop:** uji klik tombol `Tutorial`, `RESEP BARU!`, `Upgrade` (`U`), `Menu` (`M`), `Resep` (`C`), `Helper` (`H`), dan `L` toggle `Masak ↔ Jalan-jalan` + tahan `LeftAlt`; pastikan kursor bebas saat modal terbuka dan kembali terkunci saat semua tertutup.
3. **Scroll `TAB 2` `Buku Resep`:** buka di Galaxy A16/HP fisik & Desktop untuk `sate_malam`, `wok_api_malam`, dan `kedai_boba`; cek `TAB 2 — DAFTAR RESEP MENU` langsung mengintip di lipatan awal, scrollbar `#5A4632` jelas, dan seluruh resep terbuka/terkunci dapat digulir mulus.
4. **Loop 3 booth + suasana malam `4B-1`:** jalan melewati **`Gerbang Pasar`** (pastikan tidak ada invisible wall, `PASAR MALAM` terbaca depan/belakang), susuri **`JalanUtama`** di bawah 7 bentangan **`Tiang Lampu Tali`** (hangat merata tanpa silau/gelap pekat), cek **`Ruko`** & **`Pohon`** (tidak mengganggu antrean/kamera), dan uji masak 1 menu di `sate_malam`, `wok_api_malam` (cek plating tanpa `"Aksi ditolak"`), dan `kedai_boba` (cek `OrderBillboard` terpisah di kiri `COUNTER SERAH`).
5. **Regresi 2 klien (`Server and Clients`):** uji `Helper` (izin masak vs tolak upgrade/menu/layout/prestige/shop + tombol **"Keluarkan Helper"**), `Visit`, `Tip`, `Quest`, dan `Festival`; console 2 klien `0` error.
6. **Ukur FPS nyata Galaxy A16 (`≥30 FPS`):** aktifkan `Performance Stats` saat 1–3 booth aktif & 2 klien. Jika FPS `< 30`, dahulukan *lazy-spawn* `sate_malam` (`~127k` tri) sebelum memulai **Gelombang 4B-2**.


---

## Sesi 31 — Gelombang 4B-2: Master Plaza Festival + 5 Skill Wajib (cloud v189)

> **PERINGATAN BACKUP:** Backup lokal `.rbxl` versi `v186` belum tersedia (`place/NMT_v012.rbxl` bertanggal `12/30/2026 07:45 AM`, pra-Sesi 30). Segera lakukan **File → Save to File As...** manual untuk mengamankan `v189`.

- **Cloud version:** `v186` → **`v189`** (`Saved to Roblox`, `TeamCreate`, mode **Edit**), `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`.
- **5 Skill Wajib (permanen):** `roblox-texture-gen`, `roblox-map`, `roblox-lighting`, `roblox-3d-model`, `roblox-ui` (tercatat permanen di `AGENTS.md`, `guide/LOG.md`, `hasil-agent.md`, `rangkuman-conversation.md`).
- **Master Plaza (`288 × 264` stud, `X=[-144..144], Z=[-264..0]`):** elevasi relatif `0.60/1.00/1.35`, `12` plot huruf L (`8` barat `+X`, `4` belakang-kiri `+Z`), `4` reserve di balik pagar belakang-kiri, `StreetGoal` di `(-44/-34, -188)` menghadap `+Z` (`minDistTo12Plots=48.40`), `4` `MaterialVariant` PBR aktif (0 atlas lama `125391751330213`), `12` tali lampu radial + `10` `PointLight` (`Shadows=0`), `AttractionPads` siap `4B-3`/`4B-4`.
- **8 Aset Blender 4B-2 (`PENDING_UPLOAD`):** `GerbangFestival` (`3.420`), `PosTiket` (`572`), `PapanMenu` (`144`), `PagarKeliling` (`360`/seg), `PohonTengahBesar` (`2.622`), `BangkuMelingkar` (`132`/unit), `MejaMakan` (`248`/unit), `TiangLampuTaman` (`196`/unit) — semua `0/0/0` loose/nm/bnd, siap 1× `Import 3D` manual + `assets/blender/exports/Wave4B2_Install.luau`.
- **2D Signage (`roblox-ui`) & Blueprint:** `NMT_Sign_GerbangFestival` (`71960908462761`), `NMT_Sign_LoketTiket` (`117825074577222`), `NMT_Sign_PapanMenu` (`75418871753450`) tampil live via `SignagePreview4B2` (`Adornee` + `LightInfluence=0`); blueprint non-destruktif `guide/UI_2D_ASSET_PLAN.md` siap untuk sesi khusus **2D UI Refresh**.
- **Catatan bug MCP:** `generate_material` gagal internal (`MaterialGenTool:232: invalid argument #2 to 'assert' (string expected, got table)`) sehingga digunakan **Route C** (sintesis PBR periodic + `upload_image`).
- **Verifikasi:** **`138/138 PASS (92.303s)`**, `PoolSelfTest=true`, `TOTAL_PROMPTS=204` (`0` dup/overlap), `DataService.IsLoaded before=false after=false`, `OLD_ATLAS_TEX_HITS=0`, `VISIBLE_HUD_WIDGET_OVERLAPS=0`, `ClientErrors=0`.
- **Bukti visual:** 7 file di `assets/studio_checks/sesi-31/`.
- **Backlog Terkunci:** **Cutscene Tutorial NPC Mentor** (`TutorialFlow.startBoothIntro`).

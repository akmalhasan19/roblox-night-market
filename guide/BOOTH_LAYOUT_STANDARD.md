# BOOTH LAYOUT STANDARD — Sesi 33.8

Status: **Final — tersimpan di cloud v216 (Sesi 33.8)**  
Target: `Night Market Tycoon` (`placeId 110209085425031`)

## 1. Coordinate contract

- `R` = `plotRight` (sepanjang jalan), `F` = `plotLook` (menuju koridor).
- `WorkCenter = (R=0, F=0)`, sama dengan spawn plot.
- Front fungsional setiap mesh stasiun = lokal `-Z`.
- Semua stasiun non-counter memakai `CFrame.lookAt(stationPos, workCenterPos)`.
- Verifikasi wajib: `dot(stationFront, normalized(WorkCenter-stationPos)) ≥ 0.70`.
- `Counter Serah` adalah satu-satunya stasiun yang sisi sajinya menghadap keluar ke pelanggan.

## 2. Shell standard

- Template: `NMT_Env_LapakAktif_Shell`.
- Ukuran target: **W=16.5 × D=12.5 × H=12.0 stud** (H termasuk underside dek).
- Pusat shell relatif plot: **R=-0.25, F=-0.05**.
- Tepi shell: `R=[-8.5, 8.0]`, `F=[-6.3, 6.2]`.
- Permukaan kerja di `Y=0`; dek berada di `Y=-0.30..0` agar stasiun/spawn tidak terbenam.
- Pintu masuk belakang-kiri: clear width ≥4.5 stud setelah frame/planter.
- Ruang kerja pusat: sekitar `R=[-3.5,3.5]`, `F=[-3.5,3.0]` (**7 × 6.5 stud**) untuk Owner + 2 Helper.
- Shell ≤900 tri; atap/valance/lampion/bohlam/marquee/tiang dekoratif tipis `CanCollide=false`, `CastShadow=false`.

## 3. Station slots

Dimensi `W` = lebar mesh lokal X, `D` = kedalaman mesh lokal Z.

| Slot | Posisi | Orientasi | Catatan |
|---|---|---|---|
| `BACK` | `R=0`, `F=-6.3 + D/2` | `lookAt(WorkCenter)` | Hanya untuk `D≤2.8`; front ≤-3.5 |
| `LEFT` | `R=-(3.5 + D/2)`, `F=0` | `lookAt(WorkCenter)` | Front edge `R=-3.5` |
| `RIGHT` | `R=+(3.5 + D/2)`, `F=0` | `lookAt(WorkCenter)` | Front edge `R=+3.5` |
| `FRONT_LEFT` (opsional slot ke-4) | `R=-6.0`, `F=4.0` | `lookAt(WorkCenter)` | Untuk booth 4-station; prover clearance wajib |
| `BACK_RIGHT` | `R=+6.0`, `F=-4.0` | `lookAt(WorkCenter)` | Alternatif trash di belakang-kanan; footprint tetap dalam shell |
| `TRASH` default | `R=-6.0`, `F=4.0` | `lookAt(WorkCenter)` | Footprint 1.9×1.9 |
| `COUNTER` | `R=3.0`, `F=4.5` | `lookAt(counterPos + plotLook)` | Tetap menghadap pelanggan |

Jika slot ke-4 `FRONT_LEFT` dipakai, tong sampah dipindah ke `BACK_RIGHT (R=6.0,F=-4.0)` dan aksesnya wajib lulus walk test.

## 4. Catalog mapping aktif

| Booth | BACK | LEFT | RIGHT | TRASH |
|---|---|---|---|---|
| `sate_malam` | `grill` | `prep` | `drink` | default |
| `wok_api_malam` | `rack` | `wok` | `sauce` | `BACK_RIGHT` (`R=6,F=-4`) |
| `kedai_boba` | `boba_pot` | `dispenser` | `topping` | default |

> **Pengecualian terukur untuk wok:** trash default `FRONT_LEFT` terlalu dekat dengan `GrillSlot_2` (`minIntra=2,183`). Trash wok dipindah ke `BACK_RIGHT`; setelah perubahan `minIntra=3,60`, semua prompt dan collision audit lulus.

### Template jenis lapak #4

```text
BACK    = <station dengan D≤2.8>
LEFT    = <station>
RIGHT   = <station>
FRONT_LEFT = <station ke-4, opsional>
TRASH   = default, atau BACK_RIGHT jika FRONT_LEFT dipakai
COUNTER = tetap
```

### Template jenis lapak #5

```text
BACK    = <station dengan D≤2.8>
LEFT    = <station>
RIGHT   = <station>
FRONT_LEFT = <station ke-4, opsional>
TRASH   = default, atau BACK_RIGHT jika FRONT_LEFT dipakai
COUNTER = tetap
```

### Template jenis lapak #6

```text
BACK    = <station dengan D≤2.8>
LEFT    = <station>
RIGHT   = <station>
FRONT_LEFT = <station ke-4, opsional>
TRASH   = default, atau BACK_RIGHT jika FRONT_LEFT dipakai
COUNTER = tetap
```

## 5. Plot dan koridor

- Plot kiri `01..06`: `X=-15.518` (Z `-24, -50, -76, -118, -144, -170`); plot kanan `07..12`: `X=+15.518` (Z `-24, -50, -76, -102, -128, -170`).
- Pivot shell: `Rangka |X|=15.550`, `Kanopi |X|=15.568`; pivot Z kanopi kiri `-24.25`, kanan `-23.75` (warisan v211, drift relatif `0`).
- Tepi dalam dek shell: `|X|−6.05 = 9.500` pada seluruh 12 plot — sejajar tepat dengan muka dalam plinth/pilar Gapura (`|X|=9.500`).
- `NMT_Greybox_SpawnLocation`: `(-15.518, 1.400, -24.000)` agar `spawnLocalXZ` tetap zero.
- `NMT_Greybox_Plot01_Counter`: `(-11.018, 2.850, -21.000)`, menghadap `+X`, ukuran `(8, 3, 3)`; kini `Transparency=1`, `CanCollide=false`, `CastShadow=false` (kotak krem polos dihapus dari pandangan; diganti `CounterLightAnchor` + `NMT_Greybox_Plot01_CounterLight` PointLight `B=1.2, R=22, Shadows=false`).
- `Pending4B2Anchors` & `NMT_Env_TiangLampuTaman_01/_02` mengikuti `X=∓15.518`; 3 planter `X=-25.118`; 9 pohon dekat dan 10 part `TurnSigns` ikut bergeser.
- Counter lain diturunkan dari anchor dengan offset `R=3.0`, `F=4.5`.
- Hasil target: bibir counter kiri/kanan **19.036 stud**, celah dek **19.00 stud** (bukaan Gapura bersih ±9.50 tiap sisi).

## 6. Queue contract

- Hanya **slot 1** yang menjorok ke koridor.
- Slot 2–6 menyusuri jalan ke arah **`-counterRight`**, spacing 2.8 stud.
- Slot 2–6 tetap di dalam dek plot sendiri; tidak boleh masuk dek plot asing.
- Target slot 1 lawan: jarak X 13.4 stud; clear antara body NPC 1.8 stud sekitar 11.6 stud.
- `Config.CUSTOMER_MAX_QUEUE` tetap 3; jumlah slot tetap 6 per plot (72 slot total).

## 7. Marquee dan sinkronisasi

- Shell baru memakai nama `Kanopi_01..12`.
- Pertahankan suffix `_Atap`, `_Valance`, `_Papan` dan child `SignGui_Front.Graphic` agar sinkron `CookingService.SetupPlot` tetap bekerja.
- Texture/sign yang dipakai tetap dari `themeMap` yang sudah ada; tidak ada perubahan ekonomi/katalog.
- Kanopi lama diarsipkan, bukan dihapus permanen.

## 8. Verification gate

- `RunUnitTest(nil,21)` = 138/138 PASS; pool self-test true.
- `TOTAL_PROMPTS=204` (`72/72/60`), `dupKeys=0`, tanpa overlap hitbox.
- Semua stasiun non-counter `dot≥0.70`; counter menghadap keluar.
- 72 queue slot: tidak ada slot di dek plot asing atau tabrakan antrean lawan.
- Uji R15 yang berhasil: navigasi utama dalam segmen, masuk/jangkau prompt ketiga booth, cooking sequence, FPV Mode Masak (bukti kamera eksplisit), belokan, dan rute SW.
- Uji pathfinding penuh **3 avatar R15 nyata** (Sesi 33.8): semua rute `Success`, `0 stuck`, melewati bukaan Gapura `|X|≤6.8` — jalan→area kerja `Plot_01` (15 wp, 7.2 s), jalan→courtyard SW (32 wp, 10.5 s), courtyard SW→jalan (34 wp, 12.1 s). **Gate 3 R15 ditandai LULUS.**
- Bukti visual Sesi 33.7 di `assets/studio_checks/sesi-33-7/`; bukti Sesi 33.8 (8 JPEG) di `assets/studio_checks/sesi-33-8/`.

## 9. Hasil final Sesi 33.7 (cloud v211)

- `RunUnitTest(nil,21)` terisolasi: **138/138 PASS**; `PlotService._RunPoolSelfTest()=true`.
- `TOTAL_PROMPTS=204` (`72/72/60`), `dupKeys=0`, overlap hitbox `0`.
- Dot stasiun non-counter: `1,000` pada part dan minimum mesh `0,989`; counter menghadap keluar `dot=1`.
- 72 queue slot: jarak minimum ke dek asing `3,000`, slot 2–6 di dalam dek sendiri, clearance lawan `11,606`.
- 12 shell + 12 marquee: `maxXZDrift=0`, orientasi `dot=1`, gambar marquee cocok dengan texture papan.
- Edit final: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, runtime leftovers `0`, `nonAnc=0`, `OLD_ATLAS=0`, `PointLight=17`, `Shadows=0`, `SpotLight=0`, `SurfaceLight=0`, `Seats=80 active / 48 gondola disabled`.
- Uji R15: jalan utama sampai `Z=-179,58`; masuk ketiga booth dan seluruh prompt berhasil; sate/wok/boba cooking sequence berhasil; belokan kiri/kanan dan rute SW berhasil dengan waypoint memutar. Audit body collision 3 proxy R15 di WorkCenter: `0` overlap; pathfinding penuh tiga avatar belum diselesaikan.
- Bukti FPV memakai posisi kamera eksplisit `(-14,5.5,-24)` dengan HUD `Mode: Masak`; viewport Studio adalah free camera, bukan kamera pemain penuh. Tujuh JPEG bukti tervalidasi di `assets/studio_checks/sesi-33-7/`.

Koordinat final plot: kiri `X=-14` pada `Z=-24,-50,-76,-118,-144,-170`; kanan `X=+14` pada `Z=-24,-50,-76,-102,-128,-170`.

## 10. Hasil final Sesi 33.8 (cloud v216)

- Edit final bersih: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, runtime leftovers `0`, `nonAnc=0`, `OLD_ATLAS=0`, `PointLight=17` (semua `Shadows=false`, `maxBrightness=1.20`, `maxPointRange=80`), `seats=80 active / 48 gondola disabled`.
- `RunUnitTest(nil,21)` terisolasi: **138/138 PASS**; `PlotService._RunPoolSelfTest()=true` (19 cek, 0 gagal).
- `TOTAL_PROMPTS=204` (`72/72/60`), `dupKeysWithinStation=0`; prompt sate 6, wok 6, boba 5.
- Dot stasiun non-counter `1.000` semua (min mesh `0.989`); counter keluar `1.000`. `minIntra` AABB terotasi: sate `0.483`, wok `0.583`, boba `0.583`; dengan counter `1.000/0.900/0.900`; overlap `0`.
- Geometri: `shellBadCollision=0`; bbox shell `X[-21.632,-9.468] Y[1.05,13.05] Z[-32.45,-16.05]`; tepi dalam dek `|X|=9.500` = muka dalam Gapura; celah koridor `19.00` stud; bibir counter `19.036` stud; Gapura→pad terdekat `40.02`; plot→pad min `6.33`; `badCol=0`, `neon=0`, `tiny=0`.
- Riser: `Riser_2,4,6,9,11,13` (kiri) dan `Riser_16,18,20,22,24,27` (kanan) dipotong ke `Size.Y=2.22` (`Y=14.69`, `13.58..15.80`); 88 kabel + 36 bohlam dibangun ulang (`near-miss=0`). 14 riser non-plot di luar dek shell dibiarkan (di tepi slab/lekuk).
- Pathfinding 3 R15 nyata: 3/3 `Success`, `0 stuck`, lewat bukaan Gapura `|X|≤6.8`.
- Mesh: Workspace `395` MeshPart / `57` MeshId unik (identik v211). Recount independen `EditableMesh` = `115.204` tri (basis berbeda dari angka ledger historis `345.888`; tidak ada mesh ditambah/dihapus).
- Cloud `v211 → v216`. Backup lokal `.rbxl` v211 tidak tersedia; mitigasi di place: `ServerStorage/S33_8_Backup/Snapshot_v211` + `Rollback_v211.Run()`.
- Bukti visual (8 JPEG) di `assets/studio_checks/sesi-33-8/`: `Gapura_Alignment_Check_Right_S338.jpg`, `Entrance_Aligned_Street_S338.jpg`, `Aerial_TopDown_Aligned_S338.jpg`, `Plot01_SateMalam_Front_Fixed_S338.jpg`, `Inside_SateMalam_Clean_S338.jpg`, `Inside_WokApiMalam_Clean_S338.jpg`, `Inside_KedaiBoba_Clean_S338.jpg`, `FPV_ModeMasak_Clean_S338.jpg`. Capture interior diambil saat Play terisolasi (`Bootstrap.Disabled=true` sementara, tidak disimpan) sehingga HUD menampilkan `Lapak belum aktif`.

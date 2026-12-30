**Sesi 33.6 selesai & tersimpan ke cloud!**
- **Target place:** `Night Market Tycoon` (`placeId: 110209085425031`, `studio_id: 1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`).
- **Cloud version:** `v202` → **`v205`** (`Saved to Roblox`, `TeamCreate`, `notesSaved=true`, mode **Edit**).
- **Peringatan Backup Lokal:** Belum ada `.rbxl` lokal untuk `v202`/`v205` (terbaru `place/NMT_v013.rbxl` pra-`v194`). Segera lakukan **File → Save to File As...** manual di Studio.
- **State akhir bersih:** `Bootstrap.Disabled = false`, `UnitTestRunner.Disabled = true`, `leftovers = false`, `nonAnc = 0`, `badCol = 0`, `OLD_ATLAS = 0`, `0 PENDING_UPLOAD`.

---

## 1. Perbandingan Before vs After (`v202` → `v205`)

| Metrik | Before (`v202`) | After (`v205`) |
|---|---|---|
| Lapak bazar sudut SW (non-plot pemain) | Kosong / gelap | **`5` lapak berbentuk `L`** (`3` lengan barat + `2` lengan selatan) |
| `PlanterBox` belakang `Plot_01..03` | Tidak ada (polos) | **`3` planter kayu olive** (`X=-34.6`, `0` ganggu prompt/FPV) |
| `MejaMakan` di sudut SW | `4` tersebar | **`5` tertata rapi** tepat di depan lapak `L` (`+MejaMakan_09`) |
| `Seat` aktif / gondola disabled | `76 / 48` | **`80 / 48`** |
| `PointLight` / `SpotLight` / `SurfaceLight` | `14 / 0 / 0` (`Shadows=0`) | **`17 / 0 / 0` (`Shadows=0`)** (`+3` SW, `PL_MejaGarden` ditala `B=0.72`) |
| Lampu tali sudut SW | Minim | **`38` kabel, `42` bohlam, `8` riser** (`Y=13.5..14.3`, `0` halangi marquee) |
| Tekstur `SemakOrganik_Daun` | Hijau terang | **Olive malam tenang** (`89367943903894`, `34` unit + template) |
| Total `tri` Scene (mesh) | `339.070` tri | **`345.888` tri (`+6.818` / `+2,0%`)** (`+~1.392` primitif lampu tali) |

---

## 2. Tabel Final Lapak Bazar `L` (`Workspace.Environment.LapakBazarSW.Stalls`)
Template bersama: `NMT_Env_LapakBazar` (`Asset ID: 99608023743457`, `isPackage: true`, **`1.188` tri/lapak**, `14.2 × 11.73 × 10.16`).

| ID | Nama Marquee | Posisi `(X, Y, Z)` | Arah Hadap | Stripe Texture | Marquee `LightInfluence=0` | Tri |
|---|---|---|---|---|---|---:|
| `W1` | **`MARTABAK MANIS`** | `(-90.40, 1.00, -28.00)` | `+X` (`yaw -90°`) | Merah-Krem `113380903866646` | `79282613898290` | `1.188` |
| `W2` | **`KERAK TELOR`** | `(-90.40, 1.00, -43.20)` | `+X` (`yaw -90°`) | Kuning-Krem `72511961738810` | `82432593986666` | `1.188` |
| `W3` | **`BAKSO MALAM`** | `(-90.40, 1.00, -58.40)` | `+X` (`yaw -90°`) | Biru-Krem `112283253039755` | `121728889157506` | `1.188` |
| `S1` | **`WEDANG RONDE`** | `(-75.50, 1.00, -13.75)` | `-Z` (`yaw 0°`) | Oranye-Krem `74962500650240` | `135734381200502` | `1.188` |
| `S2` | **`ES TELER`** | `(-60.30, 1.00, -13.75)` | `-Z` (`yaw 0°`) | Hijau-Krem `89761602689049` | `109165267744374` | `1.188` |

Planter belakang `Plot_01..03`: `NMT_Env_PlanterBox` (`Asset ID: 74261660518717`, `isPackage: true`, `210` tri/unit) di `(-34.6, 1.00, -29.5 / -49.0 / -76.0)`.

## 3. Area Duduk di Depan Lapak `L` (`Seat` Aktif Total: `80 / 48`)
- `NMT_Env_MejaMakan_01`: `(-71.0, 1.00, -32.0)`, `yaw +12°` (`4` Seat)
- `NMT_Env_MejaMakan_02`: `(-71.5, 1.00, -49.5)`, `yaw -14°` (`4` Seat)
- `NMT_Env_MejaMakan_03`: `(-56.0, 1.00, -33.0)`, `yaw -9°` (`4` Seat)
- `NMT_Env_MejaMakan_04`: `(-56.5, 1.00, -50.0)`, `yaw +17°` (`4` Seat)
- `NMT_Env_MejaMakan_09` *(baru)*: `(-68.5, 1.00, -64.0)`, `yaw +7°` (`4` Seat)
- Clearance terukur: `overlaps = []`, `stallToPad min = 8.28`, `mejaToStall min = 9.55`, `mejaToMeja min = 6.89`, `mejaToPad min = 6.31`.

---

## 4. Audit `FAIL` pada `plaza_plan_s335.png`
- Seluruh cek fisik/kolisi `S335` sebenarnya **PASS** (`P1`, `P2`, `P2b`, `P3`, `P4`, `P5 59.3%`, `P6`, `P7`, `P10`).
- **`FAIL`** berasal dari **2 aturan spec JSON**: `P11 Empty space` (`81% > 22%` karena `Road_Asphalt`/`Curb_Front` selebar `680` stud) dan `P16 Enclosure` (`volume.bounds` Z-min `-272` vs `Barrier_North -268`, plus jalan luar bounds).
- **Garis tipis horizontal di `Z ≈ -170`:** bug clipping di `roblox-map/scripts/plan.py:153` saat panel `ELEVATION` menggambar batas `y=0` untuk jalan `680` stud meluber ke panel `TOP-DOWN`. **Bukan bug kolisi/lantai di `Workspace`** (`strip_near_z170 = []`; hilang di `plaza_plan_s336.png`).

---

## 5. Verifikasi Otomatis, Uji Fisik R15 & Bukti Visual
- **`RunUnitTest(nil, 21)` terisolasi:** **`138/138 PASS`** (`0 failed`, `92s`, `0` asersi diubah).
- **`PlotService._RunPoolSelfTest()`:** **`true`** · **`TOTAL_PROMPTS = 204`** (`72/72/60`, `dupKeys = 0`, `Kanopi_01..12 maxXZDrift = 0.0000`).
- **Isolasi data:** `DataService.IsLoaded before=false after=false`, `ClientErrors = 0`. *(Play normal memuat `JRCRunning12` & `OfflineService` otomatis menambah `+636` `23149→23785`; nol edit saldo manual.)*
- **`SW_L_COURT_WALK_TEST` R15:** **`ok = true`** (`gerbang → belokan kiri → koridor SW → courtyard → W3/W2/W1/S1/S2`, `errXZ ≤ 2.21`).
- **`SIT_TEST` R15 (3/3 PASS):** `MejaMakan_01`, `MejaMakan_02`, `MejaMakan_09` (`seated=true, facingDot=0.86, stood=true, moved=4.14, notStuck=true`).
- **Bukti visual (`assets/studio_checks/sesi-33-6/`):**
  - `Aerial_TopDown_SW_L_Stalls.jpg`
  - `SW_L_Stalls_Overview_From_GateSide.jpg`
  - `SW_L_Stalls_EyeLevel_Seating.jpg`
  - `Walk_From_LeftTurn_To_SW_Court.jpg`
  - `SW_BackOfPlot1to3_Check.jpg`
  - `SW_L_GalaxyA16_Mobile.jpg`
  - `plaza_plan_s336.png`

---

## 6. Kepatuhan 5 Skill Wajib
| Skill | Status | Catatan |
|---|---|---|
| `roblox-3d-model` | **PASS** | `NMT_Env_LapakBazar` (`1.188` tri) & `NMT_Env_PlanterBox` (`210` tri), Blender 5.3.1, `0/0/0` manifold, `contentType: "model/fbx"`, `0 PENDING_UPLOAD` |
| `roblox-map` | **PASS** | Layout `L` presisi, koridor bebas, `overlaps=[]`, `plaza_plan_s336.png` (fix `P16 PASS`, garis overflow hilang) |
| `roblox-texture-gen` | **PASS** | Route C `upload_image`: stripe Oranye/Hijau + `SemakOrganik_Daun_Muted` (`34` unit), `OLD_ATLAS = 0` |
| `roblox-lighting` | **PASS** | `+3 PointLight` (`17` total, `Shadows=0`), lampu tali tinggi `Y=13.5..14.3` |
| `roblox-ui` | **PASS** | `5` marquee `Fredoka-Bold` `1024×256` `LightInfluence=0` tajam |

**Siap lanjut ke Sesi 34 (Gelombang `4B-4`: `Komedi Putar`, `Kora-Kora`, `BOM-BOM CAR`, `3 Tenda Permainan` + interaksi wahana `Bianglala` & `Panggung`)!**

---

## Sesi 33.7 — Compact Active Booth Shell & Narrow Main Street (cloud v211)

| Metrik | Before (`v205`) | After (`v211`) |
|---|---|---|
| Shell lapak aktif | Kanopi lama tinggi/luas | **`NMT_Env_LapakAktif_Shell` 16,5×12,5×12,0, 660 tri** (`Asset ID 93442780250042`) |
| Plot kiri/kanan | `X=±25` | **`X=±14`** (kiri `-14`, kanan `+14`) |
| Bibir counter kiri↔kanan | `38` stud | **`16` stud** |
| Celah dek | `34` stud | **`12` stud** |
| Queue | 3 slot depan ke koridor | **Hanya slot 1 ke koridor; slot 2–6 di dek sendiri** |
| Orientasi stasiun | Beberapa menghadap keluar | **Semua non-counter `dot=1`; mesh minimum `0,989`; counter keluar `dot=1`** |
| Trash wok | `FRONT_LEFT`, `minIntra=2,183` | **`BACK_RIGHT`, `minIntra=3,60`** |
| Shell/marquee | — | **12/12 sinkron, `maxXZDrift=0`** |
| `TOTAL_PROMPTS` | `204` | **`204` (`72/72/60`, `dupKeys=0`, overlap `0`)** |
| `TOTAL_TRIS` mesh | `345.888` | **`345.888` (delta `0`)** |
| `PointLight` / `Shadows` | `17 / 0` | **`17 / 0`** (`SpotLight=0`, `SurfaceLight=0`) |
| `Seat` | `80 / 48` | **`80 active / 48 gondola disabled`** |

### Verifikasi & bukti
- `RunUnitTest(nil,21)` terisolasi: **138/138 PASS**; `PoolSelfTest=true`.
- 72 queue slot: jarak minimum ke dek asing `3,000`; clearance lawan `11,606`; slot 2–6 tidak keluar dek sendiri.
- Uji R15: jalan utama sampai `Z=-179,58`; masuk ketiga booth dan seluruh prompt berhasil; cooking sequence sate/wok/boba lulus; belokan kiri/kanan dan rute SW berhasil dengan waypoint memutar.
- Edit final bersih: runtime `0`, `nonAnc=0`, `OLD_ATLAS=0`, `shell badCol=0`, `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`.
- Cloud **v211** tersimpan (`Saved to Roblox`, `TeamCreate`, Edit); normalisasi shell dan drift pasca-save diverifikasi.
- **7 JPEG bukti** di `assets/studio_checks/sesi-33-7/` tervalidasi. Catatan: warning TexturePack/DNS dari asset/network tetap ada; tidak ada error script klien pada run baru. Audit 3 R15 memakai proxy untuk body collision; pathfinding penuh tiga avatar tidak diklaim. Bukti FPV memakai kamera eksplisit dengan HUD `Mode: Masak`, bukan kamera pemain penuh.

---

## Sesi 33.8 — Fix Riser, Counter Plot_01, Alignment Gapura & Tuning Lighting (cloud v216)

| Metrik | Before (`v211`) | After (`v216`) |
|---|---|---|
| Riser di dalam dek lapak | 12 tiang penuh menembus dek | **12 riser dipotong `Size.Y=2.22` (`top 15.80`), 0 tiang tembus** |
| Kotak krem di `Plot_01` | `NMT_Greybox_Plot01_Counter` kelihatan & solid | **`Transparency=1, CanCollide=false, CastShadow=false`** + lampu `CounterLight B=1.2 R=22` |
| Plot kiri/kanan | `X=∓14` | **`X=∓15.518`** (`ΔX=1.518` keluar; `Rangka |X|=15.550`, `Kanopi |X|=15.568`) |
| Tepi dalam dek shell | `|X|=8.0` | **`|X|=9.500` = muka dalam plinth/pilar Gapura** |
| Celah dek kiri↔kanan | 12 stud | **19.00 stud** |
| Bibir counter kiri↔kanan | 16 stud | **19.036 stud** |
| Counter Plot_01 pos | `(-9.5, 2.85, -21)` | **`(-11.018, 2.85, -21)`, `lookAt +X`, size `(8,3,3)`** |
| SpawnLocation | `(-14, 1.4, -24)` | **`(-15.518, 1.4, -24)`** |
| Lighting | `B1.0 E0.0 CT20.0 Bloom 0.30/24/1.50 Atm 0.300/0.500/0.050` | **`B1.10 E0.30 CT20.50 Bloom 0.16/12/1.75 Atm 0.200/0.500/0.030`** |
| PointLight | 17 / 0 shadow, beberapa terlalu terang | **17 / 0 shadow, maxB=1.20, maxR=80** (6 lampu ditala) |
| `TOTAL_PROMPTS` | 204 (72/72/60) | **204 (72/72/60), dupKeys=0** |
| Dot stasiun non-counter | ≥0.70 | **1.000 part, min mesh 0.989; counter keluar 1.000** |
| `minIntra` (AABB terotasi) | — | **sate 0.483 / wok 0.583 / boba 0.583; 0 overlap** |
| Pathfinding 3 R15 | belum selesai | **3/3 Success, 0 stuck, lewat Gapura `|X|≤6.8`** |
| Mesh instance | Workspace 395 MeshPart / 57 MeshId | **identik (395 / 57)**; recount EditableMesh `115.204` tri (basis beda dari ledger `345.888`) |
| `Seat` | 80 / 48 | **80 active / 48 gondola disabled** |
| Cloud | v211 | **v216** (`Saved to Roblox`, `TeamCreate`, Edit) |

### Verifikasi & bukti
- `RunUnitTest(nil,21)` terisolasi: **138/138 PASS** (93.2 s); `PlotService._RunPoolSelfTest()=true` (19 cek, 0 gagal).
- Audit geometri: `shellBadCollision=0`, `badCol=0`, `neon=0`, `tiny=0`, `nonAnc=0`, `OLD_ATLAS=0`; bbox shell `X[-21.632,-9.468] Y[1.05,13.05] Z[-32.45,-16.05]`; Gapura→pad terdekat `40.02`; plot→pad min `6.33`; koridor `19.00` stud.
- Prefix lampu tali: `Bulb=268`, `Cable=296`, `Riser=36` (12 dipotong dalam plot, 14 non-plot di luar dek dibiarkan); 88 kabel + 36 bohlam dibangun ulang (`near-miss=0`).
- Edit final bersih: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, runtime leftovers `0`, placeholder player tanpa Character.
- **8 JPEG bukti** di `assets/studio_checks/sesi-33-8/`: `Gapura_Alignment_Check_Right_S338.jpg`, `Entrance_Aligned_Street_S338.jpg`, `Aerial_TopDown_Aligned_S338.jpg`, `Plot01_SateMalam_Front_Fixed_S338.jpg`, `Inside_SateMalam_Clean_S338.jpg`, `Inside_WokApiMalam_Clean_S338.jpg`, `Inside_KedaiBoba_Clean_S338.jpg`, `FPV_ModeMasak_Clean_S338.jpg`.
- **Catatan transparan:** backup `.rbxl` lokal v211 tidak tersedia; mitigasi di place = `ServerStorage/S33_8_Backup/Snapshot_v211` + `Rollback_v211.Run()`. Capture interior diambil pada Play terisolasi (`Bootstrap.Disabled=true` sementara, tidak disimpan) sehingga HUD menampilkan `Lapak belum aktif` — murni bukti geometri, data tidak dimuat/disimpan. Tidak ada recount formal ClientErrors; tidak ada error script yang terlihat di console (log terpotong di awal).


---

## Sesi 34 — Audit 4B-4, Interaksi Bianglala & Panggung, Fix Client Error `math.rad` (cloud v219)

- **Target place:** `Night Market Tycoon` (`placeId: 110209085425031`, `studio_id: 542f3c4d-add0-4eb5-8656-407528c7c58e`, `universeId: 10795341011`).
- **Cloud version:** `v216` → **`v219`** (`Saved to Roblox`, `TeamCreate`, `notesSaved=true`, `notesTruncated=true`, mode **Edit**).
- **Backup lokal & internal:** Tidak ada file `.rbxl` lokal untuk `v216` (terbaru `place/NMT_v013.rbxl` `420.637` B & `backups/NightMarketTycoon_v156_pre_sesi26.rbxl` `319.768` B). Mitigasi: dibuat **`ServerStorage/S34_Backup`** (`Snapshot_v216` `4.379` B, `Rollback_v216`, backup `Bootstrap_v216`, `AttractionFXController_v216`, `PromptVisibilityController_v216`). **`S33_8_Backup/Snapshot_v211` tidak disentuh.**
- **Status Gelombang 4B-4:** **BERHENTI sesuai instruksi di TAHAP 1** karena ke-4 aset 3D (`Komedi Putar`, `Kora-Kora`, `BOM-BOM CAR`, `3 Tenda Permainan`) **belum ada** di `assets/blender/exports`, `assets/blender`, `ServerStorage.AssetTemplates`, `ROBLOX_API_KEY` (`False`), `guide/LOG.md`, maupun inventory Creator akun `JRCRunning12` (`164191905`). Tidak dibuat placeholder kubus polos.

### Before vs After (`v216` → `v219`)

| Metrik | Before (`v216`) | After (`v219`) |
|---|---|---|
| Cloud version | `v216` | **`v219`** |
| `TOTAL_PROMPTS` inti lapak | `204` (`72/72/60`, `dupKeys=0`) | **`204` (`72/72/60`, `dupKeys=0`)** |
| Prompt wahana/panggung (terpisah, runtime) | `0` | **`3`** (`Bianglala_Board [E, 11]`, `Panggung_Lights [E, 7]`, `Panggung_Perform [F, 7]`, `overlap=0`, `keyDup=0`, `PROMPTS_IN_EDIT=0`) |
| Interaksi Bianglala (`48` Seat gondola) | Visual klien saja (`Disabled=true`) | **Aktif server-authoritative (`AttractionService`)** + sinkron `GetServerTimeNow`, zero-fight (`NMT_HasRider`), naik/duduk/naik 75,85 stud/turun aman di peron (`distToPlat=0.20`, `Seat.Disabled=true` setelah turun, `maxLinVel=0.00`) |
| Interaksi Panggung | Ayunan sorot statis | **Mode lampu (`Santai`/`Meriah`/`Sorot Emas`) + `Tampil` emote & burst kilau ringan** (`0` SpotLight, `0` shadow, patuh `ReducedFlash`) |
| Client script errors (`LogService`) | `57`× `PromptVisibilityController:290` (`math.radians` nil) | **`0` script errors** (fix `math.radians` → `math.rad`; `2` warning/error `TexturePack` aset eksternal tetap) |
| `PointLight` / `SpotLight` / `SurfaceLight` / `Shadows` | `17 / 0 / 0 / 0` (Edit) | **`17 / 0 / 0 / 0` (Edit)** (`20 / 0 / 0 / 0` saat Play normal +3 lampu lapak `Plot_01`) |
| `nonAnc` / `OLD_ATLAS` / `badCol` | `0 / 0 / 0` | **`0 / 0 / 0`** |
| `Seat` (Edit) | `80 active / 48 gondola disabled` | **`80 active / 48 gondola disabled`** |
| `TOTAL_TRIS` kanonik (instance sum EditableMesh) | `115.204` (`395` MP / `57` MeshId) | **`115.204` (`delta = 0`)** (`279.842` verts, `fails=0`) |
| Tepi dalam dek lapak `|X|` | `9.500` | **`9.500` (`maxEdgeErr=0.0000`)** |
| `Bootstrap.Disabled` / `UnitTestRunner.Disabled` | `false / true` | **`false / true`** |

### Ringkasan TAHAP 0 (Audit & Polish Minor)
- **Koordinat 4 pad kuning `4B-4` (`topY = 1.080`):**
  - `Pad_BomBomCar` (`+X` depan): center `(72.000, 1.058, -38.000)`, surface `44.000 × 0.080 × 34.000` (outer `44.450 × 34.450`, `X[49.775..94.225] Z[-55.225..-20.775]`)
  - `Pad_KoraKora` (`+X` tengah): center `(72.000, 1.058, -92.000)`, surface `36.000 × 0.080 × 48.000` (outer `36.450 × 48.450`, `X[53.775..90.225] Z[-116.225..-67.775]`)
  - `Pad_KomediPutar` (`+X` belakang, lingkaran): center `(72.000, 1.058, -148.000)`, cylinder `Ø 44.000` (border outer `Ø ~44.85`)
  - `Pad_TendaPermainan` (`-X` barat): center `(-72.000, 1.058, -110.000)`, surface `36.000 × 0.080 × 72.000` (outer `36.450 × 72.450`, `X[-90.225..-53.775] Z[-146.225..-73.775]`)
- **Meja piknik `NMT_Env_MejaMakan_08`:** `(54.000, 2.649, -12.000)` — gap ke `Pad_BomBomCar` `dz = 5.575 ≥ 3.5` stud → **tidak perlu digeser**.
- **Lampu jalan klasik `NMT_Env_TiangLampuTaman_01/02`:** `(∓15.518, 1.000, -10.000)` — duduk di lantai bata `Plaza_Paving_Main` (`5.240` stud selatan dari dek kayu `Plot_01/07` di `Z=-16.0`), tidak menghalangi koridor/antrean → **tidak perlu digeser**.
- **`Plot_02..12` kotak krem tersembunyi:** **nihil** (hanya `Plot_01` memiliki `NMT_Greybox_Plot01_Counter` transparan/non-kolisi).
- **Marquee default `Plot_07`:** seluruh `Kanopi_01..12` memakai default `SATE MALAM` (`135247892420762`) di Edit karena `CookingService.SetupPlot` menukar tekstur stripe & marquee secara dinamis saat runtime sesuai `ActiveBoothId` pemain (disarankan dibedakan hanya jika ingin variasi visual saat slot kosong).

### Aset 4B-4 yang Kurang (Target Ekspor & Budget `AGENTS.md`)
| Aset | Target File (di `assets/blender/exports/`) | Pad Tujuan | Ukuran Target (stud, inset aman) | Budget Tri (`AGENTS.md`) |
|---|---|---|---|---|
| Komedi Putar | `NMT_Env_KomediPutar.fbx` *(modular `_Base/_Canopy/_Deck`)* | `Pad_KomediPutar` (`Ø44`) | `Ø 34–38`, tinggi `22–28`, pintu barat (`-X`) | `≤ 5.000`/mesh (total `4.500–9.000`) |
| Kora-Kora | `NMT_Env_KoraKora.fbx` *(modular `_Base/_AFrame/_Ship`)* | `Pad_KoraKora` (`36×48`) | `26 × 40`, tinggi `24–30`, ayun sumbu `Z`, pintu barat (`-X`) | `≤ 5.000`/mesh (total `4.000–8.500`) |
| BOM-BOM CAR | `NMT_Env_BomBomCar.fbx` *(arena `_Arena` + `_Car`)* | `Pad_BomBomCar` (`44×34`) | arena `36 × 26`, tinggi `14–16`, pintu barat (`-X`) | arena `≤ 5.000`; mobil `200–1.500`/unit |
| 3 Tenda Permainan | `NMT_Env_TendaPermainan_*.fbx` *(3 varian / 1 template + 3 signage)* | `Pad_TendaPermainan` (`36×72`) | `18–20 × 18–20` / tenda, kedalaman `≤24`, tinggi `11–13`, hadap `+X` | `≤ 3.000`/tenda |

*(ID aset baru yang digunakan pada Sesi 34: **nihil** — menunggu file `.fbx` / upload `4B-4`.)*

### Verifikasi Otomatis, Pathfinding R15 & Bukti Visual (`assets/studio_checks/sesi-34/`)
- **`RunUnitTest(nil, 21)` terisolasi:** **`138/138 PASS`** (`failed=0`, `91.9s`), **`PlotService._RunPoolSelfTest() = true`**, `DataLoaded false→false`.
- **Pathfinding R15 nyata (6/6 `Success`, `AgentRadius=2.0, AgentHeight=5.4, AgentCanJump=true`):**
  - `Gapura → WestTendaCourt`: `wp=36 stuck=0 13.2s distXZ=0.90`
  - `Gapura → EastBomBomFront`: `wp=21 stuck=0 6.4s distXZ=0.92`
  - `Gapura → EastKoraFront`: `wp=32 stuck=0 11.1s distXZ=0.94`
  - `Gapura → EastKomediFront`: `wp=45 stuck=0 13.8s distXZ=0.87`
  - `Gapura → PanggungFront`: `wp=54 stuck=0 22.3s distXZ=0.99`
  - `Gapura → BianglalaStairs`: `wp=66 stuck=1 36.2s distXZ=0.95` *(1 retry kecil di bibir tangga `Bianglala_Step_6` `(58.8, 5.1, -213.2)` lalu pulih)*
- **6 JPEG bukti (semua pada Play normal `Bootstrap.Disabled=false`):** `Aerial_FullMap_4B4_S34.jpg` (`205.026` B), `EastZone_Rides_S34.jpg` (`272.459` B), `WestZone_GameTents_S34.jpg` (`300.191` B), `Entrance_View_With_4B4_S34.jpg` (`400.449` B), `Bianglala_Stage_Interaction_S34.jpg` (`434.355` B), `FPV_ModeMasak_Verify_S34.jpg` (`405.105` B).
- **Post-save verification (`v219`):** `AttractionService=true`, `BootstrapWired=true`, `AfxServerTime=true`, `PvcMathRad=true`, `S211=true`, `S216=true`. `PackageLink` (`Bianglala_Base`, `Gondola_01..12`, `NMT_Env_Panggung_01`) aman karena seluruh prompt & anchor tampil dibuat saat runtime.

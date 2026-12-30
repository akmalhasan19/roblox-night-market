## Blok Ringkasan Sesi 27 — siap salin ke rangkuman-conversation.md

Sesi 27 (Opsi A) — Night Market Tycoon (placeId 110209085425031, studio_id a538cdf0-ce5b-4bdb-984e-1b9338fa9909), 30 Des 2026.

- Baseline cloud v161 → **cloud version 166** (save_place mode Edit; `Saved`, `TeamCreate`, `notesSaved=true`, `notesTruncated=true`).
- **Backup:** backup lokal v161 **tidak ada** (hanya `backups/NightMarketTycoon_v156_pre_sesi26.rbxl`); akses baca cloud tidak tersedia → user sebaiknya **File → Save to File As** manual.
- **Tahap 0:** root cause `NMT_BobaToppingStatusGui` Z=-68.4 (Plot_03 `right=(0,0,-1)`, topping `RightOffset 5.6` → Z -65.6, offset lama z -3.2 → Z -68.4); `NMT_WokApiMalam_Sauce` bbox `4.200×2.986×2.800` (ymax 2.986) vs deck `tabletopSurfaceY = 2.240` (`build_remaining_stations.py` baris 517) → **pertahankan 2.240, jangan scale Y**.
- **Perubahan Tahap 1 (edit-mode, tanpa ubah arsitektur inti/RemoteEvent):**
  - `CookingService`: `STATION_GUI_SIZE=fromOffset(112,36)`, `COUNTER_GUI_SIZE=fromOffset(128,40)`, `BIG_STATION_GUI_SIZE=fromOffset(132,40)`, `TRASH_GUI_SIZE=fromOffset(104,32)`, `GRILL_GUI_SIZE=fromOffset(120,40)`; `TONG SAMPAH MaxDistance=10`; offset elevasi Counter (1.0,4.9,0), Pot (-0.9,5.0,0.8), Dispenser (0,5.0,-1.2), Topping (0,4.9,-1.6) → `NMT_BobaToppingStatusGui` Z -65.60 (dalam plot), Drink/Prep (0,5.0,0), Plating (-0.8,4.3,0).
  - `CustomerService`: `OrderBillboard` NPC terpisah `132×32`, atribut `NMT_OrderPlotId`, bubble offset `-CounterRight*5.4 + (0,1.35,0) + CounterLook*0.6`.
  - `PromptVisibilityController`: culling client-only (plot non-milik `Enabled=false`, overview hanya Counter, 1 stasiun fokus per plot via `pickFocusedStation`, `OrderBillboard` tampil saat Counter fokus atau kamera ≤8 stud).
  - `HudController`: `ManagementButtons` ke zona aman kiri-bawah chip (`(6,42,202,56)`, tombol 64×56); HUD compact `KoinChip 96×30`, `LampionChip 104×30`, `ShiftBox 176×40`, `GoalBar 172×22`; overview hanya `Helper`.
  - `Wave3Assets_Test`: `MaxDistance` Trash → 10.
- **Verifikasi Tahap 2:** Edit `PLACE=110209085425031`, `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`; `OLD_ATLAS_GAME_WIDE_COUNT=1` (hanya assertion negatif `Wave4AAssets_Test:101`), `DESCENDANTS_CHECKED=2648`.
  - `RunUnitTest`: Play normal **134/138** (4 FAIL teardown `RuntimeNPCs` = artefak 3 NPC live server utama: `MultiPlot_Test:275`, `MultiBooth_Test:555`, `TrashCan_Test:495`, `Wave4AAssets_Test:480`); Play terisolasi (Bootstrap di-disable sementara, tak disimpan) **`[SUMMARY] 138 run, 138 passed, 0 failed, 91.610s`**. Tidak ada test diubah.
  - `PlotService._RunPoolSelfTest()=true`; audit 3 booth × 12 plot `AUDIT TOTAL_PROMPTS=204 DUP_PROMPTS=0 DUP_BILLBOARDS=0 OVERLAP_PAIRS=0` (sate 72/6, wok 72/6, boba 60/5).
  - `DataService.IsLoaded before=false after=false`; console Play akhir 8 baris, **0 error**.
  - Matrix overlap 62 pose, `GuiInset 58 px`, Galaxy A16 (685×338) & iPhone 17 Pro (750×381), jarak normal 10–14 & dekat 4–6: semua 6 metrik (`TOP_HUD`, `ACTION_BTN_VS_BILLBOARD`, `BILLBOARD_VS_BILLBOARD`, `HUD_VS_BILLBOARD`, `NON_OWNED_PLOT_VISIBLE_COUNT` Plot_01/02/03, `OUT_OF_PLOT_BILLBOARD_GUIS`) = 0.
- **Screenshot (10):** `assets/studio_checks/sesi-27/` — GalaxyA16_Sate_Plot01_v2.jpg, GalaxyA16_Wok_Plot02_v2.jpg, GalaxyA16_Boba_Plot03_v2.jpg, iPhone17Pro_Sate_Plot01_v2.jpg, KedaiBoba_Pot_Close_v2.jpg, KedaiBoba_Overview_Front_v2.jpg, KedaiBoba_Topping_CleanAngle_v2.jpg, WokApiMalam_Sauce_vs_Stove_CleanSide_v2.jpg, WokApiMalam_Close_v2.jpg, GalaxyA16_Overview_Street_v2.jpg (semua valid PIL).
- **Catatan jujur:** `KedaiBoba_Pot_Close_v2.jpg` pot idle (Stok 0/5, tanpa uap); runtime `NMT_PotSteam rate=0.00 life=1.10–1.80 lightEm=0.55 enabled=true`, tutup `posY=5.109` (tertutup saat idle); bukti uap emas = Sesi 26 `KedaiBoba_Pot_Steam_Live.jpg`. Audit matrix hanya pose standar; kamera kustom rendah/sangat dekat masih bisa memunculkan overlap. Dummy NPC putih tetap backlog terpisah.
- **Dokumen:** `guide/LOG.md` (bagian "Sesi 27 (Opsi A)") + `hasil-agent.md` (tabel status, tabel overlap 6 metrik × 2 resolusi × 2 jarak, tabel tabletopSurfaceY vs totalBboxMaxY, panduan uji manual Play Normal + Wok prompt ±1.80 vs tungku ±1.25, Server and Clients 2 klien Helper/Visit/Tip/Quest/Festival, FPS Galaxy A16 ≥30 FPS + lazy-spawn `sate_malam` ~10.628 tri × 12 ≈ 127k tri).
- **Rekomendasi:** **Siap Uji Manual v166+ lalu Gelombang 4B-1**; pertahankan `tabletopSurfaceY = 2.240` (jangan scale Y).
- **Status akhir:** Play dihentikan, Studio mode Edit, `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, cloud v166.

## Blok Ringkasan Sesi 28 — siap salin ke rangkuman-conversation.md

Sesi 28 — Night Market Tycoon (placeId 110209085425031, studio aktif `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v166 → v178** (save_place mode Edit). **Tidak ada aset/layout Gelombang 4B-1 yang dimulai.**

- **PERINGATAN:** backup lokal v166 **tidak ada** (hanya `NightMarketTycoon_v156_pre_sesi26.rbxl`), akses baca cloud ditolak → lakukan **File → Save to File As** manual.
- **Root cause `"Aksi ditolak"` Wok:** `TryPlating` menolak `carried.Plated == true` → `"ItemAlreadyPlated"` yang tidak dipetakan di `mapErrorCodeToHint` (fallback generik), sementara `refreshPlatingVisuals` tetap menyalakan prompt `Plating`; ketiga menu Wok punya `PlatingBonus > 0` (bukan allowlist). Fix: 17 kode error dipetakan spesifik (`"Sudah diberi saus — langsung sajikan"`), prompt dimatikan + `"Sudah di-plating"` bila plated, head `BillboardGui` `NMT_CarriedItemGui` dihapus → 1 `CarryPill`. Plot 01 Boba = artefak `ActiveBooth` live-test, **bukan** bug routing.
- **Modul baru:** `ModalCursorController` (stack 12 modal, proxy `Modal=true`/`Active=false`, hotkey `U/M/C/H/L` + `LeftAlt`), `CameraModeController` (Masak `Classic` zoom `0.5` + `LocalTransparencyModifier=1`; Jalan `Classic` `0.5–24` + avatar tampil; auto-transisi & anti-yank), `NMT_ClientSystemBoot`, `TutorialService` + `TutorialEvent` (flag di `PlayerData.Flags`, `Version=4` tetap), `TutorialController` (popup 1× per lapak dari `BoothCatalog`, kartu `RESEP BARU!` berantrean, `RenderRecipeBook`).
- **Modul diubah:** `CookingService` (hint & carry GUI & plating prompt), `HudController` (tab `Resep` + shortcut `C` + register 10 modal), `PromptVisibilityController` (clamp billboard vs `Goal` dengan kompensasi `GuiInset 58`, blokir prompt saat `NMT_ModalOpen`), `Bootstrap` (init `TutorialService`).
- **Verdict jujur:** native `LockFirstPerson` di Studio Play memaksa `MouseBehavior=LockCenter` walau proxy `Modal=true`; dipakai `Classic` zoom `0.5` + `LockCenter`/`Default` eksplisit. Mouse automation Studio tak menancap ke GUI saat viewport menangkap mouse → **wajib uji mouse nyata**.
- **Verifikasi:** `RunUnitTest(nil, 21)` terisolasi **138/138 PASS**, `DataService.IsLoaded before=false after=false`, `PlotService._RunPoolSelfTest()=true`, `TOTAL_PROMPT=204` / `0` duplikat, `ClientErrors=0`, `DESKTOP_HOTKEY_NO_CONFLICT=0` (vs `B/E/F/Q/R/T/V/X`), matrix overlap Galaxy A16 & iPhone 17 Pro semua `0`, 9 screenshot valid di `assets/studio_checks/sesi-28/`.
- **Dokumen:** `guide/LOG.md` (bagian Sesi 28), `hasil-agent.md` (status/keybind/root cause/Checklist Uji Manual v178+).
- **Status akhir:** Play dihentikan, Studio mode Edit, `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, cloud **v178**. Siap Uji Manual v178+ lalu Gelombang 4B-1.

## Blok Ringkasan Sesi 29 — siap salin ke rangkuman-conversation.md

Sesi 29 — Night Market Tycoon (`placeId: 110209085425031`, studio_id `1e2933c9-53e6-46ed-b3d2-a33852034f93`), 30 Des 2026. Baseline cloud **v178 → v182**.

- **Root cause klik modal:** `NMT_ModalCursorGui` full-screen `DisplayOrder=100` menjadi input sink di atas tutorial. Repro: klik `Nanti` tetap `1→1`; tanpa proxy runtime klik berhasil `1→0`. Proxy kini `DisplayOrder=0`, dan tutorial/resep punya backdrop Active sendiri.
- **Perubahan:** `TutorialFlow.startBoothIntro(boothId)` placeholder; tombol tutorial/resep 56 px; culling billboard saat `NMT_ModalOpen`; sub-tab Menu selalu terlihat + padding atas 8 px yang bertahan saat rebuild; keycap hanya Desktop; lateral `OrderBillboard` 7.0.
- **Verifikasi:** klik nyata Desktop & Galaxy A16 untuk `Nanti`, `Mulai Masak`, `Lihat Resep`, `Mengerti`, `Tutup` Upgrade/Menu/Helper; stack modal bersih. `RunUnitTest` terisolasi **138/138 PASS (94,564 s)**, `PoolSelfTest=true`, smoke final `ClientErrors=0`.
- **Cleanup/save:** device simulator `default`; Edit `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`; tidak ada runtime/mock tersisa; cloud **v182**.
- **Backup/risiko:** backup lokal v178 belum ada → **File → Save to File As...** manual. Device simulator bukan physical device; uji mouse nyata dan 2 klien masih dianjurkan.
- **Backlog Terkunci — Cutscene Tutorial NPC Mentor (pemilik resto sebelumnya / kerabat yang mengajari pemain & bekerja sama, dikerjakan setelah aset Gelombang 4B + model NPC + game logic final; Buku Resep tetap list teks)**

## Blok Ringkasan Sesi 30 — siap salin ke rangkuman-conversation.md

Sesi 30 — Night Market Tycoon (`placeId: 110209085425031`, studio aktif `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v182 → v186** (`Saved`, `TeamCreate`, `notesSaved=true`).

- **PERINGATAN BACKUP:** backup lokal v182 belum ada (hanya `backups/NightMarketTycoon_v156_pre_sesi26.rbxl`) → segera **File → Save to File As...** manual.
- **2 Polish Minor v182 (fix akar bug):**
  1. **`OrderBillboard` vs `COUNTER SERAH`:** `PromptVisibilityController` sebelumnya menimpa balik `StudsOffsetWorldSpace` ke `(0,1.35,0)` tiap `Heartbeat`. Diperbaiki dengan `WriteOffsetUntil` + kamera-relatif `StudsOffset = (-8.0, 0, 0)` di `CustomerService`; hasil Play Desktop `"Pesanan: Sate Kambing"` bersih `~70 px` di kiri `COUNTER SERAH` (0 overlap).
  2. **`Buku Resep TAB 2` & scrollbar:** scrollbar `WARM_CREAM` di atas krem (invisible!) diganti `#5A4632` `6 px` (`alpha=0.08`, `ScrollBarInset.ScrollBar`, `PaddingRight=8`), kartu kompak `Size=(1,0,0,0)` + `AutomaticSize=Y`. Galaxy A16: `WIN=453×138`, `CANVAS=453×277`, `TAB 2` tampil di `Y=109..125 px` (`sate_malam=8`, `wok_api_malam=7`, `kedai_boba=7`).
- **Gelombang 4B-1 (Blender 5.3.1 → Open Cloud `Approved` → `Workspace/Environment/Wave4B1`, semua mesh `≤3.000` tri):**
  - `NMT_Env_GerbangPasar` (`107136201848600`): `2.830/880/24` (`3.734`), `1` inst, `+1 PointLight` (`B=1.15, R=32, Shadows=false`), papan `"PASAR MALAM"` tajam 2 sisi, `Greybox.Gerbang` dibackup ke `ServerStorage/GreyboxBackup_Gerbang`.
  - `NMT_Env_TiangLampuTali` (`86321754587430`): `728/620/880` (`2.228`), `7` inst (`Z=-15,-47,-73,-99,-137,-163,-191`), `+7 PointLight` (`B=0.95, R=32, Shadows=false`).
  - `NMT_Env_RukoFasad_01` (`122396452612650`): `1.528`, `25` inst (`12` barat, `8` timur [skip `GangSamping`], `5` utara), `0` light (glow jendela baked), `CanCollide=false`, `CastShadow=false`.
  - `NMT_Env_PohonPasar_01` (`90282037422733`): `610/1.120` (`1.730`), `12` inst, 0 alpha card, `_Daun` non-collide & no-shadow.
  - **Fix kolisi:** arch & pasangan tiang memakai `40` `Part` Box collider presisi (bukan bounding box menyeluruh) → `RAY_GATE_CLEAR=true`, `RAY_ROAD_*_CLEAR=true`, `COLLIDER_HITS=0`, `FLOAT_ISSUES=0`.
- **Budget scene:** `PointLight` `1 → 9` (`+8`), `tri` 4B-1 `+78.290` → total terberat 12 plot max sate + 4B-1 ≈ `309.622` tri; *lazy-spawn* `sate_malam` (`~127k` tri) ditunda menunggu FPS fisik Galaxy A16.
- **Verifikasi akhir:** `RunUnitTest(nil, 21)` terisolasi **`138/138 PASS (94,090 s)`**, `PoolSelfTest=true`, `TOTAL_PROMPTS=204` (`0` duplikat/overlap), `IsLoadedBefore/After=false`, `OLD_ATLAS_TEX_HITS=0`, `ClientErrors=0`. `9` screenshot di `assets/studio_checks/sesi-30/`.
- **Cleanup/batas scope:** `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, device simulator `default`, tanpa objek runtime tersisa; cloud **`v186`**. Gelombang 4B-2 & Cutscene NPC Mentor tetap belum dimulai.

## Blok Ringkasan Sesi 31 — siap salin ke rangkuman-conversation.md

Sesi 31 — Gelombang 4B-2: Master Plaza Festival (`Night Market Tycoon`, `placeId: 110209085425031`, studio `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v186 → v189** (`Saved to Roblox`, `TeamCreate`).

- **Standar Permanen — 5 Skill Wajib:** `roblox-texture-gen`, `roblox-map`, `roblox-lighting`, `roblox-3d-model`, `roblox-ui` (terkunci permanen di `AGENTS.md`, `guide/LOG.md`, `hasil-agent.md`, `rangkuman-conversation.md`).
- **PERINGATAN BACKUP:** backup lokal `v186` belum ada (`place/NMT_v012.rbxl` bertanggal 07:45 AM pra-Sesi 30) → segera **File → Save to File As...** manual.
- **Re-Layout Master Plaza (`288 × 264` stud, `X=[-144..144], Z=[-264..0]`):** elevasi relatif `0.60/1.00/1.35`, `12` plot huruf L (`8` kiri `+X` + `4` belakang-kiri `+Z`) + `4` reserve di balik pagar belakang-kiri, `StreetGoal` pindah ke depan-kiri `Pad_Panggung` (`BOARD=-44,-188`, `GONG=-34,-188`, `PROMPT=-34,-185.6`, hadap `+Z`, `minDist=48.40`), `4B-1` diarsipkan/reuse (`GerbangPasar` & `TiangLampuTali` → `Archive`, `5` `RukoFasad` di belakang-kiri hadap plaza, `12` `PohonPasar` di luar pagar).
- **`AttractionPads` siap `4B-3`/`4B-4`:** `Pad_Panggung` `(0,1.04,-214)` `52×32` (`4B-3`), `Pad_BangkuPenonton` `(0,1.04,-172)` `44×26` (`4B-3`), `Pad_Bianglala` `(86,1.04,-216)` `76×52` (`4B-3`), `Pad_KomediPutar` `(98,1.04,-142)` `48×48` lingkaran (`4B-4`), `Pad_KoraKora` `(100,1.04,-84)` `38×50` (`4B-4`), `Pad_BomBomCar` `(82,1.04,-28)` `56×38` (`4B-4`), `Pad_TendaPermainan` `(52,1.04,-118)` `38×76` (`4B-4`).
- **Tekstur PBR & Signage 2D (live):** `4` `MaterialVariant` (`NMT_PavingBataHangat`, `NMT_RumputMalam`, `NMT_AspalHangat`, `NMT_BataMerahHangat`; Route C periodic PBR + `upload_image` karena `generate_material` bug `MaterialGenTool:232`) + `3` signage 2D (`71960908462761`, `117825074577222`, `75418871753450`) + blueprint non-destruktif `guide/UI_2D_ASSET_PLAN.md`.
- **8 Aset Blender 4B-2 (`PENDING_UPLOAD`):** `GerbangFestival` `3.420`, `PosTiket` `572`, `PapanMenu` `144`, `PagarKeliling` `360`/seg, `PohonTengahBesar` `2.622`, `BangkuMelingkar` `132`/unit, `MejaMakan` `248`/unit, `TiangLampuTaman` `196`/unit (`0/0/0` loose/nm/bnd, `assets/blender/exports/Wave4B2_Install.luau` siap pasang `95` anchor).
- **Lighting & Verifikasi:** Cozy Festival Malam `ClockTime=20.5`, `12` tali lampu radial, `10` `PointLight` (`Shadows=0`, `audit_lights: NONE`), **`138/138 PASS (92.303s)`**, `PoolSelfTest=true`, `TOTAL_PROMPTS=204` (`0` dup/overlap), `DataService.IsLoaded before=false after=false`, `OLD_ATLAS_TEX_HITS=0`, `VISIBLE_HUD_WIDGET_OVERLAPS=0`, `ClientErrors=0`.
- **Bukti:** 7 file di `assets/studio_checks/sesi-31/`. **Backlog Terkunci:** Cutscene Tutorial NPC Mentor (`TutorialFlow.startBoothIntro`).


## Blok Ringkasan Sesi 32 — siap salin ke rangkuman-conversation.md

Sesi 32 — Gelombang 4B-3 (`Night Market Tycoon`, `placeId: 110209085425031`, studio `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v189 → checkpoint v191 → final v194** (`Saved to Roblox`, `TeamCreate`, mode **Edit**).

- **Pipeline MCP Upload Permanen (terkunci di `AGENTS.md`):** `open_cloud_invoke` `contentType: "model/fbx"` → tunggu `Approved` → `insert_asset` → normalisasi Luau (`scale=1`, `WorldPivot`/`HubPivot`/`HangerPin`, `Anchored=true`, suffix presisi) → catat `isPackage: true` & verifikasi ulang pasca `save_place`. **`0 PENDING_UPLOAD`.**
- **Audit & Fix `Wave4B2` (`95` clone, `pkgLinks=95`, `35.722` tri):** `SignagePreview4B2` terhapus; **`GerbangFestival_Papan`** diperbaiki (`SurfaceAppearance` `AlphaMode.Overlay` dihapus → `TextureID=71960908462761`, tajam depan & belakang); **`PosTiket_01/02`** diputar `+180°` menghadap jalan `+Z`; `PapanMenu` tajam (`80261108808285`).
- **6 Aset 3D `4B-3` (`Approved`, `0/0/0` loose/nm/bnd, total live `14.488` tri):** `NMT_Env_Panggung` (`80999595477016`, `3.944`), `NMT_Env_BangkuPenonton` (`120580544717237`, `264×10`), `NMT_Env_Bianglala_Base` (`100684800720111`, `1.344`), `NMT_Env_Bianglala_AFrame` (`79535672394058`, `448`), `NMT_Env_Bianglala_Wheel` (`110388443436038`, `4.000`, puncak `Y=56.37`), `NMT_Env_Bianglala_Gondola` (`75648552302815`, `176×12`, 6 warna vivid tanpa wash `TextureID=""`).
- **3 Grafis 2D (`upload_image`, `LightInfluence=0`):** `PANGGUNG` `95669291039293`, backdrop `71053638460637`, `BIANGLALA` `105891944766571`.
- **Client FX (`StarterPlayerScripts/AttractionFXController`):** Bianglala berputar `0.14 rad/dtk`, 12 gondola tegak (`maxTiltErr=0`, `pinR=21.60`, `pinAngInWheel=0.000`, `wheelDelta_2_5s=0.3503`), 4 `Beam` sorot (`spotBeamDelta_2_5s=5.214`, 0 `SpotLight`), 4 `FireworkAnchors` (`6–10` dtk normal / `2.4–3.8` dtk hook Festival `NMT_StreetGoalState=="Celebrating"`), patuh `ReducedFlash`, lazy re-bind aman `StreamingEnabled`.
- **Performa & Verifikasi:** `PointLight WS 10→13` (`+3 Shadows=false`, `SpotLight=0`, `SurfaceLight=0`, `ParticleEmitter=4`, `Beam=4`), tri gabungan `12 plot (231.332) + 4B-2 (35.722) + 4B-3 (14.488) = 281.542` (`+4B-1 live 28.400 = 309.942`). `RunUnitTest` terisolasi **`138/138 PASS (91.862s)`**, `PoolSelfTest=true`, `TOTAL_PROMPTS=204` (`0` dup/overlap), `DataService.IsLoaded before=false after=false`, `OLD_ATLAS_TEX_HITS=0`, `StreetGoal minXZClearance=17.46`, Galaxy A16 & iPhone 17 Pro `0` HUD overlap, `ClientErrors=0`. `8` screenshot di `assets/studio_checks/sesi-32/`.
- **Lanjut Sesi 33 — Gelombang 4B-4 (`topY=1.08`):** `Pad_KomediPutar` `(98,1.04,-142)` `48×48` Cylinder, `Pad_KoraKora` `(100,1.04,-84)` `38×50`, `Pad_BomBomCar` `(82,1.04,-28)` `56×38`, `Pad_TendaPermainan` `(52,1.04,-118)` `38×76`.


## Blok Ringkasan Sesi 33 — siap salin ke rangkuman-conversation.md

Sesi 33 — Re-Layout Padat ("Gambar 2"), 12 Kanopi Lapak, Bangku Sittable & Skala Interaktif Panggung/Bianglala (`Night Market Tycoon`, `placeId: 110209085425031`, studio `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v194 → final v199** (`Saved to Roblox`, `TeamCreate`, mode **Edit**).

- **Re-Layout Padat:** plaza `288×264` → **`208×252`** (`-31%`), `12` plot mengapit kiri-kanan (`X=±25`, `Z=-24..-154`, koridor bersih **`23,0–24,2` stud**), `PohonTengahBesar` + `BangkuMelingkar` → pocket nook **`(-66, 1.00, -214)`**, `MejaMakan×6` → `(-60/-78, -26/-44/-62)`, `PohonPasar×12` di `X=±39.5`, `StreetGoal` → `(-36/-26, -180)` (`dPlot6=11.60`).
- **Tekstur & Signage Baru:** `NMT_PavingBataHangat` (`tile=7.5`, bata kecil/matte `#c2b8ae`, `77736863460595/82704574223682/132260192728983`), `NMT_RumputMalam` (`tile=14`, `121397561022540/95584307927459/117807002466766`), 3 stripe kanopi (`113380903866646/72511961738810/112283253039755`), 3 marquee `Fredoka-Bold` (`SATE MALAM=135247892420762`, `WOK API MALAM=104801528028781`, `KEDAI BOBA=109973375740572`).
- **7 Aset 3D (`Approved`, `0 PENDING_UPLOAD`, `0/0/0`):** `KanopiLapak` `115907634503022` (`660×12`), `SemakOrganik` `107418231459579` (`222×16`), `Panggung` `111392619435562` (`2.908`, dek `52×28`, headroom `24`, tangga `12`+`8`), `Bianglala_Base` `101560841015663` (`788`, deck `6.23`), `Bianglala_AFrame` `126930496805020` (`400`, `HubY=47.28`), `Bianglala_Wheel` `94309797386110` (`3.856`, `Ø70.4`, peak `Y=83.30`, `gapToPanggung=3.00`), `Bianglala_Gondola` `86554619424268` (`288×12`, inner `7.2×6.0×6.8`, `HangerPin` `PrimaryPart`, `floorTop=6.230`).
- **Bangku, FX & Verifikasi:** **`68` `Seat` aktif** (`12+24+32`; `48` gondola `Disabled=true` menunggu boarding sinkron Sesi 34), lampu tali criss-cross (`252` kabel, `181` bohlam, `26` tiang), `PointLight=13` (`Shadows=0`), **`138/138 PASS (92s)`**, `PoolSelfTest=true`, `TOTAL_PROMPTS=204`, `IsLoaded before=false after=false`, `OLD_ATLAS=0`, `SIT_TEST` `3/3` PASS, `STAGE_WALK_UP_TEST` `jumps=0`, `wheelDelta=0.3504 rad (maxTilt=0)`, Galaxy A16 & iPhone 17 Pro `0` overlap, `ClientErrors=0`, total **`317.206` tri**. `8` bukti di `assets/studio_checks/sesi-33/`.
- **Lanjut Sesi 34 (`topY=1.08`):** `Pad_KomediPutar` `(72,1.04,-148)` `44×44` Cyl, `Pad_KoraKora` `(72,1.04,-92)` `36×48`, `Pad_BomBomCar` `(72,1.04,-38)` `44×34`, `Pad_TendaPermainan` `(-72,1.04,-110)` `36×72` + skrip naik Bianglala/Panggung (`StagePerformSpots`, `StageControlAnchor`, `BoardingPromptAnchor`).


## Blok Ringkasan Sesi 33.5 — siap salin ke rangkuman-conversation.md

Sesi 33.5 — Revisi Layout Berbelok & Tata Acak Alami (`Night Market Tycoon`, `placeId: 110209085425031`, studio `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v199 → final v202** (`Saved to Roblox`, `TeamCreate`, mode **Edit**).

- **2 Belokan Strategis (`roblox-map`, plaza `208×252 → 208×268`):**
  - **Belokan Kiri pasca `Plot_03` (`Z=[-106..-88]`, `18.0` stud plot / `17.8` stud atap, center `-97`)** → langsung membuka pandangan ke `Pad_TendaPermainan` & `PohonTengahBesar` (`(-66, 1.00, -230)`).
  - **Belokan Kanan pasca `Plot_11` (`Z=[-158..-140]`, `18.0` stud plot / `17.8` stud atap, center `-149`)** → langsung membuka pandangan ke `Pad_KomediPutar`, terhubung koridor luar kanan `14.1` stud ke `Pad_KoraKora` & `Pad_BomBomCar`.
  - `12` plot + `12` `KanopiLapak` sinkron `maxXZDrift=0.0000` (Kiri `Plot_01..03`: `-24,-50,-76`; `Plot_04..06`: `-118,-144,-170`; Kanan `Plot_07..11`: `-24,-50,-76,-102,-128`; `Plot_12`: `-170`; Reserve `Plot_13..16`: `-294`). Zona utara (`Panggung`, `BangkuPenonton`, `Bianglala`, `FireworkAnchors`, `PohonTengah`, `Ruko`, `Pagar`, `StreetGoal`) digeser `ΔZ=-16`. **`4` pad `4B-4` tetap (`topY=1.08`).**
- **Dressing, Signage & Bug Fix:** typo `CookingService:4558` (`Kanopi_%02d`) diperbaiki (marquee `Plot_01` → `KEDAI BOBA` live); warna placeholder NPC `CustomerService` diredam (`Body 118,108,98`, `Head 168,152,134`) hapus silau putih di gerbang; `2` papan arah kayu (`roblox-ui`, `Fredoka-Bold`, `LightInfluence=0`, `TurnLeft=125532632987564`, `TurnRight=106251366845185`); lampu tali cabang + `1 PointLight` (`PL_TurnLeft`, total **`14`**, `Shadows=0`).
- **Tata Acak Alami (`Seed=3352026`):** `MejaMakan` `6→8` (`minDist=22.73`, `76` `Seat` aktif / `48` gondola `Disabled=true`), `BangkuPenonton` jitter lembut, `PohonPasar` `12→22` (`16` dalam + `6` luar pagar, `warns=0`), `SemakOrganik` `16→34`, `PagarKeliling` `57→59`.
- **Verifikasi:** **`138/138 PASS`** (`0` asersi test diubah), `PoolSelfTest=true`, `TOTAL_PROMPTS=204 (72/72/60, dupKeys=0)`, `IsLoaded before=false after=false`, `ClientErrors=0`, `LEFT_TURN` & `RIGHT_TURN_LOOP` R15 PASS, **`SIT_TEST` 4/4 PASS**, HUD `856×426` & kalkulasi Galaxy A16/iPhone 17 Pro `0` overlap, total **`339.070` tri** (`+6,9%`). `7` file bukti di `assets/studio_checks/sesi-33-5/`.
- **Acuan Sesi 34 (`topY=1.08`):** `Pad_KomediPutar (72,-148) 44×44`, `Pad_KoraKora (72,-92) 36×48`, `Pad_BomBomCar (72,-38) 44×34`, `Pad_TendaPermainan (-72,-110) 36×72`, `StreetGoal (-36/-26,-196)`, `Panggung (0,1.08,-230)`, `Bianglala_Wheel (69,47.28,-234)`.


## Blok Ringkasan Sesi 33.6 — siap salin ke rangkuman-conversation.md

Sesi 33.6 — Lapak Bazar Berbentuk L di Sudut Barat-Daya (SW) + Area Duduk di Depannya (`Night Market Tycoon`, `placeId: 110209085425031`, studio `1e2933c9-53e6-46ed-b3d2-a33852034f93`, akun `JRCRunning12`), 30 Des 2026. Baseline cloud **v202 → final v205** (`Saved to Roblox`, `TeamCreate`, mode **Edit**).

- **Aset 3D & 2D (`0 PENDING_UPLOAD`, `0/0/0` manifold):**
  - `NMT_Env_LapakBazar` (`99608023743457`, `isPackage: true`, **`1.188` tri**, `14.2×11.73×10.16`, `_Kaca` transparan `0.62`, `VendorCounterAnchor`).
  - `NMT_Env_PlanterBox` (`74261660518717`, `isPackage: true`, **`210` tri**, `8.28×2.90×2.28`).
  - 2 stripe baru (`Oranye=74962500650240`, `Hijau=89761602689049`), `SemakOrganik_Daun_Muted` (`89367943903894`, `34` semak), 5 marquee `Fredoka-Bold` `LightInfluence=0` (`MARTABAK MANIS=79282613898290`, `KERAK TELOR=82432593986666`, `BAKSO MALAM=121728889157506`, `WEDANG RONDE=135734381200502`, `ES TELER=109165267744374`).
- **Layout `L` & Duduk (`Workspace.Environment.LapakBazarSW`, non-plot pemain):**
  - Lengan Barat (`+X`, `yaw -90°`): `W1 MARTABAK MANIS (-90.40,1,-28.00)`, `W2 KERAK TELOR (-90.40,1,-43.20)`, `W3 BAKSO MALAM (-90.40,1,-58.40)` (`8.28` stud ke `Pad_TendaPermainan`).
  - Lengan Selatan (`-Z`, `yaw 0°`): `S1 WEDANG RONDE (-75.50,1,-13.75)`, `S2 ES TELER (-60.30,1,-13.75)` (`20.2` stud ke `Plot_01`).
  - `3` planter belakang `Plot_01..03` (`X=-34.6, Z=-29.5/-49.0/-76.0`).
  - `5` `MejaMakan` aktif di depan lapak `L` (`01,02,03,04` + baru `09`), **`Seat = 80 / 48`** (`overlaps=[]`, `mejaToStall min=9.55`).
  - Lampu tali tinggi (`38` kabel, `42` bohlam, `8` riser `Y=13.5..14.3`), **`PointLight = 17` (`Shadows=0`)**.
- **Audit `FAIL` `plaza_plan_s335.png`:** semua cek fisik PASS; `FAIL` berasal dari `P11` (jalan `680` stud luar pagar) & `P16` (bounds `-272` vs `-268`), dan garis `Z≈-170` adalah bug clipping `plan.py:153` pada panel `ELEVATION` (bukan part di `Workspace`; hilang di `plaza_plan_s336.png`).
- **Verifikasi:** **`138/138 PASS`** (`timeout=21`, `92s`, `0` asersi diubah), `PoolSelfTest=true`, `TOTAL_PROMPTS=204 (72/72/60, dupKeys=0)`, `maxXZDrift=0`, `IsLoaded before=false after=false`, `OLD_ATLAS=0`, `ClientErrors=0`, `SW_L_COURT_WALK_TEST ok=true`, `SIT_TEST 3/3 PASS`, tri **`339.070 → 345.888` mesh** (`+6.818` / `+2,0%`). `7` file bukti di `assets/studio_checks/sesi-33-6/`.
- **Siap Sesi 34 (`4B-4`):** `Komedi Putar`, `Kora-Kora`, `BOM-BOM CAR`, `3 Tenda Permainan` + interaksi `Bianglala` & `Panggung`.

## Blok Ringkasan Sesi 33.7 — Compact Active Booth Shell & Narrow Main Street (selesai, cloud v211)

Sesi 33.7 — `Night Market Tycoon` (`placeId: 110209085425031`, studio saat ini `e4f689ae-b826-4010-80bd-8572c4a77604`, akun `JRCRunning12`), 30 Des 2026. Cloud **v205 → v211** (`Saved to Roblox`, `TeamCreate`, mode **Edit**). Desain disetujui di `docs/superpowers/specs/2026-12-30-sesi337-compact-booth-design.md`.

- **Aset & upload MCP:** `NMT_Env_LapakAktif_Shell` (`Asset ID 93442780250042`, `Approved`, `isPackage: true`) dari FBX via `open_cloud_invoke` `model/fbx`; **`660 tri`**, bbox Roblox **`16,5×12,0×12,5`**, pivot `(0,0,0)`, `loose/non-manifold/boundary=0`, tanpa atlas lama. Template final `ServerStorage.AssetTemplates.Environment.NMT_Env_LapakAktif_Shell`.
- **Layout:** plot kiri `X=-14`, kanan `X=+14`; shell kiri `X=-14,05`, kanan `+14,05`, `Y=1,35`, 12 shell + 12 marquee sinkron **`maxXZDrift=0`**. Bibir counter kiri↔kanan **`16` stud**, celah dek **`12` stud**. Spawn `(-14, 1.4, -24)`; counter plot 01 `(-9.5, 2.85, -21)`.
- **Orientasi & prompt:** semua non-counter station `dot=1` ke `WorkCenter` (mesh minimum `0,989`), hanya `Counter Serah` menghadap keluar. `TOTAL_PROMPTS=204` (`72 sate / 72 wok / 60 boba`), `dupKeys=0`, overlap hitbox `0`; trash wok dipindah ke `BACK_RIGHT` sehingga `minIntra 2,183→3,60`. Queue hanya slot 1 ke koridor; slot 2–6 tetap di dek sendiri (`CUSTOMER_MAX_QUEUE=3`, total slot tetap 6/plot).
- **Verifikasi otomatis:** isolated `RunUnitTest(nil,21)` **`138/138 PASS`**, `PoolSelfTest=true`, `DataService.IsLoaded=false`, `ClientErrors=0`. Edit final: `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`, runtime booth/NPC/street-goal `0`, `nonAnc=0`, `OLD_ATLAS=0`, `shellBadCollision=0`, `namedPending=0`.
- **Performa & preservasi:** `PointLight=17`, `Shadows=0`, `SpotLight=0`, `SurfaceLight=0`; `Seat=80 active / 48 gondola disabled`; `TOTAL_TRIS=345.888` mesh, delta `0` karena shell lama dan baru sama-sama `660 tri` (bukan recount seluruh scene independen).
- **Playtest R15:** jalan utama sampai `Z=-179,58`; masuk + prompt ketiga booth dan cooking sequence sate/wok/boba lulus; `LEFT_TURN`, `RIGHT_TURN`, dan rute `SW_L_COURT` lulus dengan waypoint memutar (jalur langsung courtyard terhalang meja). Evidence 3 R15 berupa proxy body-collision `overlap=0`; **pathfinding penuh tiga avatar belum diselesaikan**.
- **Bukti visual:** 7 JPEG valid `(1284×726)` di `assets/studio_checks/sesi-33-7/`: entrance, aerial, 3 interior booth, FPV Mode Masak, dan perbandingan skala. Bukti FPV memakai kamera eksplisit `(-14,5.5,-24)` dengan HUD `Mode: Masak`, bukan kamera pemain penuh. Warning TexturePack/DNS dari asset/network tetap ada. Backup v205 dikonfirmasi pengguna tetapi tidak diverifikasi di filesystem.
- **Dokumentasi:** `guide/BOOTH_LAYOUT_STANDARD.md`, `guide/LOG.md`, `hasil-agent.md`, dan `rangkuman-conversation.md` diperbarui. Tidak ada commit git untuk S33.7.

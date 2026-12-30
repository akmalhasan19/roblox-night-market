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

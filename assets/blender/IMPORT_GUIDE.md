# Night Market Tycoon — Panduan Impor Prop 3D Blender (Sesi 19 Tahap 1)

> Status: **Revisi Pilot Pipeline Sesi 19 Tahap 1** (29 Des 2026, Blender `5.3.1`, addon `[2, 11]`).
> Seluruh file sumber baru disimpan di `assets/blender/sate_malam/`, hasil ekspor di `assets/blender/exports/`, dan render preview di `assets/blender/previews/`.
> File `Untitled.blend` di root proyek (**`97.299 B`, `12/27/2026`**) **tidak disentuh**.
> Acuan skala dunia: Avatar R15 (`Consistent Gameplay`) = **`5,40` stud**, meja counter = **`3,00` stud** (`55,6%`).
> Sumber warna tunggal: `assets/blender/exports/NMT_PaletteAtlas_256.png` (`256×256` RGB, `671 B`, tepat 9 warna `ReplicatedStorage/Shared/Palette`, 0 hue tambahan).

## 1. Spesifikasi Final 3 Aset Ekspor (`.fbx`)

| Aset | `.blend` | `.fbx` | Verts | Faces | Tris (Budget) | Loose / Non-Manifold | BBox Blender `(X, Y, Z)` → Roblox `(X, Y, Z)` (stud) | Pivot `(0, 0, 0)` |
|---|---|---|---:|---:|---:|---:|---|---|
| **`NMT_SateMalam_Grill`** (Hero, **kosong bersih**) | `assets/blender/sate_malam/NMT_SateMalam_Grill.blend` (`105.755 B`) | `assets/blender/exports/NMT_SateMalam_Grill.fbx` (`25.836 B`) | `392` | `294` | **`588`** (`< 1.000`) | `0` / `0` | Blender `7,200 × 2,800 × 3,000` → Roblox `7,200 × 3,000 × 2,800` | Tengah bawah (`Z = 0,000`) |
| **`NMT_Menu_Sate_A`** (1 porsi = 3 tusuk sate; 2 sub-mesh) | `assets/blender/sate_malam/NMT_Menu_Sate_A.blend` (`90.337 B`) | `assets/blender/exports/NMT_Menu_Sate_A.fbx` (`25.340 B`) | `99` (`27` + `72`) | `81` (`27` + `54`) | **`150`** (`42` + `108`, `≤ 250`) | `0` / `0` | Blender `2,000 × 1,600 × 0,450` → Roblox `2,000 × 0,450 × 1,600` | Tengah bawah (`Z = 0,000`) |
| **`NMT_Prop_TrashBin`** (Reusable ×3 booth, ramping-tinggi) | `assets/blender/sate_malam/NMT_Prop_TrashBin.blend` (`91.858 B`) | `assets/blender/exports/NMT_Prop_TrashBin.fbx` (`23.516 B`) | `232` | `174` | **`348`** (`≤ 500`) | `0` / `0` | Blender `1,900 × 1,900 × 2,500` → Roblox `1,900 × 2,500 × 1,900` | Tengah bawah (`Z = 0,000`) |

### Perubahan Revisi Sesi 19 Tahap 1
1. **`NMT_SateMalam_Grill` (`852 → 588` tris):** seluruh 6 tusuk sate statis dihapus agar panggangan tampil kosong bersih saat slot `Empty`. 6 keping bara `BulbLight` diangkat ke `Z = 2,771..2,826` (di atas ranjang bara merah `Z = 2,770` dan di bawah kisi besi `Z = 2,860..2,920`) sehingga bebas segitiga Z-fighting.
2. **`NMT_Menu_Sate_A` (baru, `150` tris):** berdasarkan audit read-only `CookingService` (**1 slot panggangan = 1 porsi menu**, `Slots = 2`, `Slot1Anchor = -2,0`, `Slot2Anchor = +2,0`), model dibuat sebagai **1 porsi = 3 tusuk sate sejajar** (`X = ±0,78; 0,00`). Terdiri dari 2 sub-mesh (`NMT_Menu_Sate_A_Tusuk` `LightWood` `42` tris & `NMT_Menu_Sate_A_Daging` `WarmCream` `108` tris) agar di Studio bagian daging mudah diwarnai/dibedakan untuk state **mentah** (`#F5E6C8`), **matang** (`#8A6F4D`/`#5A4632`), dan **gosong** (`#2E2A26`) tanpa mengubah warna tusuk bambu.
3. **`NMT_Prop_TrashBin` (`280 → 348` tris):** 2 gumpalan krem simetris dan tutup menganga `-21°` dihapus total (menghilangkan kesan *mimic chest*). Proporsi dirampingkan & ditinggikan (`2,4×2,2×1,8 → 1,9×1,9×2,5` stud, masih di bawah counter `3,0` stud), dilengkapi bilah kayu vertikal + rusuk sudut `Charcoal` flush mengikuti tirus bodi, celah buang depan gelap `Charcoal` berbingkai `LightWood`, gagang samping `Gold` kecil, dan tutup berundak rata (`0°`) yang duduk rapat.

### Render Preview (9 PNG di `assets/blender/previews/`, Blender `5.3.1` Eevee)
- `NMT_SateMalam_Grill_Front.png` (`618.510 B`), `_3Q.png` (`640.815 B`), `_Back.png` (`662.364 B`)
- `NMT_Menu_Sate_A_Front.png` (`579.611 B`), `_3Q.png` (`603.583 B`), `_Back.png` (`612.682 B`)
- `NMT_Prop_TrashBin_Front.png` (`570.876 B`), `_3Q.png` (`610.032 B`), `_Back.png` (`609.165 B`)

### Tabel UV Color Atlas (`assets/blender/exports/NMT_PaletteAtlas_256.png`)

| Sel Grid `(kol, bar)` | UV Center `(U, V)` | Nama `Palette` | Hex |
|---|---|---|---|
| `(0, 0)` | `(0.125, 0.875)` | `WarmCream` | `#F5E6C8` |
| `(1, 0)` | `(0.375, 0.875)` | `LanternRed` | `#E23B3B` |
| `(2, 0)` | `(0.625, 0.875)` | `DarkWood` | `#5A4632` |
| `(3, 0)` | `(0.875, 0.875)` | `Gold` | `#F2B33D` |
| `(0, 1)` | `(0.125, 0.625)` | `LightWood` | `#8A6F4D` |
| `(1, 1)` | `(0.375, 0.625)` | `Charcoal` | `#2E2A26` |
| `(2, 1)` | `(0.625, 0.625)` | `WarmAsphalt` | `#3B3835` |
| `(3, 1)` | `(0.875, 0.625)` | `BulbLight` | `#FFD98A` |
| `(0, 2)` | `(0.125, 0.375)` | `PlantGreen` | `#4E7A3A` |

*(Catatan teknis ekspor Blender `5.3.1` headless: gunakan `bpy.ops.wm.read_homefile(use_empty=True)`, `use_selection=False`, `axis_forward='-Z'`, `axis_up='Y'`, `apply_unit_scale=True`, `bake_space_transform=True`, `path_mode='COPY'`, `embed_textures=True`, dan hindari `bpy.context.active_object`.)*

## 2. Langkah Impor Manual di Roblox Studio (`Import 3D`)

1. Buka place **Night Market Tycoon** (`110209085425031`) → tab **Home / Avatar → Import 3D**.
2. Impor satu per satu:
   - `assets/blender/exports/NMT_SateMalam_Grill.fbx`
   - `assets/blender/exports/NMT_Menu_Sate_A.fbx` *(biarkan **Merge Meshes = false** agar `NMT_Menu_Sate_A_Tusuk` dan `NMT_Menu_Sate_A_Daging` tetap terpisah di dalam Model!)*
   - `assets/blender/exports/NMT_Prop_TrashBin.fbx`
3. Pengaturan **Import 3D**:
   - **Scale Unit:** `Studs` *(verifikasi dimensi di preview: Grill `7.2×3.0×2.8`, Sate `2.0×0.45×1.6`, TrashBin `1.9×2.5×1.9`)*
   - **Invert Negative Faces:** matikan (`0` non-manifold, normal menghadap luar)
   - **Anchored:** `true`
   - **Texture / Material:** pastikan `NMT_PaletteAtlas_256.png` terbaca di `TextureID` (bila kosong, unggah sekali ke Asset Manager lalu tempel ID ke `MeshPart.TextureID`).
4. Setelah masuk Workspace:
   - Set `Anchored = true` & `Material = Enum.Material.SmoothPlastic` pada seluruh `MeshPart` (tidak ada Neon pada `TrashBin` atau `Sate`).
   - Set **`CollisionFidelity = Enum.CollisionFidelity.Box`** pada `Grill` & `TrashBin`; `CanCollide = false` (atau `Box`) pada `NMT_Menu_Sate_A` karena hanya visual slot masak/pegang.
   - Simpan ke `ServerStorage/AssetTemplates/Props/` *(pada Sesi 19 Tahap 2)* dengan nama persis `NMT_SateMalam_Grill`, `NMT_Menu_Sate_A`, dan `NMT_Prop_TrashBin`.

## 3. Mapping Slot ke `CookingService`

| Aset | Posisi Lokal Booth `(Right, Forward)` | Tinggi Pusat Mesh (`topY_plot = 1,35`) | Mapping Slot / Attachment / State | Billboard Offset |
|---|---|---|---|---|
| `NMT_SateMalam_Grill` | `sate_malam`: `(+3.5, -5.0)` | `Y = 1.35 + 1.50 = 2.85` (dasar `1.35`, kisi atas `1.35 + 2.92 = 4.27`) | **Slot 1:** `(-2.0, 2.92, 0)` · **Slot 2:** `(+2.0, 2.92, 0)` relatif dasar-tengah grill (zona bara `±1.85`, muat `NMT_Menu_Sate_A` lebar `2.0` tanpa keluar bibir) | `NMT_GrillStatusGui`: `Size = (4.8, 1.55)`, `StudsOffset = (0, 2.8, 0)` |
| `NMT_Menu_Sate_A` | Mengikuti `Slot 1` / `Slot 2` (`±2.0`) | Dasar di atas kisi `Y = 1.35 + 2.92 = 4.27` → pusat di `4.27 + 0.225 = 4.495` | `Cooking/Ready/Burned`: tint `NMT_Menu_Sate_A_Daging` (lepaskan `TextureID` daging atau tint `#F5E6C8` mentah / `#8A6F4D` matang / `#2E2A26` gosong); `Tusuk` tetap bertekstur atlas `LightWood` | — |
| `NMT_Prop_TrashBin` | `sate_malam`: `(+5.5, 0.0)` · `wok_api_malam`: `(-3.0, -1.0)` · `kedai_boba`: `(+3.0, -3.0)` | `Y = 1.35 + 1.25 = 2.60` (dasar `1.35`, puncak `3.85`) | `TrashPromptAnchor`: `(0, 1.25, -0.5)` (`NMT_Prompt_Trash`, `HoldDuration = 0.35`, `KeyCode.X`) | `NMT_TrashStatusGui`: `StudsOffsetWorldSpace = plotWorldOffset(-2.4, 2.9, -0.4)` |

## 4. Hasil Penerapan Koordinat Baru `StreetGoalService` (Sesi 19 Tahap 1)

Koordinat telah **diterapkan langsung** di `ServerScriptService/Services/StreetGoalService` (dengan `GongTiang_A`, `GongTiang_B`, dan `GongRangka_A` dihitung relatif terhadap `GONG_POSITION`).

> **Temuan uji penting:** rekomendasi Sesi 18 `GONG_PROMPT_POSITION = (-10.1, 3.1, -101.2)` ternyata hanya berjarak **`5,04` stud** dari `NMT_Greybox_Plot_06` (`X=[-30,-14], Z=[-98,-74]`, rotasi `-90°`) sehingga menggagalkan `StreetGoal_Test` (`>= 7,50` stud). Koordinat digeser minimal (**kandidat D**) agar 100% di atas `KakiLima_Kiri` **dan** lulus `>= 7,50` stud!

| Konstanta | Lama (Sesi 14–18) | Rekomendasi Awal Sesi 18 | **Final Diterapkan (Sesi 19)** |
|---|---|---|---|
| `BOARD_POSITION` | `(-12.0, 3.2, -105.0)` | `(-12.5, 3.2, -107.6)` | **`(-12.5, 3.2, -108.4)`** |
| `GONG_POSITION` | `(-6.0, 3.1, -101.0)` | `(-11.2, 3.1, -101.2)` | **`(-11.2, 3.1, -102.8)`** |
| `GONG_PROMPT_POSITION` | `(-5.2, 3.1, -101.0)` | `(-10.1, 3.1, -101.2)` *(FAIL: `5,04` stud)* | **`(-9.0, 3.1, -103.9)`** *(PASS: `7,73` stud)* |

- **Verifikasi runtime `Workspace/RuntimeStreetGoal`:**
  - `ALL_ON_KAKILIMA = true` (seluruh 8 part di dalam `X ∈ [-14.00, -8.00], Z ∈ [-196.00, 8.00]`, dasar `Y = 1,00`).
  - `ANY_JALAN_OVERLAP = false` (`JalanUtama X ∈ [-8.00, +8.00]`).
  - `SELF_OVERLAP = false`, celah Z papan↔gong **`0,225` stud**.
  - Lebar jalur jalan kaki bersih di depan gong hingga tepi jalan utama: **`2,920` stud** (`-10,92 → -8,00`).
  - Jarak minimum `GongPromptPosition` ke `Plot_01..12`: **`7,73` stud** (`NMT_Greybox_Plot_06`), `9,52` stud (`Plot_08`), plot lainnya `≥ 23,74` stud.
  - Uji unit mock: **`119/119 PASS, 0 failed` (`92,935 dtk`)**, `PlotService._RunPoolSelfTest() = true`, `DataService.IsLoaded before=false after=false`.

## 5. Checklist Upload Manual Asset Manager (Sebelum Sesi 19 Tahap 2)

- [ ] Impor `assets/blender/exports/NMT_SateMalam_Grill.fbx` via **Studio → Import 3D** (`Scale Unit: Studs`, `CollisionFidelity: Box`, `Anchored: true`).
- [ ] Impor `assets/blender/exports/NMT_Menu_Sate_A.fbx` (**Merge Meshes = false**, `Scale Unit: Studs`, `Anchored: true`, `Tusuk` + `Daging` terpisah).
- [ ] Impor `assets/blender/exports/NMT_Prop_TrashBin.fbx` via **Studio → Import 3D** (`Scale Unit: Studs`, `CollisionFidelity: Box`, `Anchored: true`).
- [ ] Pastikan `NMT_PaletteAtlas_256.png` terpasang tajam (`TextureID` pada `Grill`, `TrashBin`, dan `Tusuk`).
- [ ] Simpan ke `ServerStorage/AssetTemplates/Props/` sebelum Tahap 2 menghubungkan swap runtime di `CookingService`.

---

## 6. Produksi Blender Gelombang 2 — Sisa Aset MVP (Sesi 20, Belum Diimpor ke Studio)

> Status: **Sesi 20 — Siap Review & 1× Batch Import 3D oleh Pemilik** (29 Des 2026, Blender `5.3.1`, addon `[2, 11]`).
> Seluruh aset memakai ulang atlas tunggal **`assets/blender/exports/NMT_PaletteAtlas_256.png`** (`256×256`, `671 B`, sudah terunggah sebagai `rbxassetid://125391751330213`).
> **Belum diimpor/dipasang ke Studio** di Sesi 20; tunggu review hasil preview di `assets/blender/previews/` sebelum 1× batch Import 3D.

### 6.1 Standarisasi Skala FBX (Gelombang 1 vs Gelombang 2)

| Gelombang | Parameter `bpy.ops.export_scene.fbx` | `UnitScaleFactor` FBX | `raw_bbox` di `.fbx` | Pengaturan `Import 3D` Roblox (`Scale Unit = Stud`) |
|---|---|---|---|---|
| **Gelombang 1 (Sesi 19)** | `global_scale=1.0`, `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_NONE'`, `bake_space_transform=True` | `1.0` (cm) | **`100×`** (mis. `200, 45, 97` cm) | **`Scale Factor = 0.01`** *(wajib dikecilkan agar sesuai stud)* |
| **Gelombang 2 (Sesi 20)** | **`global_scale=0.01`**, `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_NONE'`, `bake_space_transform=True`, `axis_forward='-Z'`, `axis_up='Y'`, `use_selection=False`, `path_mode='COPY'`, `embed_textures=True` | `1.0` (cm) | **`1:1` exact stud** (mis. `5.000, 3.000, 3.240`) | **`Scale Factor = 1`** *(langsung ukuran stud asli!)* |

> **Verifikasi biner FBX:** seluruh 6 file `.fbx` Gelombang 2 telah diaudit langsung header `UnitScaleFactor` (`1.0`) + array vertex `Verticesd` sehingga dimensi yang terbaca Roblox `Import Preview` pada `Scale Unit = Stud`, **`Scale Factor = 1`** dijamin identik dengan ukuran stud target di tabel bawah. Seluruh file dibuat via `bmesh` dengan `location = (0,0,0)`, `scale = (1,1,1)`, pivot tengah-bawah (`Z = 0,000`), dan orientasi depan **`-Y` Blender → `-Z` Roblox** (konsisten dengan `NMT_SateMalam_Grill`).

### 6.2 Tabel Lengkap 6 Aset Ekspor Gelombang 2 (`.fbx`)

| Aset | `.blend` | `.fbx` (Byte) | Tris (Budget) | Loose / Non-Manifold | Dimensi Blender `(X, Y, Z)` → Roblox `(X, Y, Z)` (stud) | Sub-Mesh (`Merge Meshes`) | Scale Factor (`Stud`) |
|---|---|---|---:|---:|---|---|---:|
| **`NMT_WokApiMalam_Stove`** *(kosong bersih, 2 tungku wok)* | `assets/blender/wok_api_malam/NMT_WokApiMalam_Stove.blend` (`96.784 B`) | `assets/blender/exports/NMT_WokApiMalam_Stove.fbx` (`28.188 B`) | **`784`** (`< 1.000`) | `0` / `0` | Blender `5.000 × 3.240 × 3.000` → Roblox **`5.000 × 3.000 × 3.240`** | Tunggal (`true` aman) | **`1`** |
| **`NMT_Menu_Wok_A`** *(shared 3 menu Wok)* | `assets/blender/wok_api_malam/NMT_Menu_Wok_A.blend` (`89.805 B`) | `assets/blender/exports/NMT_Menu_Wok_A.fbx` (`23.564 B`) | **`164`** (`112` + `52`, `≤ 250`) | `0` / `0` | Blender `1.800 × 2.555 × 0.593` → Roblox **`1.800 × 0.593 × 2.555`** | **`false`**: `NMT_Menu_Wok_A_Wajan`, `NMT_Menu_Wok_A_Isi` | **`1`** |
| **`NMT_KedaiBoba_Dispenser`** *(kosong, 3 tabung sirup/teh)* | `assets/blender/kedai_boba/NMT_KedaiBoba_Dispenser.blend` (`94.796 B`) | `assets/blender/exports/NMT_KedaiBoba_Dispenser.fbx` (`26.172 B`) | **`636`** (`< 1.000`) | `0` / `0` | Blender `4.200 × 2.400 × 5.200` → Roblox **`4.200 × 5.200 × 2.400`** | Tunggal (`true` aman) | **`1`** |
| **`NMT_Menu_BobaCup_A`** *(shared 3 menu Boba)* | `assets/blender/kedai_boba/NMT_Menu_BobaCup_A.blend` (`89.579 B`) | `assets/blender/exports/NMT_Menu_BobaCup_A.fbx` (`23.404 B`) | **`160`** (`132` + `28`, `≤ 250`) | `0` / `0` | Blender `0.780 × 0.780 × 1.403` → Roblox **`0.780 × 1.403 × 0.780`** | **`false`**: `NMT_Menu_BobaCup_A_Cup`, `NMT_Menu_BobaCup_A_Isi` | **`1`** |
| **`NMT_Menu_JagungBakar`** *(1 porsi = 2 tongkol, shared grill)* | `assets/blender/sate_malam/NMT_Menu_JagungBakar.blend` (`90.317 B`) | `assets/blender/exports/NMT_Menu_JagungBakar.fbx` (`24.284 B`) | **`208`** (`136` + `72`, `≤ 250`) | `0` / `0` | Blender `1.396 × 1.520 × 0.429` → Roblox **`1.396 × 0.429 × 1.520`** | **`false`**: `NMT_Menu_JagungBakar_Bonggol`, `NMT_Menu_JagungBakar_Tangkai` | **`1`** |
| **`NMT_StreetGoal_Gong`** *(rangka festival + cakram)* | `assets/blender/street_goal/NMT_StreetGoal_Gong.blend` (`95.118 B`) | `assets/blender/exports/NMT_StreetGoal_Gong.fbx` (`29.404 B`) | **`644`** (`228` + `416`, `< 1.000`) | `0` / `0` | Blender `4.400 × 1.100 × 5.250` → Roblox **`4.400 × 5.250 × 1.100`** | **`false`**: `NMT_StreetGoal_Gong_Rangka`, `NMT_StreetGoal_Gong_Cakram` | **`1`** |

### 6.3 Catatan Integrasi Studio (Untuk Sesi Impor Berikutnya)

- **`NMT_WokApiMalam_Stove`:** dua tungku bulat berada di `X = ±1.25`, `Y_blender = -0.12` (radius dudukan `0.90`). Di `CookingService` saat ini `wok` memakai `Size = (5.0, 3.0, 3.2)` dan `halfSpan = clamp(2.5 - 1.2, 1.8, 2.0) = 1.8` → sesuaikan anchor visual `NMT_Menu_Wok_A` ke `X = ±1.25` saat swap Tahap integrasi agar wajan duduk tepat di tengah cincin tungku. `NMT_Menu_Wok_A_Isi` memakai `TextureID = ""` di Studio untuk tint per menu & state (`Cooking` / `Ready` / `Burned`).
- **`NMT_KedaiBoba_Dispenser` & `NMT_Menu_BobaCup_A`:** meja dasar `Z = 3.00` stud (sesuai `Size.Y = 3.0` di `CookingService`), drip tray kosong siap pakai di depan 3 keran (`Z = 3.08`). Ubah `Color` + `TextureID = ""` hanya pada `NMT_Menu_BobaCup_A_Isi` untuk membedakan varian `Es Limun Segar` (`#FFD98A`), `Teh Susu Boba Klasik` (`#8A6F4D` / `#F5E6C8`), dan `Teh Lampion Berry` (`#E23B3B`).
- **`NMT_Menu_JagungBakar`:** di `BoothCatalog`, `jagung_bakar` berbagi stasiun `grill` dengan `Sate Ayam` dan `Sate Kambing` (tidak butuh stasiun baru). Dimensi `1.396 × 0.429 × 1.520` stud muat lega di `Slot 1` (`+2.0`) dan `Slot 2` (`-2.0`) `NMT_SateMalam_Grill`. Pisahkan `TextureID = ""` pada `Bonggol` (`WarmCream` mentah → `Gold`/`LightWood` matang → `Charcoal` gosong); biarkan `Tangkai` bertekstur atlas (`LightWood` tusuk + `PlantGreen` kelobot).
- **`NMT_StreetGoal_Gong`:**
  - **Cacat clipping placeholder lama diperbaiki:** tepi atas `NMT_StreetGoal_Gong_Cakram` = **`3.950`** stud, sisi bawah balok silang atas `Rangka` (*soffit*) = **`4.550`** stud → **celah vertikal bersih `0.600` stud** (0 clipping), terhubung rapi oleh 2 tali `Charcoal` (`Z = 3.88..4.48`) dan 2 bracket emas.
  - **Posisi dunia v127/v140:** pusat dasar `(-11.2, 1.0, -102.8)`, rotasi menghadap **`+X`** (`JalanUtama`). Rentang `X = [-11.75, -10.65]` (100% di dalam `KakiLima_Kiri X = [-14.00, -8.00]`, menyisakan jalur jalan kaki bersih **`2.65` stud** ke tepi `JalanUtama`), rentang `Z = [-105.00, -100.60]` (celah `0.20` stud dari tepi selatan papan skor `-105.20`).
  - **Animasi ayun:** putar `NMT_StreetGoal_Gong_Cakram` mengelilingi titik engsel balok silang lokal **`(0, 4.55, 0)`** (`CFrame` offset) saat Street Goal tercapai.
- **Preview PNG (18 file baru, total `27` PNG di `assets/blender/previews/`):** setiap aset Gelombang 2 telah dirender 3 sudut (`_Front.png`, `_3Q.png`, `_Back.png`, Blender `5.3.1` Eevee) dan diinspeksi visual mandiri: bebas clipping (perbaikan poke-through `Wok_A_Isi` & dudukan bawah `Gong_Rangka` selesai), bebas elemen melayang, kelobot `JagungBakar` memeluk bonggol rapi, dan seluruh stasiun kosong bersih.

### 6.4 Backlog Gelombang 3 (Di Luar Scope Sesi 20)

- **`NMT_Lapak_Counter_A`** (`Counter Serah` — masih Greybox/kayu primitif)
- **`NMT_StreetGoal_PapanSkor_A`** (bingkai marquee papan skor `Street Goal` + backing `SurfaceGui`)
- **`NMT_Menu_Sate_B`** (`Sate Kambing` — varian recolor/tekstur `NMT_Menu_Sate_A`)
- **`NMT_Menu_EsLimun_A`** (`Es Limun Malam` di `Sate Malam` — atau reuse `NMT_Menu_BobaCup_A`)
- **Stasiun kerja sisa:** `prep` (Meja Racik), `drink` (Meja Minuman Sate), `rack` (Rak Bahan Wok), `sauce` (Meja Saus & Plating), `boba_pot` (Panci Rebus Boba), `topping` (Meja Topping & Sealer)
- **Lingkungan & Hero props:** Gerbang Pasar, Panggung Festival, kanopi stripe, tiang lampu tali, pohon, fasad rumah toko, dan 12 dekorasi koleksi.

---

## 7. Produksi Blender Gelombang 3 (4 Aset Prioritas) + 2 Fix Mesh Gelombang 2 v2 (Sesi 22, Belum Diimpor ke Studio)

> Status: **Sesi 22 (Opsi B) — Siap Review & 1× Batch Import 3D oleh Pemilik** (29 Des 2026, Blender `5.3.1`, addon `[2, 11]`).
> Studio **Night Market Tycoon** (`110209085425031`) tetap **read-only di cloud version `145`** (belum ada impor/edit/save di Sesi 22).
> Seluruh `.fbx` memakai ulang atlas tunggal **`NMT_PaletteAtlas_256.png`** (`256×256`, `671 B`, `rbxassetid://125391751330213`) dan diekspor dengan **`global_scale=0.01`** → `UnitScaleFactor = 1.0`, **`raw_bbox` 1:1 exact stud** (`Scale Unit = Stud`, **`Scale Factor = 1`**).

### 7.1 Backup v1 (Sebelum Re-Export v2)
Disimpan di `assets/blender/exports/archive_v1/`:
- `NMT_StreetGoal_Gong_v1.fbx` (`29.404 B`, SHA256 `51D23C90C113D13EF92C824FDCDD223ACEAD89752EF864C65DC28EE0B3C582B6`) + `NMT_StreetGoal_Gong_v1.blend` (`95.118 B`)
- `NMT_Menu_BobaCup_A_v1.fbx` (`23.404 B`, SHA256 `293C73F0960FFE9F218E56A7E29BB2B9241CFDB3B9CE66F055836B9BD5A6CAC3`) + `NMT_Menu_BobaCup_A_v1.blend` (`89.579 B`)

### 7.2 Tabel Lengkap 6 `.fbx` Sesi 22 (2 Fix v2 + 4 Aset Baru Gelombang 3)

| Aset | Status | `.blend` (Byte) | `.fbx` (Byte) | Tris (Budget) | Loose / Non-Manifold | `raw_bbox` Roblox `(X, Y, Z)` stud (`USF=1.0`) | Sub-Mesh (`Merge Meshes`) | Scale Factor (`Stud`) |
|---|---|---:|---:|---:|---:|---|---|---:|
| **`NMT_StreetGoal_Gong`** *(v2 — ganti template lama!)* | Fix v2 | `street_goal/NMT_StreetGoal_Gong.blend` (`95.429 B`) | `exports/NMT_StreetGoal_Gong.fbx` (`30.204 B`) | **`644`** (`204` + `440`, `< 1.000`) | `0` / `0` | **`4.400 × 5.250 × 1.100`** (`min Y = 0.000`) | **`false`**: `_Rangka`, `_Cakram` *(kini membawa 2 batang gantungan hitam sampai `Y=4.550`!)* | **`1`** |
| **`NMT_Menu_BobaCup_A`** *(v2 — ganti template lama!)* | Fix v2 | `kedai_boba/NMT_Menu_BobaCup_A.blend` (`90.458 B`) | `exports/NMT_Menu_BobaCup_A.fbx` (`27.004 B`) | **`188`** (`28` + `28` + `132`, `≤ 250`) | `0` / `0` | **`0.780 × 1.403 × 0.780`** (`min Y = 0.000`) | **`false`**: `_Cup` (wall transparan), `_Isi` (cairan), `_Tutup` (tutup+bibir+dasar+sedotan **100% opak!**) | **`1`** |
| **`NMT_StreetGoal_PapanSkor_A`** | Baru G3 | `street_goal/NMT_StreetGoal_PapanSkor_A.blend` (`92.121 B`) | `exports/NMT_StreetGoal_PapanSkor_A.fbx` (`23.132 B`) | **`348`** (`< 1.000`) | `0` / `0` | **`6.400 × 5.450 × 1.100`** (`min Y = 0.000`) | Tunggal (`true` aman) | **`1`** |
| **`NMT_Lapak_Counter_A`** | Baru G3 | `shared/NMT_Lapak_Counter_A.blend` (`92.193 B`) | `exports/NMT_Lapak_Counter_A.fbx` (`23.068 B`) | **`348`** (`< 1.000`) | `0` / `0` | **`8.000 × 3.000 × 3.000`** (`min Y = 0.000`) | Tunggal (`true` aman) | **`1`** |
| **`NMT_Menu_Sate_B`** *(`Sate Kambing`)* | Baru G3 | `sate_malam/NMT_Menu_Sate_B.blend` (`90.940 B`) | `exports/NMT_Menu_Sate_B.fbx` (`25.276 B`) | **`216`** (`120` + `96`, `≤ 250`) | `0` / `0` | **`1.720 × 0.490 × 1.656`** (`min Y = -0.005`) | **`false`**: `_Daging` (tint), `_Tusuk` (atlas + daun pisang + cabai merah) | **`1`** |
| **`NMT_Menu_EsLimun_A`** *(`Es Limun Malam`)* | Baru G3 | `sate_malam/NMT_Menu_EsLimun_A.blend` (`91.249 B`) | `exports/NMT_Menu_EsLimun_A.fbx` (`27.948 B`) | **`212`** (`64` + `28` + `120`, `≤ 250`) | `0` / `0` | **`1.153 × 1.203 × 0.800`** (`min Y = 0.000`) | **`false`**: `_Gelas` (transparan+gagang), `_Isi` (cairan), `_Aksen` (tatakan+lemon+es+sedotan **100% opak!**) | **`1`** |

### 7.3 Catatan Penggantian Template & Integrasi Studio Berikutnya
- **Ganti template lama:** saat mengimpor **`NMT_StreetGoal_Gong.fbx` v2** dan **`NMT_Menu_BobaCup_A.fbx` v2** (`Merge Meshes = false`), **timpa** salinan v1 di `ServerStorage/AssetTemplates/Props/` (pastikan tetap tepat 1 salinan kanonik).
  - Pada **`Gong` v2**: engsel tetap **`(0, 4.550, 0)`** relatif origin template; dua batang gantungan hitam sudah berpindah ke `_Cakram` dan berakhir tepat di `Y = 4.550` (diuji render `+10°` & `-10°` pitch, 0 lepas dari lug emas, 0 menembus balok silang).
  - Pada **`BobaCup_A` v2**: tetap `ScaleTo(0.45)` di bawah keran; atur `_Cup.Transparency = 0.45`, `_Isi.TextureID = ""` (tint per varian), dan biarkan **`_Tutup` `Transparency = 0`** dengan `TextureID` atlas agar tutup emas, bibir krem, ring dasar, dan sedotan merah selalu **100% opak**.
- **`NMT_StreetGoal_PapanSkor_A`:** selaras `Gong` (`X=[-13.05,-11.95]` di `BOARD_POSITION.X = -12.50`, `Y = 1.00..6.45` di atas `KakiLima_Kiri`, `Z=[-111.60,-105.20]` dengan `Z_GAP = 0.20` ke `Gong`, walkway **`3.95` stud** ke `JalanUtama`). Bidang depan `-Z` Roblox datar `WarmCream` **exact `5.600 × 3.600` stud** (`Y_local = [0.95..4.55]`) untuk `SurfaceGui` `CanvasSize = (560, 360)`.
- **`NMT_Lapak_Counter_A`:** exact **`8.000 × 3.000 × 3.000` stud** (modular untuk `sate_malam`, `wok_api_malam`, `kedai_boba`, `Plot_01..12`), permukaan atas datar kosong di `Y = 3.000`, sisi depan `-Z` menghadap NPC (7 bilah kayu + lis merah-emas + sepatu emas), sisi belakang `+Z` rapi dengan rak kerja cekung.
- **`NMT_Menu_Sate_B` (`Sate Kambing`):** berbagi `NMT_SateMalam_Grill` (`Slot 1 = +2.0`, `Slot 2 = -2.0`, `Y = 2.92`); siluet **2 tusuk tebal melebar huruf `V` + alas daun pisang + potongan cabai merah** sangat jelas berbeda dari `NMT_Menu_Sate_A` (3 tusuk lurus ramping). Kosongkan `TextureID = ""` khusus pada `_Daging`.
- **`NMT_Menu_EsLimun_A` (`Es Limun Malam`):** untuk meja minuman `drink` (`sate_malam`); siluet **mug kaca pendek-lebar bergagang samping + irisan lemon di bibir + 2 es batu + sedotan tipis merah** jelas berbeda dari `NMT_Menu_BobaCup_A`. Atur `_Gelas.Transparency ≈ 0.38–0.45`, `_Isi.TextureID = ""` (`#FFD98A`), dan **`_Aksen` 100% opak**.

### 7.4 Backlog Gelombang 4 (Di Luar Scope Sesi 22)
- **Stasiun kerja sisa:** `prep` (Meja Racik), `drink` (Meja Minuman Sate), `rack` (Rak Bahan Wok), `sauce` (Meja Saus & Plating), `boba_pot` (Panci Rebus Boba), `topping` (Meja Topping & Sealer).
- **Lingkungan & hero props:** Gerbang Pasar, Panggung Festival, kanopi stripe, tiang lampu tali, pohon, fasad rumah toko, dan 12 dekorasi koleksi.

---

## 8. Redesign Total 13 Aset 3D — Pipeline `roblox-3d-model` + PBR/AO Baking (29 Des 2026)

> Status: **Siap Review & 1× Batch Import 3D oleh Pemilik** (Blender **`5.3.1`**, pipeline `SyphoDev-yt/roblox-ai-skills` `roblox-3d-model`: `bpy` component modeling → closed-manifold check → Smart UV + Cycles procedural shading & AO/PBR bake → linear-to-sRGB single encode → `.fbx` + `.glb`).
> Seluruh 27 file pra-redesign (13 `.fbx` + 13 `.blend` + `NMT_PaletteAtlas_256.png`) telah diamankan ke **`assets/blender/exports/archive_pre_redesign/`**.
> Studio **Night Market Tycoon** (`placeId: 110209085425031`) **tidak diubah** (read-only audit saja; `ROBLOX_API_KEY` belum diset sehingga unggah Open Cloud otomatis tidak dijalankan). **`Untitled.blend`** root (`97.299 B`) utuh.
> Skrip generator parametrik tersimpan di **`assets/blender/scripts/`** (`nmt_common.py`, `build_stations_and_hero.py`, `build_foods.py`, `verify_redesign.py`) agar mudah diiterasi ulang kapan saja.

### 8.1 Standarisasi Skala FBX (13/13 Aset Seragam `global_scale=0.01`)
Audit biner awal menemukan 3 aset Gelombang 1 (`NMT_SateMalam_Grill`, `NMT_Menu_Sate_A`, `NMT_Prop_TrashBin`) masih diekspor pada **`global_scale=1.0`** (`raw_bbox` `100×` cm, butuh `Scale Factor = 0.01` saat Import 3D), sedangkan 10 aset Gelombang 2 & 3 memakai **`global_scale=0.01`** (`raw_bbox` `1:1` exact stud, `Scale Factor = 1`).

Kini **seluruh 13/13 `.fbx`** seragam diekspor dengan **`global_scale=0.01`**, `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_NONE'`, `bake_space_transform=True`, `axis_forward='-Z'`, `axis_up='Y'`, `path_mode='COPY'`, `embed_textures=True` → **13/13 lulus audit biner `ver=7400`, `UnitScaleFactor=1.0`, `raw_bbox` 1:1 exact stud** (gunakan **`Scale Unit = Stud`, `Scale Factor = 1`** untuk SEMUA 13 aset!). Selain `.fbx`, file **`.glb`** natif `roblox-3d-model` juga tersedia di `assets/blender/exports/glb/` dan file tekstur PNG hasil bake di `assets/blender/exports/textures/`.

### 8.2 Tabel Lengkap 13 Aset Hasil Redesign

| # | Aset | Tris (Budget) | Sub-Mesh (`Merge Meshes`) | Ukuran Roblox `(X, Y, Z)` stud | Tekstur Bake (`textures/`) | `.fbx` (Byte) | `.glb` (Byte) | Catatan Integrasi Studio |
|---:|---|---:|---|---|---|---:|---:|---|
| 1 | **`NMT_KedaiBoba_Dispenser`** | `2.752` (`≤ 3.000`) | Tunggal | `4.200 × 5.200 × 2.400` | `512×512` Color+AO | `509.564` | `548.428` | Meja `Y=3.00`, drip tray `Y=3.08, Z=-0.82`; urutan tabung tetap: Lemon (`#FFD98A`), Caramel (`#8A6F4D`), Berry (`#E23B3B`) |
| 2 | **`NMT_Lapak_Counter_A`** | `2.536` (`≤ 3.000`) | Tunggal | `8.000 × 3.000 × 3.000` | `512×512` Color+AO | `490.492` | `580.788` | Permukaan atas datar kosong `Y=3.000`; depan bilah kayu + lis merah-emas; belakang 2 laci + rak |
| 3 | **`NMT_Menu_BobaCup_A`** | `1.952` (`560`/`336`/`1.056`, tiap mesh `≤ 1.500`) | **`false`**: `_Cup`, `_Isi`, `_Tutup` | `0.780 × 1.398 × 0.780` | `256` / `256` / `512` Color+AO | `461.468` | `452.204` | `_Cup` `Transparency=0.45`, `_Isi` `TextureID=""` (tint menu), `_Tutup` **100% opak** (`ScaleTo(0.45)`) |
| 4 | **`NMT_Menu_EsLimun_A`** | `1.988` (`780`/`288`/`920`, tiap mesh `≤ 1.500`) | **`false`**: `_Gelas`, `_Isi`, `_Aksen` | `1.105 × 1.207 × 0.804` | `256` / `256` / `512` Color+AO | `545.244` | `533.996` | `_Gelas` `Transparency=0.40..0.45`, `_Isi` `TextureID=""`, `_Aksen` **100% opak** (coaster, es, lemon, mint, sedotan) |
| 5 | **`NMT_Menu_JagungBakar`** | `1.592` (`800`/`792`, tiap mesh `≤ 1.500`) | **`false`**: `_Bonggol`, `_Tangkai` | `1.283 × 0.473 × 1.540` | `256` / `512` Color+AO | `547.740` | `535.296` | **`_Bonggol`** memiliki relief biji jagung 3D (`TextureID=""` tetap terbaca!); `_Tangkai` (kelobot + tali + bambu); `min Y = 0.000` (cek `CORN_LOCAL_Y_OFFSET` bila perlu set ke `0.0`) |
| 6 | **`NMT_Menu_Sate_A`** | `1.224` (`960`/`264`, tiap mesh `≤ 1.500`) | **`false`**: `_Daging`, `_Tusuk` | `1.819 × 0.411 × 1.600` | `256` / `256` Color+AO | `228.716` | `214.584` | Sebelumnya `100×` cm → kini `1:1` stud; `_Daging` organik (`TextureID=""` tint mentah/matang/gosong), `_Tusuk` bambu runcing |
| 7 | **`NMT_Menu_Sate_B`** | `1.504` (`720`/`784`, tiap mesh `≤ 1.500`) | **`false`**: `_Daging`, `_Tusuk` | `1.660 × 0.516 × 1.584` | `256` / `512` Color+AO | `495.116` | `478.028` | 2 tusuk tebal huruf `V` + alas daun pisang melengkung + cabai merah + irisan jeruk nipis; `_Daging` `TextureID=""` |
| 8 | **`NMT_Menu_Wok_A`** | `2.018` (`1.026`/`992`, tiap mesh `≤ 1.500`) | **`false`**: `_Wajan`, `_Isi` | `1.800 × 0.606 × 2.591` | `512` / `256` Color+AO | `494.348` | `478.272` | Wajan baja lengkung + gagang telinga + gagang kayu panjang (`yaw = pi`); `_Isi` gundukan tumis organik (`TextureID=""`) |
| 9 | **`NMT_Prop_TrashBin`** | `956` (`≤ 1.500`) | Tunggal | `1.900 × 2.500 × 1.900` | `512×512` Color+AO | `434.012` | `447.676` | Sebelumnya `100×` cm → kini `1:1` stud; bilah kayu + siku besi berpaku emas + celah buang `-Z` + tutup pagoda rata `0°` |
| 10 | **`NMT_SateMalam_Grill`** | `2.556` (`≤ 3.000`) | Tunggal | `7.204 × 3.000 × 2.800` | `512×512` Color+AO | `474.380` | `560.620` | Sebelumnya `100×` cm → kini `1:1` stud; kosong bersih, kisi besi `Y=2.92`, arang + bara berpendar + rak bawah |
| 11 | **`NMT_StreetGoal_Gong`** *(Hero PBR)* | `7.292` (`3.300`/`3.992`, tiap mesh `≤ 5.000`) | **`false`**: `_Rangka`, `_Cakram` | `4.372 × 5.247 × 1.088` | **`1024×1024` Color + Normal + Roughness** | `5.619.724` | `5.679.032` | Engsel tetap **`(0, 4.550, 0)`**; knee brace rapat tanpa celah; pasang `SurfaceAppearance` (Normal/Roughness) bila diinginkan |
| 12 | **`NMT_StreetGoal_PapanSkor_A`** *(Hero PBR)* | `3.192` (`≤ 5.000`) | Tunggal | `6.398 × 5.452 × 1.087` | **`1024×1024` Color + Normal + Roughness** | `3.207.100` | `3.284.580` | Bidang papan depan `-Z` datar `WarmCream` **exact `5.600 × 3.600` stud** (`Y=[0.95..4.55]`) untuk `SurfaceGui`; bingkai marquee + bohlam + X-brace belakang |
| 13 | **`NMT_WokApiMalam_Stove`** | `2.768` (`≤ 3.000`) | Tunggal | `5.000 × 3.000 × 3.248` | `512×512` Color+AO | `518.940` | `552.104` | 2 cincin tungku bulat di `X=±1.25, Z=-0.12`, dudukan wajan `Y=2.86`; panel katup merah-emas + dial + pintu kabinet |

### 8.3 Catatan Impor Studio (Saat Siap Memasang)
1. Buka **Night Market Tycoon** → **Import 3D** → pilih seluruh 13 `.fbx` di `assets/blender/exports/`.
2. Gunakan **`Scale Unit = Stud`**, **`Scale Factor = 1`** untuk **SEMUA 13 aset** (sudah 100% seragam `global_scale=0.01`).
3. Atur **`Merge Meshes = false`** untuk 7 aset multi sub-mesh: `BobaCup_A`, `EsLimun_A`, `JagungBakar`, `Sate_A`, `Sate_B`, `Wok_A`, dan `Gong`.
4. Simpan/timpa template kanonik di `ServerStorage/AssetTemplates/Props/` (`Anchored = true`, `CollisionFidelity = Box`, `CanCollide = false` pada semua `NMT_Menu_*` & `Gong_Cakram`).
5. Untuk Hero props **`NMT_StreetGoal_Gong`** dan **`NMT_StreetGoal_PapanSkor_A`**, opsional tambahkan `SurfaceAppearance` memakai file `*_color.png`, `*_normal.png`, dan `*_roughness.png` di `assets/blender/exports/textures/` agar efek perunggu palu & serat kayu menonjol maksimal di pencahayaan malam.
6. Verifikasi cepat di Studio setelah impor: sesuaikan **`Wave2.CORN_LOCAL_Y_OFFSET = 0.0`** di `CookingService` (karena `NMT_Menu_JagungBakar` redesign sekarang sudah `min Y = 0.000` tepat di atas kisi!).

---

## 9. Produksi Blender Gelombang 4A — 6 Stasiun Dapur Tersisa (Sesi 24, Terintegrasi ke Studio di Sesi 25)

> Status: **Siap Review & 1× Batch Import 3D oleh Pemilik** (29 Des 2026, Blender **`5.3.1`**, skill `SyphoDev-yt/roblox-ai-skills` **`roblox-3d-model`**: `bpy` component modeling → closed-manifold check → Smart UV + Cycles `512×512` Color+AO bake [`256×256` untuk `_Jar`/`_Isi`] → linear-to-sRGB single encode → `.fbx` + `.glb`).
> Seluruh 6 stasiun **selaras 100%** dengan gaya PBR/AO 5 stasiun/furnitur redesign aktif (`Grill`, `Stove`, `Dispenser`, `Counter_A`, `TrashBin` — **tanpa** kembali ke atlas datar `NMT_PaletteAtlas_256.png`), berakar dari 9 warna `ReplicatedStorage/Shared/Palette` (tanpa biru-abu kaca palsu, tanpa `Neon`).
> **Status akhir (Sesi 25):** 6 template sudah diimpor ke `ServerStorage/AssetTemplates/Props/`, dinormalisasi bersama 13 template lama (total 19: Pivot `(0,0,0)` tengah-bawah, `Anchored = true`, `CollisionFidelity = Box`, `Material = SmoothPlastic`, 0 duplikat), dan diintegrasikan ke `CookingService` (blok `Wave4A`); place tersimpan di **cloud version `156`** (`Bootstrap.Disabled = true`, `UnitTestRunner.Disabled = true`, `Leftovers = none`). 13 template aktif tidak diubah tekstur/PBR-nya.
> File terlindungi utuh: `Untitled.blend` root (`97.299 B`), `archive_pre_redesign/fbx/NMT_SateMalam_Grill.fbx` (`25.836 B`), `archive_v1/`, `uploaded_redesign_ids.json`, serta seluruh 13 file & skrip redesign.
> Skrip generator & verifikasi tersimpan di **`assets/blender/scripts/build_remaining_stations.py`** dan **`verify_gelombang4a.py`**.

### 9.1 Standarisasi Ekspor & Pemetaan Sumbu Terverifikasi
- **Ekspor FBX:** `global_scale=0.01`, `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_NONE'`, `bake_space_transform=True`, `axis_forward='-Z'`, `axis_up='Y'`, `path_mode='COPY'`, `embed_textures=True` → **6/6 lulus audit biner `ver=7400`, `UnitScaleFactor = 1.0`, `raw_bbox` 1:1 exact stud** (gunakan **`Scale Unit = Stud`, `Scale Factor = 1`** untuk semua 6 aset!).
- **Pemetaan sumbu FBX terverifikasi terhadap `NMT_Menu_EsLimun_A`, `NMT_Menu_Wok_A`, & `NMT_KedaiBoba_Dispenser` di Studio:**
  $$(\text{Roblox } X,\; \text{Roblox } Y,\; \text{Roblox } Z) = (-\,\text{Blender } X,\; +\,\text{Blender } Z,\; +\,\text{Blender } Y)$$
  *(Sehingga depan `-Y` Blender → `-Z` lokal Roblox → `+plotLook`, dan offset `EsLimun_A` `(+1.28, 3.00, -0.45)` Roblox = `(-1.28, -0.45, 3.00)` Blender.)*

### 9.2 Tabel Lengkap 6 Aset Gelombang 4A (`.fbx`, `.glb`, `.blend`, & Tekstur)

| # | Aset (`Booth / Stasiun`) | `.blend` | `.fbx` (B) / `.glb` (B) | Tris (Budget `≤ 3.000`/mesh) | Loose / NM / Bnd | Sub-Mesh (`Merge Meshes`) | Ukuran Roblox `(X, Y, Z)` stud (`USF=1.0`) | Tekstur Baked (`exports/textures/`) |
|---:|---|---|---|---:|---:|---|---|---|
| 1 | **`NMT_SateMalam_Prep`** (`sate_malam` / `prep` / `MEJA RACIK`) | `sate_malam/NMT_SateMalam_Prep.blend` | `517.628` / `542.916` | **`2.232`** | `0` / `0` / `0` | Tunggal (`true` aman) | **`4.400 × 3.000 × 2.800`** | `512×512` `NMT_SateMalam_Prep_color.png` |
| 2 | **`NMT_SateMalam_Drink`** (`sate_malam` / `drink` / `MEJA MINUMAN`) | `sate_malam/NMT_SateMalam_Drink.blend` | `647.964` / `687.628` | **`3.816`** (`2.924` / `528` / `364`) | `0` / `0` / `0` | **`false`**: `_Meja`, `_Jar`, `_Isi` | **`4.000 × 4.615 × 2.600`** *(meja tepat `Y = 3.000`)* | `512` `_Meja_color.png`, `256` `_Jar_color.png`, `256` `_Isi_color.png` |
| 3 | **`NMT_WokApiMalam_Rack`** (`wok_api_malam` / `rack` / `RAK BAHAN & MANGKUK`) | `wok_api_malam/NMT_WokApiMalam_Rack.blend` | `534.348` / `571.416` | **`2.960`** | `0` / `0` / `0` | Tunggal (`true` aman) | **`5.600 × 4.135 × 2.400`** *(rak terbuka 2 tingkat)* | `512×512` `NMT_WokApiMalam_Rack_color.png` |
| 4 | **`NMT_WokApiMalam_Sauce`** (`wok_api_malam` / `sauce` / `MEJA SAUS & PLATING`) | `wok_api_malam/NMT_WokApiMalam_Sauce.blend` | `490.940` / `522.488` | **`1.952`** | `0` / `0` / `0` | Tunggal (`true` aman) | **`4.200 × 2.986 × 2.800`** *(meja `Y = 2.240`, depan lega)* | `512×512` `NMT_WokApiMalam_Sauce_color.png` |
| 5 | **`NMT_KedaiBoba_Pot`** (`kedai_boba` / `boba_pot` / `① PANCI BOBA`) | `kedai_boba/NMT_KedaiBoba_Pot.blend` | `786.988` / `814.712` | **`3.208`** (`2.300` / `908`) | `0` / `0` / `0` | **`false`**: `_Panci`, `_Tutup` | **`3.600 × 4.040 × 2.800`** *(panci `3.50`, tutup flush)* | `512` `_Panci_color.png`, `512` `_Tutup_color.png` |
| 6 | **`NMT_KedaiBoba_Topping`** (`kedai_boba` / `topping` / `③ TOPPING & SEAL`) | `kedai_boba/NMT_KedaiBoba_Topping.blend` | `510.076` / `562.276` | **`2.572`** | `0` / `0` / `0` | Tunggal (`true` aman) | **`4.200 × 3.220 × 2.400`** *(rel kuningan terbuka)* | `512×512` `NMT_KedaiBoba_Topping_color.png` |

*(Catatan: `exports/textures/NMT_SateMalam_Drink_color.png` versi draft sebelum split `_Meja/_Jar/_Isi` sudah dihapus agar folder tekstur bersih.)*

### 9.3 Panduan Impor 3D & Integrasi `CookingService` (Terintegrasi Sesi 25, cloud version `156`)
1. **Impor 6 `.fbx`** dari `assets/blender/exports/` via **Studio → Import 3D** (atau Open Cloud upload sebagai `Model` + `Image`):
   - **`Scale Unit = Stud`**, **`Scale Factor = 1`**, **`Invert Negative Faces = false`**, **`Anchored = true`**, **`CollisionFidelity = Box`**, **`Material = SmoothPlastic`**.
   - **`Merge Meshes = false`** wajib untuk **`NMT_SateMalam_Drink`** (`_Meja`, `_Jar`, `_Isi`) dan **`NMT_KedaiBoba_Pot`** (`_Panci`, `_Tutup`).
   - Simpan kanonik ke **`ServerStorage/AssetTemplates/Props/`** (Pivot `(0, 0, 0)` tengah-bawah).
2. **Swap `CookingService`** via `tryAttachStationMeshTemplate(stationPart, templateName)` (sudah memakai `PivotTo(bottomCFrame)` dan menyembunyikan box primitif):
   - **`NMT_SateMalam_Prep`:** `Right=-6.0, Forward=-5.0`, `Size=(4.4,3.0,2.8)`, `NMT_PrepStatusGui` `StudsOffset=(0,2.7,0)`, `MaxDistance=28`.
   - **`NMT_SateMalam_Drink`:** `Right=-6.0, Forward=+4.5`, `Size=(4.0,3.0,2.6)`. Set **`_Jar.Transparency = 0.42`**, **`_Jar.CanCollide = false`**, **`_Isi.CanCollide = false`** (`_Meja` tetap `100%` opak & `CanCollide = true`). Area atas datar kosong `X_rbx ∈ [+0.40, +2.00], Z_rbx ∈ [-1.30, +0.25]` **memuat mulus `NMT_Menu_EsLimun_A` (`ScaleTo(0.75)` → `0.829×0.905×0.603` di `(+1.28, 3.00, -0.45)`)**; puncak dispenser `4.615` aman `~0.68` stud di bawah dasar billboard `MEJA MINUMAN` (`StudsOffset Y = 4.6`, tengah `6.10`).
   - **`NMT_WokApiMalam_Rack`:** `Right=-0.5, Forward=-5.8`, `Size=(5.6,3.0,2.4)`. Tinggi rak terbuka `4.135` selaras siluet lama `CookingService` (`~4.3`) dan lega di bawah billboard `plotWorldOffset(0, 5.0, 0)`.
   - **`NMT_WokApiMalam_Sauce`:** `Right=-5.5, Forward=+2.8`, `Size=(4.2,3.0,2.8)`. Tiga botol saus keramik warna `Palette` di belakang + dek plating depan datar kosong.
   - **`NMT_KedaiBoba_Pot`:** `Right=0.0, Forward=-5.8`, `Size=(3.6,3.0,2.8)`. `_Tutup` (`min Y = 3.479`, duduk flush di bibir panci `3.500`, puncak `4.040 < 4.20` & lega di bawah billboard `plotWorldOffset(-1.2, 4.8, 0.8)`). Saat status `Brewing`/`Ready`, `_Tutup` dapat diangkat/dimiringkan untuk memperlihatkan kuah & mutiara boba di dalam `_Panci`!
   - **`NMT_KedaiBoba_Topping`:** `Right=+5.6, Forward=+0.5`, `Size=(4.2,3.0,2.4)`. Rel kuningan terbuka (tanpa atap krem penghalang), 3 wadah `Boba` / `Krim` / `Irisan Lemon` di sisi kanan pemain (`-X` Roblox) + mesin *cup sealer* di kiri pemain (`+X` Roblox) selaras tata letak primitif `CookingService` (`L1638-1642`).

> **Catatan tuning mobile Sesi 25 (di `CookingService`):** audit inset-aware menemukan overlap 17,1 px billboard counter dengan `StreetGoalBar` → `COUNTER SERAH` Y `5.2 → 3.6`; `MaxDistance` Rack `30 → 20`, Pot `30 → 20`, Dispenser `30 → 18`, Topping `30 → 20`. Hasil: 0 overlap di Galaxy A16 & iPhone 17 Pro pada 3 kamera gameplay (min gap 14,6 px / 8,6 px).

### 9.4 Render Preview Gelombang 4A (`24` PNG baru, total `68` PNG di `assets/blender/previews/`)
- `18` standar: `NMT_{SateMalam_Prep, SateMalam_Drink, WokApiMalam_Rack, WokApiMalam_Sauce, KedaiBoba_Pot, KedaiBoba_Topping}_{Front, Back, 3Q}.png`
- `2` uji state: `NMT_SateMalam_Drink_3Q_AlphaTest.png`, `NMT_KedaiBoba_Pot_3Q_LidOpen.png`
- `4` *Family Lineup*: `FamilyLineup_Drink_EsLimun.png`, `FamilyLineup_SateMalam.png`, `FamilyLineup_WokApiMalam.png`, `FamilyLineup_KedaiBoba.png`

### 9.5 Backlog Gelombang 4B (Belum Diproduksi)
- **Hero & Lingkungan:** `Gerbang Pasar` (multi-mesh rakitan, masing-masing `≤ 5.000` tri), `Panggung Festival` (multi-mesh), kanopi stripe lapak, tiang lampu tali, pohon, fasad rumah toko, bangku/meja makan pelanggan, dan **12 dekorasi koleksi** (lampion, balon cluster, dsb.).

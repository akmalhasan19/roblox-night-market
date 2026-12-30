# Blueprint Aset 2D UI — Night Market Tycoon (`guide/UI_2D_ASSET_PLAN.md`)

> Disusun sesuai standar **`roblox-ui`** pada **Sesi 31 (Gelombang 4B-2)**. Dokumen ini **100% non-destruktif**: **TIDAK** mengubah posisi, ukuran, hitbox, atau logika `HudController`, `TutorialController`, `ModalCursorController`, maupun `CameraModeController` Sesi 27–29. Seluruh aset di bawah menjadi daftar kerja siap eksekusi untuk **Sesi Khusus 2D UI Refresh**.

---

## 1. Standar Visual & Palet Warna (Sumber: `ReplicatedStorage/Shared/Palette`)

| Token Peran | Hex | Penggunaan di UI 2D |
|---|---|---|
| `WarmCream` | `#F5E6C8` | Latar panel modal, kartu resep, tombol sekunder, teks di atas gelap |
| `LanternRed` | `#E23B3B` | Tombol aksi utama (`Upgrade`/CTA), badge notifikasi, header pita festival |
| `DarkWood` | `#5A4632` | Stroke luar konsisten (`4–5 px`), bingkai kayu tiket, teks utama di krem |
| `Gold` | `#F2B33D` | Bingkai VIP/highlight, bintang/progres goal, ikon koin, aksen `Tab Active` |
| `LightWood` | `#8A6F4D` | Baris sub-header, tombol tab non-aktif, bingkai dalam kartu |
| `Charcoal` | `#2E2A26` | Scrim bayangan depth-stack, latar bar `StreetGoal`, teks tebal |
| `BulbLight` | `#FFD98A` | Glow halus ikon, teks sub-judul di atas kayu/gelap |
| `PlantGreen` | `#4E7A3A` | Indikator selesai / status aktif / tombol konfirmasi positif aman |

- **Font baku:** `FredokaOne` (judul/header/angka utama) & `GothamBold` (body/tombol/daftar resep) sesuai keterbacaan mobile `685×338` (Galaxy A16) & `750×381` (iPhone 17 Pro, `GuiInset 0×58 px`).
- **Stroke & Touch Target:** Stroke luar konsisten (`3 px` compact HUD, `4 px` modal), `ApplyStrokeMode = Contextual` untuk teks, seluruh tombol sentuh **`≥ 56 px`** (minimum aman `roblox-ui`).

---

## 2. Aset 2D Signage 4B-2 (Dibuat & Diupload pada Sesi 31)

| Nama File Lokal | Resolusi | Dipakai Pada | Isi & Catatan |
|---|---:|---|---|
| `assets/ui/signage_4b2/NMT_Sign_GerbangFestival.png` | `1024×256` | `Env_GerbangFestival_Papan` | **`PASAR MALAM • FESTIVAL RIA`** + border bohlam marquee emas |
| `assets/ui/signage_4b2/NMT_Sign_LoketTiket.png` | `512×160` | `Env_PosTiket_Papan` | **`TIKET / LOKET`** + aksen diamond emas |
| `assets/ui/signage_4b2/NMT_Sign_PapanMenu.png` | `512×768` | `Env_PapanMenu_Papan` | Poster papan kapur berisi **menu asli game** (`Sate Ayam`, `Sate Kambing`, `Jagung Bakar`, `Es Limun`, `Mie Goreng Wok`, `Pangsit Krispi`, `Teh Susu Boba`, `Teh Lampion Berry`) |

---

## 3. Inventaris HUD & Modal Eksisting + Rencana Replace 2D (`2D UI Refresh`)

*(Seluruh hitbox & atribut `Active`/`DisplayOrder`/`Modal` Sesi 27–29 wajib dipertahankan 1:1.)*

### A. Ikon 2D (`256×256`, RGBA transparan, border flood-fill via `roblox-ui/scripts/icon_cutout.py`)

| Prioritas | Key Aset | Elemen HUD / Modal | Gaya Visual | Resolusi Target | Status Saat Ini |
|---|---|---|---|---:|---|
| **P1** | `Icon_Koin` | `KoinChip` & tombol harga | Koin emas bergerigi dengan emboss lampion kecil | `256×256` (`@2x`) | Ada (`134427737055993`) — *opsional refresh shading* |
| **P1** | `Icon_Lampion` | `LampionChip` & `Festival` | Lampion kertas merah-emas bercahaya `#FFD98A` | `256×256` (`@2x`) | Ada (`135741673383825`) — *opsional refresh shading* |
| **P1** | `Icon_Upgrade` | Tombol `Upgrade` (`U`) | Panah naik emas + panci kecil dalam bingkai kayu | `256×256` | **Belum ada** (teks polos) |
| **P1** | `Icon_Menu` | Tombol `Menu` (`M`) | Buku menu cokelat + pita merah + sendok-sumpit | `256×256` | **Belum ada** (teks polos) |
| **P1** | `Icon_Helper` | Tombol `Helper` (`H`) | Celemek/topi koki krem + 2 siluet tangan co-op | `256×256` | **Belum ada** (teks polos) |
| **P2** | `Icon_Resep` | Tab `Resep` (`C`) & `Buku Resep` | Gulungan resep krem bersegel merah emas | `256×256` | **Belum ada** |
| **P2** | `Icon_Mode_Masak` | Chip `Mode: Masak` (`L`) | Spatula & bara emas hangat | `256×256` | **Belum ada** |
| **P2** | `Icon_Mode_Jalan` | Chip `Mode: Jalan-jalan` (`L`) | Sepatu/kamera sudut bebas krem-emas | `256×256` | **Belum ada** |
| **P2** | `Icon_Goal_Gong` | `StreetGoalBar` (`Goal x/y`) | Mini gong emas bulat berbingkai kayu | `256×256` | **Belum ada** |
| **P2** | `Icon_Shift_Clock` | `TopRightShiftBox` (`Shift x/5`) | Lonceng/jam pasar malam kayu-emas | `256×256` | **Belum ada** |
| **P3** | `Icon_Tutorial_Bulb` | Header `Tutorial Lapak` | Bohlam `#FFD98A` hangat + bintang kecil | `256×256` | **Belum ada** |
| **P3** | `Icon_New_Recipe` | Kartu `RESEP BARU!` | Pita bintang emas bertulis ikon kilau | `256×256` | **Belum ada** |
| **P3** | `Glyph_Close/Tick/Lock/Star` | Tutup modal, selesai quest, terkunci | **Digambar prosedural** via `roblox-ui/scripts/glyphs.py` | `256×256` | **Belum ada** |

### B. Panel & Tombol 9-Slice (`ScaleType = Slice`, `SliceScale = 0.5`, generated via `roblox-ui/scripts/nineslice.py`)

| Prioritas | Key Aset | Resolusi Source | `SliceCenter` (`@2x`) | Pemakaian | Catatan |
|---|---|---:|---|---|---|
| **P1** | `Slice_Panel_Ticket_Main` | `256×256` | `[48,48,208,208]` | `UpgradeModal`, `MenuModal`, `HelperModal`, `LapakModal`, `Tutorial`, `BukuResep` | Ada (`106217048352901`); tambah versi header pita festival opsional |
| **P1** | `Slice_Button_Primary` | `128×128` | `[28,28,100,100]` | CTA beli/mulai masak/klaim | Ada (`98387974940606`) |
| **P1** | `Slice_Button_Secondary` | `128×128` | `[28,28,100,100]` | Tombol `Tutup`, `Nanti`, `Terima`, `Muat Ulang` | Ada (`106733009740586`) |
| **P1** | `Slice_Button_Danger` | `128×128` | `[28,28,100,100]` | `Keluarkan`, `Tolak`, `STOP! BERHENTI` | Ada (`97451691695178`) |
| **P2** | `Slice_HUD_Chip_Wood` | `128×64` | `[24,18,104,46]` | `KoinChip`, `LampionChip`, `TopRightShiftBox`, `ModeChip` | **Baru** — pinggiran kayu bevel + garis dalam emas |
| **P2** | `Slice_Card_Recipe_New` | `128×128` | `[28,28,100,100]` | Kartu `RESEP BARU!` + highlight `BARU` | **Baru** — aksen sudut tiket merah-emas |
| **P2** | `Slice_Bar_StreetGoal_Fill` | `128×64` | `[20,20,108,44]` | Isi progres `StreetGoalBar` | **Baru** — gradien emas→krem berkilau halus |
| **P3** | `Pattern_Ticket_Grain` | `256×256` | Tileable (`opacity 0.05`) | Overlay kertas hangat di panel modal | Via `roblox-ui/scripts/patterns.py` |

---

## 4. Urutan Eksekusi Sesi Khusus `2D UI Refresh`
1. Jalankan `roblox-ui/scripts/glyphs.py` & `nineslice.py` untuk paket **P1–P2** (`Icon_Upgrade`, `Icon_Menu`, `Icon_Helper`, `Icon_Resep`, `Icon_Mode_*`, `Slice_HUD_Chip_Wood`, `Slice_Card_Recipe_New`, `Slice_Bar_StreetGoal_Fill`).
2. Render preview komposit dengan `ui_build.py` + validasi `verify_ui.py` (`touch_target ≥ 44 pt`, `text_fit`, `drawn_inset`, `hud_cover ≤ 20%`, `GuiInset 58 px`).
3. Upload sebagai **`Image`** (bukan `Decal`), daftarkan ke `ReplicatedStorage/Shared/UiAssetIds.luau` dengan fallback warna `Palette`.
4. Swap visual di `HudController` & `TutorialController` **tanpa menyentuh** `DisplayOrder`, `Active`, `Modal`, maupun handler klik Sesi 27–29.
5. Audit visual & klik nyata di Galaxy A16 + iPhone 17 Pro + Desktop (`ActiveSkins` 100%, `ClientErrors = 0`).

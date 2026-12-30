# Night Market Tycoon — Spesifikasi UI Kit "Tiket Karnaval" (Pilot Sesi 18)

> Status: **Pilot Pipeline** (Sesi 18, 28 Des 2026) · Tidak mengubah tampilan fallback Studio sebelum pemilik proyek mengunggah sprite ke Roblox Asset Manager.
> Sumber warna tunggal: `ReplicatedStorage/Shared/Palette` (0 hue di luar kamus, 0 gacha).

## 1. File Figma & Status Kemampuan MCP

- **File Figma:** [NMT — UI Kit Tiket Karnaval (Pilot Sesi 18)](https://www.figma.com/design/bjmWor0LGJyNtphwMPmBiO) (`fileKey: bjmWor0LGJyNtphwMPmBiO`)
- **Halaman:**
  - Page 1 (`0:1`): `01 — Tokens & UI Kit` (node root `2:2`, `1155×747`) — Swatches, 14 komponen reusable, & export master 9-slice tanpa teks.
  - Page 2 (`1:2`): `02 — Mockups Mobile` (node root `2:161`, `1580×860`) — Mockup `HUD Normal` (Galaxy A16 & iPhone 17 Pro), Modal `Toko`, dan Modal `Helper`.
- **Preview lokal:**
  - `assets/figma/previews/01_UIKit_TiketKarnaval.png`
  - `assets/figma/previews/02_Mockups_Mobile.png`
  - `assets/figma/previews/03_9Slice_ContactSheet_2x.png`
- **Asal ekspor PNG (`assets/figma/exports/` — 30 file, 15 sprite × `@1x` & `@2x`):**
  - **12/13 sprite `@1x`** diunduh langsung dari Figma MCP `download_assets` (`Icon_Koin@1x`, `Icon_Lampion@1x`, `Slice_Panel_Ticket_Main@1x`, `Slice_Button_*@1x`, `Slice_Tab_*@1x`, `Slice_Card_*@1x`, `Slice_Toast_Recap@1x`).
  - Pada panggilan `download_assets` ke-13 (`Slice_Badge_Notification`), akun Figma plan **Starter** (`seat: View`, `tier: starter`) mencapai batas rate-limit MCP tool calls. Oleh karena itu `Slice_Badge_Notification@1x.png`, `Slice_Bar_StreetGoal_Track@1x.png`, `Slice_Pill_Carry@1x.png`, serta seluruh **15 file `@2x`** dirender secara deterministik lokal menggunakan Python Pillow `13.0.0` (4× supersampling LANCZOS) yang menyamai 1:1 geometri, warna `Palette`, ketebalan stroke, dan radius sudut master Figma.
- **Catatan minor preview Figma (tidak memengaruhi sprite ekspor tanpa teks):** di papan showcase Page 1, teks contoh `"Lampion: 14"` sedikit menyentuh batas kanan chip `118 px` dan subjudul `"Panel reusable 9-slice (Rect 24,24,104,104)"` terpotong ringan di kartu demo `240 px`; di Mockup 1A, anotasi teks `Guard: ShiftRecapToast` melintasi tepi atas garis lingkaran `Thumb` (elemen HUD nyata tetap bebas overlap). Tidak ada perbaikan ulang di Figma karena rate-limit Starter plan.

## 2. Token Warna (dari `ReplicatedStorage/Shared/Palette`)

| Token Figma | Variabel `Palette` | Hex | Peran UI |
|---|---|---|---|
| `core/warm-cream` | `Palette.Colors.WarmCream` | `#F5E6C8` | Bidang dalam panel tiket, tombol sekunder, teks di atas merah/kayu gelap |
| `core/lantern-red` | `Palette.Colors.LanternRed` | `#E23B3B` | CTA utama, tombol bahaya (`Keluarkan`/`Tolak`), badge `1`, stripe kanopi |
| `core/dark-wood` | `Palette.Colors.DarkWood` | `#5A4632` | Bingkai luar panel, `HelperRequestCard`, tombol sekunder gelap |
| `core/gold` | `Palette.Colors.Gold` | `#F2B33D` | Tab aktif, stroke CTA utama/kartu Helper, ikon `Koin`, bar `Street Goal` |
| `derived/light-wood` | `Palette.Colors.LightWood` | `#8A6F4D` | Sub-teks sekunder, catatan kaki |
| `derived/charcoal` | `Palette.Colors.Charcoal` | `#2E2A26` | Teks utama di atas krem, track `Street Goal`, overlay modal |
| `derived/warm-asphalt` | `Palette.Colors.WarmAsphalt` | `#3B3835` | Latar mockup dunia malam |
| `derived/bulb-light` | `Palette.Colors.BulbLight` | `#FFD98A` | Highlight pusat koin & inti cahaya lampion |
| `derived/plant-green` | `Palette.Colors.PlantGreen` | `#4E7A3A` | Status sukses (`QuestReadyDot`, tombol `Dimiliki`/`Terklaim`) |
| `derived/muted-cream` | `WarmCream:Lerp(LightWood, 0.25)` | `#DAC8A9` | State tombol nonaktif (`Segera Hadir`) — selaras `HudController` |

## 3. Skala Tipografi (Figma → Roblox Studio)

| Text Style Figma | Font Figma | Ukuran / LH | Mapping Roblox (`Enum.Font`) | Kegunaan |
|---|---|---|---|---|
| `NMT/Display/Header` | `Fredoka One Regular` | 18 / 22 px | `Enum.Font.FredokaOne` | Judul utama banner / header besar |
| `NMT/Display/ModalTitle` | `Fredoka One Regular` | 15 / 19 px | `Enum.Font.FredokaOne` | Judul modal (`Toko`, `Co-op Helper`, dll.) |
| `NMT/Title/Item` | `Montserrat Bold` | 13 / 16 px | `Enum.Font.GothamBold` | Nama item, label tombol utama |
| `NMT/Currency/Value` | `Montserrat Bold` | 15 / 18 px | `Enum.Font.GothamBold` | Angka `Koin` & `Lampion` |
| `NMT/Body/Default` | `Montserrat Medium` | 11 / 14 px | `Enum.Font.GothamMedium` | Deskripsi 1–2 baris, sub-teks |
| `NMT/Micro/Badge` | `Montserrat Bold` | 10 / 12 px | `Enum.Font.GothamBold` | Badge `1`, label bar `Street Goal`, tab kecil |

*(Catatan: `Gotham` bukan font bawaan Figma cloud sehingga `Montserrat` dipakai sebagai proxy metrik terdekat; di Roblox tetap memakai `Enum.Font.GothamMedium` / `GothamBold` & `FredokaOne`.)*

## 4. Tabel Sprite 9-Slice, `SliceCenter`, & Ukuran Target

Gunakan **`@2x`** untuk unggahan utama ke Roblox Asset Manager (tetap ultra-ringan: 1,4–14,6 KB/file!) agar tajam di layar ponsel DPR tinggi, dan **`ScaleType = Enum.ScaleType.Slice`**.

| Sprite (`assets/figma/exports/`) | Dimensi `@1x` / `@2x` | `SliceCenter` (`@1x`) | `SliceCenter` (`@2x` — rekomendasi) | `SliceScale` | Target Ukuran & Padding Aman |
|---|---|---|---|---|---|
| `Slice_Panel_Ticket_Main` | `128×128` / `256×256` | `Rect.new(24, 24, 104, 104)` | `Rect.new(48, 48, 208, 208)` | `0.5` (untuk `@2x`) | Modal `475×276` (Galaxy) / `480×319` (iPhone), pad `(8,8,12,12)` |
| `Slice_Card_Inner` | `64×64` / `128×128` | `Rect.new(12, 12, 52, 52)` | `Rect.new(24, 24, 104, 104)` | `0.5` | Kartu info/baris modal, pad `(4,4,8,8)` |
| `Slice_Button_Primary` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | CTA utama `>=104×56 px`, pad `(6,6,8,8)` |
| `Slice_Button_Secondary` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | `Tutup`/`Pakai`/`Terima`, `>=72×56 px` |
| `Slice_Button_Danger` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | `Keluarkan`/`Tolak`, `>=92×56 px` |
| `Slice_Button_Disabled` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | `Segera Hadir` / `Menunggu...`, `>=92×56 px` |
| `Slice_Tab_Active` | `64×64` / `128×128` | `Rect.new(12, 12, 52, 52)` | `Rect.new(24, 24, 104, 104)` | `0.5` | 6 tab dinamis `73–75×44 px` |
| `Slice_Tab_Inactive` | `64×64` / `128×128` | `Rect.new(12, 12, 52, 52)` | `Rect.new(24, 24, 104, 104)` | `0.5` | 6 tab dinamis `73–75×44 px` |
| `Slice_Card_HelperRequest` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | `244×90 px` di `(8,46)`, pad `(4,4,6,6)` |
| `Slice_Toast_Recap` | `64×64` / `128×128` | `Rect.new(14, 14, 50, 50)` | `Rect.new(28, 28, 100, 100)` | `0.5` | `340×44 px` di `(8,62)` (antre saat HelperCard aktif) |
| `Slice_Bar_StreetGoal_Track` | `64×32` / `128×64` | `Rect.new(10, 10, 54, 22)` | `Rect.new(20, 20, 108, 44)` | `0.5` | `195×24 px` di `(260,8)` |
| `Slice_Pill_Carry` | `64×36` / `128×72` | `Rect.new(18, 12, 46, 24)` | `Rect.new(36, 24, 92, 48)` | `0.5` | `240×34 px` bawah-tengah |
| `Slice_Badge_Notification` | `48×48` / `96×96` | `Stretch` / `Fit` (lingkaran) | `Fit` (bukan 9-slice) | — | `22×22 px` kanan-atas tombol `Helper` |
| `Icon_Koin` | `64×64` / `128×128` | `Fit` (ikon bulat) | `Fit` | — | `18–22 px` (ramah buta warna: bulat) |
| `Icon_Lampion` | `64×64` / `128×128` | `Fit` (ikon lonjong) | `Fit` | — | `18–22 px` (ramah buta warna: lonjong) |

## 5. Safe-Zone Mobile (`GuiInset 0×58`)

- **Galaxy A16 (Landscape):** viewport `685×338` → area efektif GUI `685×280`.
  - `TopLeftChips`: `(8, 8) 244×34` · `HelperRequestCard`: `(8, 46) 244×90` · `ShiftRecapToast`: `(8, 62) 340×44` *(ditunda otomatis di antrean selama `HelperRequestCard` tampil)*
  - `StreetGoalBar`: `(260, 8) 195×24`
  - `TopRightShiftBox`: `(463, 8) 214×48` · `ManagementButtons`: `(451, 62) 226×56` (`Badge 1` di pojok kanan atas `Helper`)
  - Modal maksimum: `475×276` (padding dalam `ScrollingFrame`: atas `2`, bawah `8`, kiri `2`, kanan `6` → sudut bawah `Keluarkan` & stroke kanan `BuyButton`/`Ajukan Jadi Helper` utuh).
- **iPhone 17 Pro (Landscape):** viewport `750×381` → area efektif GUI `750×323`.
  - Margin tambahan kanan/bawah nyaman untuk `ManagementButtons` (`x=516`), `JumpButton` (`655..725`), dan `ThumbstickStart` (`29..103`).

## 6. Checklist Upload Manual ke Roblox Asset Manager (sebelum Sesi 19)

1. Buka Roblox Studio → place **Night Market Tycoon** (`110209085425031`) → **View → Asset Manager → Images → Bulk Import**.
2. Unggah **15 file `@2x.png`** dari `assets/figma/exports/`:
   - [ ] `Slice_Panel_Ticket_Main@2x.png`
   - [ ] `Slice_Card_Inner@2x.png`
   - [ ] `Slice_Button_Primary@2x.png`
   - [ ] `Slice_Button_Secondary@2x.png`
   - [ ] `Slice_Button_Danger@2x.png`
   - [ ] `Slice_Button_Disabled@2x.png`
   - [ ] `Slice_Tab_Active@2x.png`
   - [ ] `Slice_Tab_Inactive@2x.png`
   - [ ] `Slice_Card_HelperRequest@2x.png`
   - [ ] `Slice_Toast_Recap@2x.png`
   - [ ] `Slice_Bar_StreetGoal_Track@2x.png`
   - [ ] `Slice_Pill_Carry@2x.png`
   - [ ] `Slice_Badge_Notification@2x.png`
   - [ ] `Icon_Koin@2x.png`
   - [ ] `Icon_Lampion@2x.png`
3. Tunggu moderasi Roblox selesai (status hijau / tidak diblokir).
4. Salin masing-masing `rbxassetid://<angka>` ke modul `ReplicatedStorage/Shared/UiAssetIds` (dibuat di Sesi 19 atau diisi di template kosong), lalu pasang `ImageLabel`/`ImageButton` dengan `SliceCenter` `@2x` dan `SliceScale = 0.5` — tetap pertahankan fallback warna solid bila ID bernilai `""` / belum dipasang.

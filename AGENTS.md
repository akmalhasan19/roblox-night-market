# Aturan proyek: Night Market Tycoon (Roblox, Luau)

## Prinsip
- Server-authoritative. Klien hanya meminta; server memvalidasi semuanya.
- Semua perubahan Koin/Lampion hanya lewat `EconomyService`.
- Gunakan `--!strict` dan tipe eksplisit di modul inti.
- Satu service = satu tanggung jawab. Tidak ada logika uang di klien.
- Jangan yield di loop panas. Gunakan `task.spawn`/`task.wait` dengan hati-hati.

## Data
- Struktur data pemain di `ReplicatedStorage/Shared/Types`. Selalu ada `Version` + migrasi.
- Muat sekali, simpan berkala + saat keluar + saat pembelian + `BindToClose` (paralel).
- Gagal muat = profil error, JANGAN simpan balik.
- `ProcessReceipt`: cek data termuat → cek `PurchaseId` → beri + catat + simpan → `PurchaseGranted` hanya jika tersimpan.

## Remote
- Validasi tipe, rentang, kepemilikan, jarak, cooldown. Rate-limit per pemain.

## Co-op & izin
- Peran (`Owner` | `Helper` | `Visitor`) diputus sepenuhnya di server oleh `PlotService.GetRole(player, plot)`. Klien TIDAK boleh mengirim peran.
- `Helper` boleh membantu masak/sajikan. DILARANG bagi `Helper`: upgrade, kelola menu, ubah layout, prestige (Festival), dan shop (selaras UI-Guide 4.8: aksi manajemen lapak hanya milik `Owner`).
- Upah `Helper` di-mint oleh `EconomyService`, NEVER dipotong dari saldo `Owner`.
- `CookingService` wajib memvalidasi peran + jarak pemain ke plot + rate-limit per pemain.
- Maksimal 2 `Helper` per plot (`Config.MAX_HELPERS_PER_PLOT`). Wajib sanity check koin/detik di server (Blueprint 6.6).

## Aset 3D, Penamaan, & Budget Geometri
- **Konvensi nama:** `NMT_<Kategori>_<Objek>_<Varian>` (contoh: `NMT_Lapak_AtapStripe_A`, `NMT_Menu_Sate_A`, `NMT_Deko_BalonCluster_A`). Satu aset = satu tujuan; varian warna dicatat dengan huruf akhir.
- **Budget segitiga (tri):**
  - Prop kecil (alat masak, dekorasi, makanan): `200–1.500` tri.
  - Modul lapak (dasar, meja, atap, kompor): `≤ 3.000` tri per mesh.
  - Bangunan latar dan struktur besar: `≤ 5.000` tri per mesh.
  - Batas absolut: `≤ 10.000` tri per mesh. Jika struktur butuh lebih (mis. gerbang, panggung), rakit dari beberapa mesh yang masing-masing di bawah batas.
- **Skala & performa:** Acuan avatar R15 (5,40 stud, preset Consistent Gameplay), `StreamingEnabled` aktif, mesh statis di-anchor dengan collision sederhana (Box/Cylinder).

## Kamus Warna NMT (Sumber Tunggal)
Sumber kode: `ReplicatedStorage/Shared/Palette`.

| Peran | Hex | Dipakai untuk | Material Roblox |
|---|---|---|---|
| Krem hangat | `#F5E6C8` | Sisi terang kanopi stripe, terpal, latar papan nama | `SmoothPlastic` / `Fabric` |
| Merah lampion | `#E23B3B` | Stripe kanopi, badan lampion, bunting, aksen gerbang | `Fabric` / `SmoothPlastic` |
| Kayu gelap | `#5A4632` | Tiang, rangka lapak, meja, bangku | `WoodPlanks` / `Wood` |
| Emas | `#F2B33D` | Bohlam marquee (Neon), bingkai papan nama, aksen VIP | `Neon` / `Metal` |
| Kayu muda (turunan) | `#8A6F4D` | Lantai lapak, krat, papan menu | `WoodPlanks` |
| Arang (turunan) | `#2E2A26` | Rangka gelap, roda, kompor | `Metal` / `SmoothPlastic` |
| Aspal hangat (turunan) | `#3B3835` | Jalan pasar | `Concrete` |
| Cahaya bohlam (turunan) | `#FFD98A` | Semua sumber cahaya kecil | `Neon` |
| Hijau tanaman (turunan) | `#4E7A3A` | Dedah pohon, kotak bunga | `Grass` / `SmoothPlastic` |

- Langit malam ditangani `Atmosphere`, bukan warna mesh.
- Tabel di atas adalah satu-satunya sumber warna; jika butuh warna baru, turunkan dari empat warna inti (Krem hangat, Merah lampion, Kayu gelap, Emas), jangan menambah hue baru sembarangan.

## Pagar Anti-Scope-Creep (MVP)
- Tata letak stasiun per booth terkunci (preset); tidak ada fitur bebas geser posisi stasiun di MVP.
- Maksimal 1 `ProximityPrompt` per stasiun racik/topping (gunakan panel tombol pilihan besar `>=56 px`, jangan menumpuk prompt per bahan).
- Semua mekanik timing/presisi wajib punya grace window minimal `1,0–1,5` detik agar ramah latensi HP.
- Saat co-op aktif (Minggu 5), `Owner` wajib punya aksi cepat **"Keluarkan Helper"** (anti-griefing halus).

## Larangan
- Tidak ada R6 (wajib R15 Only).
- Tidak ada logika uang di klien.
- Tidak ada item acak berbayar.
- Tidak ada reward feed video.
- Jangan menyalin aset/kode dari game lain. Cek semua skrip dari Creator Store.

## Cara kerja
- Tulis rencana singkat sebelum kode. Satu fitur per sesi. Jalankan playtest + baca console.
- Setelah selesai: ringkas perubahan, risiko, dan cara mengetesnya.

## Standar Permanen — 5 Skill Wajib (Mulai Sesi 31)
Semua pembuatan aset 3D (prop kecil hingga layout map), tekstur, pencahayaan, dan aset 2D/UI (tombol, ikon, panel, badge, signage) **WAJIB** menggunakan 5 skill lokal berikut:
1. `C:\Users\yourlilsan\.agents\skills\roblox-texture-gen` — generasi/upload seluruh tekstur 3D/PBR/permukaan (dilarang memakai/menimpa atlas lama `125391751330213`).
2. `C:\Users\yourlilsan\.agents\skills\roblox-map` — denah map, zonasi, `AttractionPads`, batas pagar, framing horizon, dan verifikasi `prove.py`.
3. `C:\Users\yourlilsan\.agents\skills\roblox-lighting` — atmosfer malam, `ClockTime`, sky/fog/bloom, dan budget lampu ramah mobile (`Shadows = false`).
4. `C:\Users\yourlilsan\.agents\skills\roblox-3d-model` — seluruh aset 3D (`1 unit Blender = 1 stud Roblox`, `Unit = Stud`, `Merge Meshes = false`, `0` loose/non-manifold/boundary).
5. `C:\Users\yourlilsan\.agents\skills\roblox-ui` — seluruh aset 2D UI (tombol, ikon, badge, frame 9-slice, signage 2D).

Jika instruksi di dalam skill bertentangan dengan arsitektur terverifikasi proyek (`ModalCursorController`, `CameraModeController`, `204` prompt, `DataService`, elevasi `0.60/1.00/1.35`, target **Galaxy A16 ≥30 FPS**), pertahankan keselamatan & constraint proyek lalu catat penyesuaiannya secara transparan di laporan.

## Pipeline Upload 3D Wajib (Permanen Mulai Sesi 32)
**DILARANG** menandai aset `.fbx` sebagai `PENDING_UPLOAD` hanya karena `ROBLOX_API_KEY` kosong. Semua upload aset 3D wajib memakai jalur MCP otomatis berikut:
1. Upload `.fbx` lokal via `mcp_Roblox_Studio.open_cloud_invoke` dengan `contentType: "model/fbx"` *(BUKAN `application/octet-stream` yang memicu HTTP 400 `INVALID_ARGUMENT`)*.
2. Tunggu status `Approved`, lalu masukkan ke `ServerStorage/AssetTemplates/Environment/` via `mcp_Roblox_Studio.insert_asset`.
3. Normalisasi via `mcp_Roblox_Studio.execute_luau`: pastikan `scale = 1`, mesh tidak tergabung (`Merge Meshes = false`), `WorldPivot` & bottom-center presisi (atau `HubPivot` untuk aset berputar seperti roda Bianglala), `Anchored = true` untuk part statis, dan cocokkan suffix nama part secara presisi saat mengatur `CanCollide` (mis. gunakan `_Papan$` agar `_Rangka` tetap collidable).
4. Catat status `isPackage: true` (perbaikan lokal hanya mengubah salinan place, bukan aset upload asli) dan verifikasi ulang bahwa properti normalisasi bertahan setelah `save_place`.

## Target place
- Proyek ini HANYA boleh menulis ke place "Night Market Tycoon".
- Sebelum operasi tulis apa pun: panggil list_roblox_studios, konfirmasi
  studio_id yang benar, dan sebutkan nama place-nya di respons.
- Jika place target tidak ditemukan atau ada place lain yang aktif:
  BERHENTI dan tanya pemilik proyek. Jangan pernah menebak studio_id.
- Dilarang menyentuh place lain (mis. GraceRunway) dalam bentuk apa pun.

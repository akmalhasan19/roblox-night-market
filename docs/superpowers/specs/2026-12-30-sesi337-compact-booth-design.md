# Sesi 33.7 — Compact Active Booth Shell & WorkCenter Orientation

Status: **Disetujui untuk implementasi**  
Tanggal: 2026-12-30  
Target: `Night Market Tycoon` (`placeId 110209085425031`)

## Intent

Membuat 12 lapak aktif terasa ringkas dan hangat seperti `NMT_Env_LapakBazar`, menutup jalan utama yang terlalu lebar, dan memastikan seluruh sisi fungsional stasiun non-counter menghadap pemain di `WorkCenter`.

## Goals

- Satu cangkang modular `NMT_Env_LapakAktif_Shell` untuk hingga 6 jenis lapak.
- Layout stasiun data-driven dengan slot tetap dan orientasi individual menuju `WorkCenter`.
- Jalan utama lebih padat tanpa mengganggu dua avatar R15 berpapasan atau antrean NPC.
- Ruang kerja mendukung Owner + 2 Helper (3 R15) sesuai batas co-op proyek.
- Kontrak visual/marquee tetap tersinkron dari `CookingService.SetupPlot`.

## Non-goals

- Tidak membangun `4B-4`, tidak mengaktifkan 48 gondola, tidak mengubah ekonomi/katalog, tidak memulai UI refresh atau cutscene.
- Tidak menghapus 5 `LapakBazarSW`, 5 meja SW, atau aset lama secara permanen.
- Tidak menambah `ProximityPrompt`; target tetap `TOTAL_PROMPTS = 204` (`72/72/60`).

## Constraints

- Shell ≤900 tri; atap/valance/lampion/tiang dekoratif tipis `CanCollide=false`, `CastShadow=false`.
- R15 5.40 stud; ruang kerja bersih total minimal 3.5–4.0 stud; pintu masuk ≥4.5 stud.
- Ruang kerja harus cukup untuk 3 R15 (Owner + 2 Helper), dengan 3.5–4.0 stud sebagai clear zone total, bukan clearance per avatar.
- Semua stasiun non-counter: `dot(stationFront, normalized(WorkCenter-stationPos)) ≥ 0.70`.
- Counter tetap menghadap keluar ke pelanggan.
- `PointLight ≤17`, `Shadows=false`, `SpotLight=0`, `SurfaceLight=0`.
- Backup lokal v205 wajib dibuat manual sebelum eksekusi cloud.

## Approaches

1. **Rotasi seragam ke `plotLook`** — ditolak; terbukti membuat 8 dari 12 stasiun gagal dot-product.
2. **Shell minimal 14.2 stud** — ditolak sebagai standar; grill 7.2 stud dan pintu masuk R15 membuat clearance terlalu sempit.
3. **Slot cardinal modular + `lookAt(WorkCenter)`** — dipilih; footprint tetap axis-aligned untuk slot utama, ruang kerja jelas, dan jenis lapak baru cukup mengisi slot.
4. **Mempertahankan 3 antrean depan menuju koridor** — ditolak setelah plot dipersempit; slot 3 lawan hanya berjarak pusat 2.2 stud dan akan bertabrakan.

## Design

### 1. Coordinate contract

- `R` = `plotRight` (sepanjang jalan), `F` = `plotLook` (menuju koridor).
- `WorkCenter = (R=0, F=0)`, sama dengan spawn plot.
- Front fungsional mesh = lokal `-Z`.
- Untuk stasiun non-counter, `CFrame.lookAt(stationPos, workCenterPos)`; karena front lokal `-Z`, dot menjadi 1 secara konstruksi dan tetap diaudit dari mesh aktual.

### 2. Shell

- Nama template: `NMT_Env_LapakAktif_Shell`.
- Ukuran: **W=16.5 × D=12.5 × H=12.0 stud**.
- Pusat shell relatif plot: **R=-0.25, F=-0.05**.
- Tepi shell: `R=[-8.5, 8.0]`, `F=[-6.3, 6.2]`.
- Pivot bottom-center di lantai plot; rotasi mengikuti `plotLook`.
- Pintu masuk belakang-kiri dengan clear width ≥4.5 stud setelah tiang/frame.
- Marquee depan memakai nama bagian `_Papan`, `_Atap`, `_Valance`, dan `SignGui_Front.Graphic` agar kontrak sinkron `CookingService` dapat dipertahankan.
- Kanopi lama `Kanopi_01..12` diarsipkan ke `ServerStorage/AssetTemplates/Archive_S32/`, bukan dihapus; shell baru memakai nama `Kanopi_01..12`.

### 3. Station slots

Dimensi `W` = lebar mesh lokal X, `D` = kedalaman mesh lokal Z.

| Slot | Posisi | Orientasi | Akibat |
|---|---|---|---|
| `BACK` | `R=0`, `F=-6.3 + D/2` | `lookAt(WorkCenter)` | Back edge `F=-6.3`; hanya untuk `D≤2.8` agar front ≤-3.5 |
| `LEFT` | `R=-(3.5 + D/2)`, `F=0` | `lookAt(WorkCenter)` | Front edge `R=-3.5` |
| `RIGHT` | `R=+(3.5 + D/2)`, `F=0` | `lookAt(WorkCenter)` | Front edge `R=+3.5` |
| `FRONT_LEFT` (opsional slot ke-4) | `R=-6.0`, `F=4.0` | `lookAt(WorkCenter)` | Hanya untuk booth 4-station; prover clearance wajib |
| `TRASH` default | `R=-6.0`, `F=4.0` | `lookAt(WorkCenter)` | Footprint 1.9×1.9; mudah dijangkau dari WorkCenter |
| `COUNTER` | `R=3.0`, `F=4.5` | `lookAt(counterPos + plotLook)` | Tetap menghadap pelanggan |

Ruang kerja pusat yang dijamin: sekitar `R=[-3.5,3.5]`, `F=[-3.5,3.0]` (**7 × 6.5 stud**), cukup untuk 3 R15 dan wajib dibuktikan dengan walk test.

Jika slot ke-4 `FRONT_LEFT` dipakai, tong sampah dipindah ke `BACK_RIGHT (R=6.0,F=-4.0)` dan aksesnya wajib lulus walk test.

### 4. Catalog mapping saat ini

| Booth | BACK | LEFT | RIGHT | TRASH |
|---|---|---|---|---|
| `sate_malam` | `grill` | `prep` | `drink` | default |
| `wok_api_malam` | `rack` | `wok` | `sauce` | default |
| `kedai_boba` | `boba_pot` | `dispenser` | `topping` | default |

Template kosong untuk jenis lapak #4–#6 akan menambah mapping slot tanpa mengubah dimensi shell atau lebar koridor.

### 5. Plot dan koridor

- Plot kiri `01..06`: `X=-14`; plot kanan `07..12`: `X=+14`; Z tidak berubah.
- `NMT_Greybox_SpawnLocation` ikut ke `X=-14` agar `spawnLocalXZ` tetap zero.
- `NMT_Greybox_Plot01_Counter` ikut ke `X=-9.5` (`Z=-21`, `Y=2.85`); counter lain diturunkan dari anchor.
- Hasil geometris: jarak bibir counter **16 stud**, celah dek **12 stud**.
- Belokan kiri/kanan, `StreetGoal`, planter, dan lampu tali disinkronkan setelah walk test.

### 6. Queue geometry (revisi wajib)

- `CustomerService` saat ini menempatkan 3 slot pertama menuju koridor (`Config.CUSTOMER_MAX_QUEUE=3`), yang tidak kompatibel dengan koridor compact.
- Desain baru: **hanya slot 1 menuju koridor**; slot 2–6 menyusuri jalan ke arah **`-counterRight`**, dengan spacing tetap 2.8 stud.
- Slot 2–6 tetap berada di dalam dek plot sendiri; simulasi menunjukkan jarak minimum ke dek plot asing **3 stud** dan pasangan slot lintas plot minimum **12 stud**.
- Slot 1 lawan: jarak X **13.4 stud**, jarak Euclidean pasangan baris **14.68 stud**; clear antara body NPC 1.8 stud sekitar **11.6 stud**.
- Perubahan ini tidak mengubah `Config.CUSTOMER_MAX_QUEUE`, jumlah 6 slot per plot, ekonomi, atau katalog.

### 7. Camera, billboard, lighting

- FPV Masak memakai zoom 0.5 pada avatar; tidak ada anchor FPV terpisah. WorkCenter yang kosong menjadi anchor efektif.
- Billboard mengikuti tinggi bbox mesh; bottom ≥6.0 dan top ≤11.0 stud agar tidak terpotong valance.
- Lampu tali tetap `Y≈12.8–14.5`, di atas shell 12.0 stud.

## Verification gates

- `RunUnitTest(nil,21)`: 138/138 PASS; pool self-test true.
- `TOTAL_PROMPTS=204`, `dupKeys=0`, tanpa overlap hitbox.
- Tabel dot aktual untuk semua stasiun 3 katalog ×12 plot; semua non-counter ≥0.70.
- Audit 72 queue slot: tidak ada slot di dek plot asing, tidak ada tabrakan antrean lawan.
- `MAIN_STREET_WALK_TEST`, `BOOTH_ENTRY_AND_COOK_TEST` dengan 3 R15, FPV, dan turn tests lulus.
- Screenshot masuk `assets/studio_checks/sesi-33-7/`; save cloud versi baru hanya setelah semua gate lulus.

## Open items untuk builder check

1. Detail part/pivot Blender shell dan pembuktian ≤900 tri.
2. Dampak pergeseran `SpawnLocation` dan counter `Plot_01` terhadap unit test.
3. Penempatan tong sampah pada template booth 4-station di masa depan.

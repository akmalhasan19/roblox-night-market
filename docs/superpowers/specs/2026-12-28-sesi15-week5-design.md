# Desain Sesi 15 — Polish visual & penyelesaian Minggu 5

Status: **DRAFT — menunggu persetujuan pemilik pada 28 Desember 2026**.

## Intent

Menutup tiga bug visual hasil playtest Sesi 14 dan melengkapi Minggu 5 dengan Quest Harian, Kunjungan/Tip antar-pemain, serta Festival/Prestige yang server-authoritative, aman untuk data lama, dan nyaman dipakai di ponsel.

## Target dan batas

- Place satu-satunya: **Night Market Tycoon** (`placeId: 110209085425031`, `studio_id: a538cdf0-ce5b-4bdb-984e-1b9338fa9909`), baseline pasca-Sesi 14 / cloud v77.
- Semua pengujian, probe, dan tangkapan layar memakai `Bootstrap.Disabled = true` + mock terisolasi. Dilarang Play `Mode=DataStore` dan mutasi saldo cloud mana pun, termasuk `UserId=164191905`.
- Tidak mengubah `Workspace/Greybox`, kurva `UpgradeCatalog`, konstanta `OFFLINE_*`, payout Helper (`+15%` Owner / `40%` mint Helper minimum `5`), atau 10 menu MVP.
- Warna hanya dari `ReplicatedStorage/Shared/Palette`.
- Tidak membangun `ShopService`, `ProcessReceipt`, `AnalyticsService`, aset Blender/PBR, audio final, tiket karnaval, 9-slice, atau ikon mini-3D.
- Tidak menghapus/menimpa data pemain lama; migrasi harus mempertahankan `Koin`, `Lampion`, `UnlockedBooths`, `BoothUpgrades`, dan `Menu`.

## Temuan dari pembacaan source

- `QuestService`, `VisitService`, dan `PrestigeService` masih stub 6 baris; belum terhubung ke `Bootstrap`.
- `PlayerData` masih `Version = 2`; `Quests` masih generik, belum ada `Visits`, dan belum ada migrasi v2→v3.
- `EconomyService.ApplySystemLumpSum` hanya mengizinkan `offline_earnings`, `street_goal_reward`, dan `refund_*`; reason quest/visit/prestige belum didukung. `ShiftService.ShouldCountEconomyReason` belum mengecualikan reason baru.
- Tidak ada primitive transfer Koin antar-pemain yang atomik.
- `PourBarBackground.Visible` tidak dikendalikan saat dispenser idle.
- Label stasiun sederhana memakai `TextScaled=true` tanpa `UITextSizeConstraint`/padding yang konsisten; status Counter Serah memakai `TextSize=12` tetap.
- Offset NPC `OrderBillboard` setelah masuk antrean berada di `CustomerService.applyQueueBillboardStyle`.
- Blueprint tidak menulis angka quest, cap kunjungan/tip, rumus Lampion, atau rumus pengali Festival secara eksplisit. Nilai turunan akan diberi komentar `TODO tuning setelah playtest`.

## Approaches

1. **Visual — dipilih:** gunakan `TextScaled=true` + `UITextSizeConstraint` + `UIPadding` pada label stasiun, lalu uji tiga jarak kamera dengan string terpanjang. Alternatif fixed pixel offset ditolak karena tidak menjawab overflow saat kamera menjauh.
2. **Data & ekonomi — dipilih:** naikkan skema ke `Version = 3` dengan migrasi idempoten v1→v2→v3, perluas reason di `EconomyService`, dan tambahkan primitive transfer atomik di dalam `EconomyService`. Alternatif field tanpa version bump atau transfer di klien/service terpisah ditolak karena melanggar aturan Version+migrasi dan satu pintu ekonomi.
3. **Quest/Visit/Prestige — dipilih:** implementasikan di modul server masing-masing dengan lifecycle `Init`/`RegisterPlayer`/`ClearPlayer` dan hook hanya setelah event sukses. Tidak ada RemoteEvent untuk menambah progres dari klien. Remote hanya untuk snapshot, klaim, kunjungan/tip, dan konfirmasi Festival; setiap remote baru harus dijustifikasi karena belum ada remote yang mencakup service tersebut.
4. **Festival — dipilih:** opsi ramah pemain: pertahankan `UnlockedBooths`, `Lampion`, kosmetik/riwayat Festival, dan level `Prestige`; reset Koin aktif serta level upgrade/menu booth sementara. Menu yang sudah unlocked tetap unlocked pada level dasar `1` (resep tidak dikunci ulang), sedangkan level upgrade booth direset ke `0`. Alternatif reset penuh/re-lock resep ditolak karena merusak progres yang menurut Blueprint harus disimpan.
5. **HUD — dipilih:** tambahkan tab ringkas `Upgrade | Menu | Lapak | Quest | Festival` di dalam modal manajemen yang sudah ada. Alternatif tombol baru di bar atas ditolak karena berisiko menumpuk `StreetGoalBar`, chip mata uang, dan `ShiftBox` pada Galaxy A16.

## Bagian desain

### 1. Polish visual Sesi 14

- Label stasiun (`① PANCI BOBA`, `② DISPENSER TUANG`, `③ TOPPING & SEAL`, `④ COUNTER SERAH`, `RAK BAHAN & MANGKUK`, `TONG SAMPAH`) memakai `TextScaled=true`, `UITextSizeConstraint` dengan rentang awal judul `10–18` dan status `9–14`, serta `UIPadding` konsisten. Nilai akhir dikunci setelah capture dekat/sedang/jauh; alasan penggunaan scaled, bukan fixed pixel, didokumentasikan.
- `PourBarBackground.Visible` hanya `true` saat status dispenser `Pouring`; saat idle/empty/spilled/stop, background dan fill disembunyikan.
- `OrderBillboard` NPC disesuaikan di `applyQueueBillboardStyle` (bukan hanya offset awal), dengan offset relatif dan `MaxDistance` awal lebih rendah untuk queue #1 agar tidak menindih header stasiun; nilai final diverifikasi dari sudut playtest Sesi 14.
- `RuntimeStreetGoal` dipertahankan pada koordinat papan `(-12, 3.2, -105)` dan Gong `(-6, 3.1, -101)`. Capture dari jalan utama memverifikasi `SurfaceGui Face=Right` terbaca lurus; jika salah, orientasi hanya diperbaiki pada builder runtime `StreetGoalService` tanpa menyentuh Greybox.

### 2. Migrasi DataService v2→v3 dan ekonomi

- `Types.CURRENT_DATA_VERSION = 3`; skema quest dibuat konkret dan field `Visits` ditambahkan dengan default aman. `Prestige` tetap integer level; pengali tidak disimpan sebagai float, melainkan diturunkan dari level dengan aritmetika integer.
- Migrasi idempoten: snapshot v2 lama di-clone dan disanitasi tanpa mengubah nilai `Coins`, `Lanterns`, `UnlockedBooths`, `BoothUpgrades`, atau `Menu`; field baru hanya diisi default jika hilang/tidak valid. Versi lebih baru tetap ditolak/dinormalisasi secara aman sesuai pola existing, tanpa menulis data error profile.
- `DataService.MarkDirty(player)` ditambahkan sebagai wrapper publik untuk menandai profil dirty setelah perubahan quest/visit/prestige; save tetap mengikuti autosave/leave/purchase/Shutdown yang sudah ada.
- `ApplySystemLumpSum` mendukung `Koin` dan `Lampion` untuk reason `quest_reward`, `visit_bonus`, dan `prestige_reward`, dengan `maxAllowed = amount` dan bypass cap gameplay yang sudah diisolasi.
- Tip antar-pemain memakai primitive `EconomyService` baru untuk debit/kredit atomik dengan rollback. Jika kredit penerima gagal, saldo pengirim dikembalikan; tidak ada Koin gratis, saldo negatif, atau notifikasi sukses sebelum commit.
- `ShiftService.ShouldCountEconomyReason` mengembalikan `false` untuk `quest_reward`, `visit_bonus`, `visit_tip_sent`, `visit_tip_received`, dan `prestige_reward`; reason lama `refund_*`, `offline_earnings`, `helper_wage`, dan `street_goal_reward` tetap `false`.

### 3. QuestService

- `dayKey = math.floor((os.time() + 7 * 3600) / 86400)` (pergantian WIB `00:00`); dokumentasikan rumus dan uji batas hari.
- Pada login/pergantian hari dibuat tepat tiga quest dengan tipe berbeda dan tanpa ketergantungan booth terkunci:
  1. `serve_items`: sajikan `12` item; hadiah awal `120 Koin + 1 Lampion`.
  2. `complete_shifts`: selesaikan `1` shift; hadiah awal `180 Koin + 1 Lampion`.
  3. `street_goal_items`: kontribusikan `10` item ke Street Goal; hadiah awal `150 Koin + 1 Lampion`.
- Semua target/hadiah diberi `TODO tuning setelah playtest`, diturunkan dari baseline Shift 1/5 (`29` item/`3` menit/`~1.038` Koin).
- Hook setelah `CookingService.OnItemServed`, akhir shift `ShiftService`, dan kontribusi `StreetGoalService`; callback harus aman saat service nonaktif pada unit test lama dan tidak double-count.
- Atribusi quest pribadi: aksi masak/sajikan dan penyelesaian shift hanya menambah progres pemain yang melakukan aksi. Untuk `street_goal_items`, gunakan kontribusi per pemain yang sudah ada: Owner dan Helper yang berpartisipasi masing-masing mendapat satu increment untuk aksi yang sama, tanpa increment ganda pada satu pemain.
- Pada pergantian `dayKey` WIB, quest hari lama serta progres/claim-nya kedaluwarsa dan tidak dapat diklaim lintas hari; quest baru dibuat untuk `dayKey` baru. Klaim wajib memeriksa `quest.DayKey == currentDayKey`.
- Klaim hanya setelah `IsLoaded`, bukan error profile, `progress >= target`, `claimed == false`, `DayKey` masih valid, cooldown `>= 0,5` detik, dan in-flight guard. Hadiah melalui `ApplySystemLumpSum` reason `quest_reward`, lalu `MarkDirty` dan save debounce. Klien tidak dapat mengirim progres.

### 4. VisitService

- Prompt `NMT_Prompt_Visit` hanya untuk `Visitor` di plot pemain lain (`Owner ~= player`, `Role == "Visitor"`), `MaxActivationDistance = 7`, key unik (usulan `V`), dan integrasi dengan `PromptVisibilityController`. Owner/Helper tidak melihat prompt visit di lapak sendiri.
- Kunjungan hanya valid saat plot target masih aktif dan owner berada di server; plot owner offline/tidak tersedia ditolak tanpa bonus. Bonus kunjungan pertama diberikan kepada **pengunjung** yang loaded: maksimum `3` owner berbeda per hari, tolak plot sendiri dan duplikat owner; hadiah kecil via `visit_bonus` dengan `TODO tuning setelah playtest`. Tidak ada pending bonus untuk owner offline.
- Tip hanya menerima preset server `10`, `25`, atau `50` Koin; nominal bebas dari klien ditolak. Validasi kedua pemain ada di server, keduanya loaded dan bukan error profile, pengirim != penerima, cooldown per pemain, cap harian per pasangan, dan saldo pengirim cukup.
- Debit `visit_tip_sent` dan kredit `visit_tip_received` commit atomik dengan rollback jika kredit gagal; toast/notifikasi dikirim ke kedua pemain hanya setelah commit.

### 5. PrestigeService

- Hanya `Owner` plot yang boleh memicu Festival; validasi syarat awal: `Koin aktif >= 2.500` dan minimal satu booth non-starter sudah unlocked. Syarat ini adalah pilihan sementara karena Blueprint tidak menulis ambang eksplisit; diberi `TODO tuning setelah playtest`.
- Hadiah awal: `Lampion = floor(Koin_aktif / 2500)` (minimum `1` saat syarat terpenuhi). Level `Prestige` naik satu; multiplier diturunkan sebagai percent integer `100 + 5 * Prestige` (level 0 = `100%`, level 1 = `105%`).
- Reset: Koin aktif menjadi `0`, level upgrade booth direset ke `0`, dan level menu booth direset ke dasar `1` tanpa mengunci ulang resep yang sudah dibeli. Permanen: `UnlockedBooths`, `Lampion`, kosmetik/riwayat Festival, dan `Prestige`.
- Eksekusi memakai mutex `inFlight[userId]`, hentikan shift/cooking/NPC untuk plot, bersihkan carried item Owner dan seluruh Helper aktif, kirim toast ke Helper, lalu rebuild atomik `StopForPlot → CleanupPlot → SetupPlot → StartForPlot`. Setiap kegagalan memicu compensating rollback data/saldo yang sudah berubah.
- Payout hidangan menerapkan multiplier sebelum rumus Helper: harga akhir integer dihitung lebih dahulu, lalu Owner `+15%` dan Helper `40%` minimum `5` dihitung dari harga akhir tersebut; kurva `UpgradeCatalog` tidak diubah.
- UI `Gelar Festival` wajib memiliki dua langkah konfirmasi: (a) yang direset, (b) yang permanen, (c) exact `+Lampion` dan multiplier baru sebelum tombol konfirmasi akhir.

### 6. HUD mobile-safe

- Tab navigasi di dalam modal manajemen: `Upgrade | Menu | Lapak | Quest | Festival`, dengan target sentuh `>= 44–56 px` dan muat dalam lebar modal `475 px` pada Galaxy A16. Tombol `Helper` yang sudah ada tetap dipertahankan sebagai entry point terpisah di bar manajemen; tidak dihapus atau diganti oleh tab.
- Panel `Visit / Tip` hanya muncul saat `Visitor` memicu `NMT_Prompt_Visit`; tombol preset tip `>= 56 px`, tombol `Tutup`, backdrop `0.45`.
- Semua modal/picker menyembunyikan `StreetGoalBar`, `CarryPill`, dan `BobaStopButton` saat terbuka serta memulihkannya saat ditutup. Audit Galaxy A16 `685×338` dan iPhone 17 Pro `750×381` (`GuiInset 0×58`) harus menghasilkan `overlaps=[]`, `clips=[]`, `textClips=[]`.

### 7. Verifikasi dan penutupan

- Tambah `QuestService_Test`, `VisitService_Test`, `PrestigeService_Test`, dan test migrasi v2→v3 dengan snapshot realistis tiga booth.
- Jalankan ulang 78 test lama + test baru + `PlotService._RunPoolSelfTest()`.
- Capture mock untuk Kedai Boba pada tiga jarak, area Street Goal + Gong dari jalan utama, modal Quest, Visit/Tip, Festival + konfirmasi ganda, dan HUD normal pada kedua viewport.
- Bersihkan Edit datamodel dari runtime/debug, kembalikan `Bootstrap.Disabled = false`, `UnitTestRunner.Disabled = true`, device `default`, quality `Automatic`, orientasi `Sensor`.
- Perbarui `guide/LOG.md` dan `guide/CHECKLIST.md`, rekonfirmasi target via `list_roblox_studios`, lalu `save_place` hanya setelah semua pemeriksaan lulus.

## Yang masih perlu keputusan pemilik

Tidak ada keputusan desain terbuka yang mengubah arah: angka quest/visit/prestige yang tidak ada di Blueprint akan memakai nilai sementara di atas dan ditandai `TODO tuning setelah playtest`. Persetujuan diperlukan untuk draft desain ini sebelum implementasi dimulai.

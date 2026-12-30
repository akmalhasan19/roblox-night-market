# Sesi 29 — Hotfix Modal Tutorial & Polish Minor

Tanggal: 2026-12-30  
Target: **Night Market Tycoon** (`placeId: 110209085425031`, studio_id `1e2933c9-53e6-46ed-b3d2-a33852034f93`)  
Baseline cloud: **v178**

## Intent

Memperbaiki tombol modal yang tidak merespons klik di Desktop & Mobile, memastikan tutorial sesuai lapak aktif, menyiapkan hook `TutorialFlow.startBoothIntro(boothId)` untuk cutscene NPC nanti, serta merapikan padding Buku Resep, jarak billboard Third Person, dan keycap Desktop.

## Approaches

- **Dipilih — backdrop per modal:** setiap ScreenGui modal punya backdrop `Active` sendiri dan root modal mengunci input; proxy cursor tidak lagi menjadi penghalang klik. Culling billboard ikut bereaksi terhadap `NMT_ModalOpen`.
- **Ditolak — proxy minimum:** hanya mengubah `DisplayOrder`/`Active`/`ZIndex` proxy berisiko mempertahankan input sink yang sama dan menyulitkan validasi Desktop/Mobile.

## Constraints / Non-goals

- Tidak membangun cutscene NPC sekarang dan tidak memulai Gelombang 4B-1.
- Tidak mengubah `Workspace/Greybox`, logika ekonomi, kurva upgrade, atau struktur data pemain.
- Tidak ada mutasi saldo/DataStore saat pengujian; Play terisolasi memakai `Bootstrap.Disabled=true` sementara di memori dan dipulihkan sebelum save.
- Backup lokal v178 belum tersedia: pengingat manual `File → Save to File As...` tetap wajib dilaporkan.

## Implementation Shape

1. Reproduksi klik dengan input mouse Studio pada path tombol nyata; catat `activeModalCount`, properti input, dan error client sebelum mengubah kode.
2. Tambahkan backdrop Active dan atur input/root modal pada `TutorialController`; pastikan `Nanti`, `Mulai Masak`, `Lihat Resep`, `Mengerti`, serta tombol tutup HUD menutup modal dan menurunkan stack dengan bersih.
3. Bungkus pemicu tutorial menjadi `TutorialFlow.startBoothIntro(boothId)` sebagai placeholder tanpa mengubah flag `DataService`.
4. Tambahkan culling billboard saat modal terbuka dan pastikan tutorial memakai booth dari snapshot lapak aktif.
5. Padding atas scrolling Buku Resep, offset `COUNTER SERAH`/`OrderBillboard` berdasarkan pengukuran, dan keycap hanya Desktop dengan `PreferredInput` plus guard kemampuan touch/keyboard.

## Verification & Delivery

- Uji klik nyata/simulasi pada tombol utama; laporkan stack `activeModalCount` sebelum→sesudah dan `ClientErrors=0`.
- Jalankan `RunUnitTest` terisolasi target `138/138 PASS`, `PoolSelfTest=true`, final `Bootstrap.Disabled=false`, `UnitTestRunner.Disabled=true`.
- Simpan 2–3 bukti screenshot ke `assets/studio_checks/sesi-29/`.
- Perbarui `guide/LOG.md`, `hasil-agent.md`, dan `rangkuman-conversation.md` dengan blok backlog terkunci tanpa menduplikat blok yang sudah ada.
- Rekonfirmasi target hanya place yang sama, lalu simpan cloud versi baru `>178`.

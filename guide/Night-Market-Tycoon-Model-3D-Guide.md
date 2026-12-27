# Night Market Tycoon — Panduan Detail Model 3D

> Dibuat: 9 Desember 2026 · Status: DRAFT pendamping blueprint · Terkait: Bagian 8.1 blueprint utama
> Semua isi file ini berstatus 🎯 (keputusan desain pemilik proyek + saran AI), bukan data platform — kecuali angka skala avatar & proporsi wilayah di Bagian 2 dan 6 yang sudah diverifikasi lewat uji greybox v7–v9 dan playtest R15 (27 Des 2026).
> Format pencatatan: **naratif per kategori + contoh model** (pilihan pemilik, 9 Des 2026).

## 0. Log keputusan sesi gaya visual

| Dimensi | Keputusan pemilik |
|---|---|
| Gaya visual | **Semi-realistik kartun** (ala Wobbly Life): proporsi dunia nyata + tekstur hand-painted |
| Mood | **Karnaval malam**: stripe merah-putih, umbul-umbul, balon — riang, ramai, meriah |
| Palet inti | **"Lampion"**: krem #F5E6C8 · merah lampion #E23B3B · kayu gelap #5A4632 · emas #F2B33D |
| Budget geometri | **Hemat ponsel**: prop kecil 200–1.500 tri · modul lapak ≤3.000 · bangunan latar ≤5.000 |
| Tekstur | **PBR ringan**: normal map + tekstur hand-painted hanya untuk 3–5 hero props |
| Pelanggan | **R15 standar** + aksesori katalog acak via HumanoidDescription (nol modeling) |
| Hidangan | **Mesh 3D mini** di wok/meja + ikon 2D di UI |
| Landmark | **Gerbang pasar** dengan lampion raksasa bertumpuk di titik spawn |

---

## 1. Arah visual dalam satu paragraf

Night Market Tycoon adalah **karnaval malam di bawah cahaya lampion**: energi fairground yang riang (kanopi stripe, umbul-umbul bunting, balon, marquee bohlam) dibungkus kehangatan pasar malam kaki lima — semuanya terjadi setelah matahari tenggelam, saat bohlam kuning dan lampion merah menjadi sumber cahaya utama. Bentuknya semi-realistik: sebuah kursi terlihat seperti kursi sungguhan, bukan balok abstrak, tapi sudut-sudutnya dibulatkan ±10–15% dan sedikit "digempalkan" supaya ramah dan terbaca dari jarak jauh di layar ponsel. Detail visual dibawa oleh **tekstur hand-painted** (serat kayu, anyaman, sobekan terpal), bukan oleh kepadatan geometri — inilah yang membuat gaya semi-real tetap mungkin dengan budget segitiga hemat ponsel. Siluet setiap objek harus langsung terbaca dalam 0,5 detik: kalau dilihat sebagai bayangan hitam polos, pemain tetap harus tahu "itu wok", "itu gerbang pasar", "itu panggung".

---

## 2. Aturan global produksi (berlaku untuk semua model)

1. **Tingkat budget geometri.** Prop kecil (alat masak, dekorasi, makanan) 200–1.500 tri. Modul lapak (dasar, meja, atap, kompor) maksimal 3.000 tri per mesh. Bangunan latar dan struktur besar maksimal 5.000 tri per mesh. Batas absolut tetap 10.000 segitiga per mesh (batas default Assistant ✅). Jika satu struktur butuh lebih (mis. gerbang, panggung), rakit dari **beberapa mesh** yang masing-masing di bawah batas, jangan satu mesh raksasa.
2. **Hero props (PBR boleh).** Hanya tiga objek ini yang boleh memakai normal map + tekstur hand-painted penuh: **Gerbang Pasar**, **Panggung Festival**, dan **Papan Street Goal/Gong**. Semua mesh lain memakai material bawaan Roblox + tekstur flat kecil (≤512×512) bila perlu. Alasan: geometri hemat + tekstur menanggung detail = gaya semi-real tetap tercapai tanpa mengorbankan FPS ponsel.
3. **Skala dunia.** Acuan teruji (playtest R15, preset **Consistent Gameplay**, 27 Des 2026): avatar R15 tinggi aktual **5,40 stud** dari dasar kaki ke puncak kepala (`BodyHeightScale` 0,8765, `HipHeight` 1,80 stud). Semua proporsi diukur terhadap itu: meja counter tinggi 3 stud (±55,6% tinggi avatar / rasio 1 : 1,80, jatuh di area dada bawah–perut atas), pintu/bukaan tinggi 7 stud, lampion gantung diameter 1,2–2 stud, gerbang tinggi 22–26 stud (greybox teruji 25 stud), serta elevasi bertingkat jalan 0,60 stud → kaki lima 1,00 stud → dasar lapak 1,35 stud. Dunia dirancang untuk kamera karakter klasik Roblox (orientasi spawn awal -8° ke gerbang, jarak ±12,5 stud), bukan kamera bird-eye.
4. **Siluet dulu, detail kemudian.** Setiap model mulai dari blok bentuk besar; detail kecil (paku, gesper, engsel) hanya boleh ada sebagai tekstur atau part kecil tambahan, tidak pernah sebagai tambahan segitiga besar.
5. **Sudut membulat.** Bevel/rounding pada edge yang sering dilihat kamera dekat (meja, kompor, papan nama). Edge tegas hanya untuk elemen karnaval yang memang geometris (bendera segitiga, stripe kanopi).
6. **Collision murah.** Semua mesh statis di-anchor; collision pakai Box/Cylinder sederhana, bukan mesh collision, kecuali untuk jalan.
7. **Naming convention.** `NMT_<Kategori>_<Objek>_<Varian>` — contoh: `NMT_Lapak_AtapStripe_A`, `NMT_Menu_Sate_A`, `NMT_Deko_BalonCluster_A`. Satu aset = satu tujuan; varian warna dicatat dengan huruf akhir.
8. **Kuota & alur AI.** Pembuatan via Assistant `generate_mesh`/prosedural: maksimal 50 model prosedural per 24 jam (rolling ✅), jadi kerjakan per kelompok kecil (satu kategori per sesi kerja), review hasil, baru lanjut.
9. **Uji performa.** Setiap selesai satu kategori, muat di ponsel kelas menengah sebelum lanjut (target ≥30 FPS, selaras Bagian 6.8 blueprint).

---

## 3. Kamus warna & material (sumber kebenaran warna)

| Peran | Warna | Dipakai untuk | Material Roblox |
|---|---|---|---|
| Krem hangat | #F5E6C8 | Sisi terang kanopi stripe, terpal, latar papan nama | SmoothPlastic / Fabric |
| Merah lampion | #E23B3B | Stripe kanopi, badan lampion, bunting, aksen gerbang | Fabric / SmoothPlastic |
| Kayu gelap | #5A4632 | Tiang, rangka lapak, meja, bangku | WoodPlanks / Wood |
| Emas | #F2B33D | Bohlam marquee (Neon), bingkai papan nama, aksen VIP | Neon / Metal |
| Kayu muda (turunan) | #8A6F4D | Lantai lapak, krat, papan menu | WoodPlanks |
| Arang (turunan) | #2E2A26 | Rangka gelap, roda, kompor | Metal / SmoothPlastic |
| Aspal hangat (turunan) | #3B3835 | Jalan pasar | Concrete |
| Cahaya bohlam (turunan) | #FFD98A | Semua sumber cahaya kecil | Neon |
| Hijau tanaman (turunan) | #4E7A3A | Dedah pohon, kotak bunga | Grass / SmoothPlastic |

Langit malam ditangani Atmosphere (Bagian 8.4 blueprint), bukan warna mesh. Warna di atas adalah satu-satunya sumber; kalau butuh warna baru, turunkan dari empat warna inti, jangan menambah hue baru sembarangan.

---

## 4. Lapak — 8 modul MVP

Feel keseluruhan lapak: **gerobak/stand karnaval keliling yang "mendarat permanen" di jalan** — struktur kayu sederhana didandar dekorasi stripe dan lampion, terasa hidup, sedikit penuh (busy), tapi tidak berantakan. Setiap lapak harus punya identitas dari kanopi stripenya, bukan dari bentuk dasarnya — karena dasarnya identik antar pemain, dekorasinya yang beda.

**4.1 Dasar Lapak (plot base).** Bentuk: platform persegi 24×16×0,5 stud dengan tepi kayu menonjol 0,3 stud sebagai "pinggiran trotoar lapak", permukaannya paving kayu muda dengan garis sambungan diberikan oleh tekstur, bukan geometri. Gaya: lantai tampak bekas dipakai — tekstur noda ringan hand-painted, tidak mulus. Feel: pijakan yang terasa "milikmu", hangat dan siap dandani. Teknis: 400 tri; Concrete/WoodPlanks warna kayu muda; collision box penuh.

**4.2 Meja Counter.** Bentuk: meja L sederhana 8×3×3 stud — badan kayu gelap, top kayu muda, dengan ceruk display di sisi pelanggan. Gaya: proporsi nyata meja jualan, sudut membulat, satu tekstur serat kayu. Feel: kokoh, seperti meja warung sungguhan, bukan meja mainan. Teknis: 800 tri; WoodPlanks; varian top krem untuk lapak manis (diupdate pasca-launch).

**4.3 Atap Kanopi Stripe.** Bentuk: kanopi miring satu sisi 10×6 stud dengan 5–6 lipatan lembut (soft fold) yang memberi bayangan alami, diapit dua tiang kayu gelap 6 stud. Gaya: **stripe merah–krem alternatif inilah tanda tangan karnaval paling kuat** — pola stripe via tekstur, tepi kanopi berombak kecil. Feel: meriah tapi hangat; ini yang membuat lapak terbaca "festival", bukan "pasar biasa". Teknis: 1.200 tri; Fabric; stripe harus kontras cukup untuk terbaca dari kamera jauh.

**4.4 Papan Nama & Menu.** Bentuk: papan kayu 4×2,5 stud di atas tiang atau gantung di kanopi, dengan bingkai emas tipis dan permukaan "kapur" krem untuk teks menu. Gaya: papan chalkboard warung + bingkai marquee tipis tanpa bohlam (bohlam hanya di landmark, agar lapak tidak berisik visual). Feel: personal, seperti ditulis tangan pemilik lapak. Teknis: 600 tri; WoodPlanks + SurfaceGui untuk teks dinamis (nama lapak pemain).

**4.5 Lampion Gantung.** Bentuk: rangkaian 3 lampion bulat merah diameter 1,5 stud pada tali penggantung 6 stud, tiap lampion punya "kuncung" emas kecil di bawah. Gaya: badan lampion sedikit lonjong dengan lipatan vertikal dari tekstur (bukan geometri), glow lembut dari dalam. Feel: denyut kehangatan khas pasar malam — elemen paling "merdu" di lapak. Teknis: 500 tri per rangkaian; badan SmoothPlastic merah + part Neon kecil #FFD98A di dalam; batasi jumlah lampion aktif yang memancarkan cahaya nyata (ikuti catatan performa 8.4).

**4.6 Kompor.** Bentuk: kompor meja 2,5×2,5×1,5 stud, badan metal arang kotak-rounded, dua knop bulat, satu tungku bulat di atas. Gaya: semi-real dengan tekstur noda panas hand-painted di sekitar tungku (detail PBR tidak — tetap flat). Feel: alat kerja yang sering dipakai — sedikit kotor itu disengaja. Teknis: 900 tri; Metal + SmoothPlastic.

**4.7 Wok.** Bentuk: wok diameter 2,5 stud, cekung sempurna dengan pegangan kayu pendek di satu sisi, dudukan ring besi. Gaya: metal gelap dengan variasi kehitaman di dasar (tekstur, bukan geometri). Feel: siap mengepul — objek yang paling sering beranimasi (dipadukan VFX uap 8.4). Teknis: 600 tri; Metal; animasi goyang dipegang via `generate_animation` (≤10 detik ✅).

**4.8 Panci/Pot.** Bentuk: pot tinggi diameter 2 stud dengan tutup agak miring dan gagang samping. Gaya: sama keluarga dengan wok tapi siluet vertikal, agar terbedakan dari jauh. Feel: "kuah yang terus mendidih" — rumah bagi hidangan berkuah. Teknis: 400 tri; Metal.

---

## 5. Hidangan — 8 menu MVP (mesh mini)

Pendekatan (pilihan pemilik): **makanan benar-benar 3D** di atas wok/meja, ukuran mini, ditopang ikon 2D di UI. Semua hidangan memakai satu template: alas (piring keramik krem / nampan kertas stripe / cup) 100–200 tri + badan makanan 200–700 tri, total ≤800 tri per hidangan, tinggi maksimal 1,5 stud. Semua nama bersifat generik tanpa merek (sesuai Bagian 9.6 blueprint). Daftar 8 menu berikut adalah usulan 🎯 yang bisa diganti tanpa menyentuh sistem:

1. **Sate (tusuk tiga).** Bentuk: 3 tusukan di nampan kayu, bola-bola daging 0,3 stud dengan arangan sedikit tak beraturan. Feel: berasap, autentik kaki lima. 450 tri.
2. **Mie Goreng Wok.** Bentuk: gundukan mie kuning-krem tak rapi di piring, teratai beberapa potong sayur hijau di atas. Feel: porsi besar yang menggoda. 550 tri.
3. **Takoyaki (enam bola).** Bentuk: 6 bola 0,35 stud dengan highlight saus cokelat dari tekstur, di nampan kertas. Feel: camilan festival pas dari karnaval Jepang. 500 tri.
4. **Kebab Gulung.** Bentuk: gulung silinder terbuka di ujung, isian warna kontras (hijau-merah-krem) dari tekstur. Feel: kenyang, internasional. 480 tri.
5. **Popcorn Kantong Stripe.** Bentuk: kantong stripe merah-krem dengan gundukan popcorn krem yang tumpah sedikit. Feel: **ikon karnaval barat paling langsung** — wajib ada. 600 tri.
6. **Gobet Kapas.** Bentuk: awan kapas pink lembut pada stik kayu, geometri bola bergerombol tak sempurna. Feel: manis, meriah, fotogenik. 450 tri.
7. **Lemonade Cup.** Bentuk: cup bening 1,2 stud dengan isi kuning, irisan lemon di bibir, sedotan strip. Feel: segar di tengah malam panas. 400 tri.
8. **Crepe Gulung.** Bentuk: crepe tergulung kerucut dengan topping buah merah di atas. Feel: penutup manis dari jalan pasar. 450 tri.

Semua hidangan muncul dengan hook VFX uap/kilau kecil (Bagian 8.4), dan bentuk mentah-vs-matang TIDAK dipisah mesh — cukup ubah warna tekstur saat matang untuk hemat budget.

---

## 6. Lingkungan — wilayah 1 MVP

Feel wilayah: **jalan festival malam yang tertutup untuk para pengunjung** — aspal hangat, kaki lima, dan langit-langit "hiasan" berupa tali bunting yang menghubungkan tiang ke tiang. Proporsi wilayah hasil uji greybox v7 (terverifikasi di Studio): koridor jalan utama lebar **16 stud** dengan panjang **204 stud**, kaki lima **6 stud** per sisi, ruang **forecourt 22 stud** di belakang Gerbang Pasar sebelum barisan lapak depan, **celah tengah 14 stud** di sisi kanan yang membuka **gang samping sepanjang 78 stud** (lebar jalan gang 10 stud + kaki lima 2 stud per sisi untuk 4 anchor lapak cadangan), serta **elevasi bertingkat 0,60 / 1,00 / 1,35 stud** (permukaan aspal jalan 0,60 stud, kaki lima 1,00 stud, dasar lapak 1,35 stud).

- **Jalan Pasar.** Aspal hangat #3B3835 dengan garis tekstur patch bekas perbaikan; marka tidak perlu. Elevasi permukaan aspal 0,60 stud (diikuti kaki lima 1,00 stud dan dasar lapak 1,35 stud), panjang jalur utama 204 stud + gang samping 78 stud. 200 tri per tile 8×8 stud (modular, di-tile). Concrete.
- **Bangunan Latar (rumah toko).** Fasad rumah toko dua lantai tinggi 18–22 stud, kedalaman hanya 6 stud (fasad tipis, tidak bisa dimasuki), warna kayu gelap-krem berselang, jendela menyala bohlam #FFD98A. Variasi via 3 tekstur fasad berbeda, bukan 3 mesh baru. ≤5.000 tri per mesh fasad. Feel: tembok kota tua yang menahan malam — latar yang membuat jalan terasa "dalam".
- **Tiang Lampu Tali.** Tiang kayu gelap 9 stud dengan tali bunting melengkung ke tiang sebelahnya: bendera segitiga merah-krem dan satu bohlam emas menggantung di tengah tali. Ini elemen penyatu seluruh jalan. 800 tri per set tiang+tali. Feel: langit-langit festival.
- **Tenda Karnaval.** Tenda puncak 8×8×7 stud untuk lapak spesial/event: atap cone stripe merah-krem dengan bendera puncak, dinding terpal krem terbuka. 2.500 tri. Feel: "di sini ada sesuatu spesial".
- **Pohon.** Pohon tropis sederhana tinggi 12 stud: batang kayu gelap ramping, kanopi 2–3 blob hijau membulat. 900 tri. Feel: pemberi bayangan siang, siluet lembut malam.
- **Tong Sampah.** Tong metal arang 1,5 stud dengan tutup terbuka miring dan sedikit sampah kertas krem menonjol. 300 tri. Feel: realisme kecil yang membuat jalan dipercaya.
- **Tangga/Naik Turun.** Tangga kayu 3 anak untuk jalan bertingkat: anak tangga 0,5 stud tinggi, rangka kayu gelap. 500 tri per set. Feel: jalan yang mengalir, bukan bidang datar membosankan.
- **Gerbang Pasar (LANDMARK).** Bentuk: dua pilar kayu gelap tebal tinggi 24 stud diapit lengkung atas, di bawahnya menggantung **tumpukan 5–7 lampion raksasa** diameter 2–3 stud berjajar menyala, puncaknya dihiasi ornamen emas dan bendera segitiga. Bentuk pilar semi-real (adanya bekas paku, penopang kayu di tekstur). Gaya: satu-satunya hero prop PBR di jalan — tekstur kayu tua hand-painted penuh karakter. Feel: momen pertama 10 detik FTUE — pemain spawn menghadap gerbang ini dan langsung tahu "aku masuk pasar malam". Teknis: dirakit dari 3 mesh (pilar kiri-kanan ≤3.000 tri, rangka atas ≤4.000 tri, lampion cluster ≤1.500 tri); total di bawah batas per mesh.

---

## 7. Pelanggan — aturan styling NPC (R15 acak)

Pilihan pemilik: nol modeling — semua pelanggan adalah **avatar R15 standar** dengan HumanoidDescription acak. Yang menentukan "style & feel" NPC di game ini bukan mesh, melainkan **aturan styling acak** (🎯):

1. Palet pakaian pemain acak **ditarik dari kamus warna Bagian 3** + 2–3 warna turunan netral — NPC harus terasa jadi warga dunia yang sama, bukan avatar katalog acak sembarangan.
2. Pool aksesori kecil (topi jerami, bandana, tas selempang, topi beanie) dirotasi per sesi; aksesori katalog pihak ketiga hanya dipakai dari aset yang kebijakannya sudah dicek (masih ❓, terkait Bagian 14 poin 9 blueprint).
3. Variasi tinggi/badan via scaling ringan ±5% saja — lebih dari itu merusak skala prop.
4. Animasi jalan/idle standar Roblox; animasi antre dan makan dibuat sendiri via `generate_animation` (≤10 detik ✅) di minggu 4–5.
5. Pelanggan VIP (pasca-launch): identitas dari **lanyard emas + glow kecil di atas kepala** — bukan model baru, hanya aksesori + efek. Konsisten dengan prinsip "dekorasi > mesh baru".

Feel yang dicari: keramaian karnaval — jalan harus terasa penuh orang yang sedang menikmati malam, bukan robot antre kaku.

---

## 8. Dekorasi koleksi — 12 item MVP

Semua dekorasi adalah prop kecil ≤1.000 tri yang dipasang pemain di lapaknya. Usulan 12 item 🎯 (dapat diganti): fusi karnaval × lampion, dua-duanya dari kamus warna yang sama:

1. **Lampion Bulat Merah** (varian dari modul 4.5, ukuran 2 stud, bisa berdiri sendiri di tiang).
2. **Lampion Silinder Putih** — siluet tinggi, glow lebih tenang; pasangan tenang untuk lampion merah.
3. **Lampion Bintang Emas** — bentuk bintang 5 sudut dengan Neon emas di dalam; item "mahal" koleksi.
4. **Umbul-umbul Bunting** — tali 8 bendera segitiga merah-krem 4 stud; murah dan meriah.
5. **Balon Cluster** — 3 balon (merah, krem, emas) dengan tali; sedikit goyang lewat animasi kecil.
6. **Kanopi Stripe Atas** — penutup stripe kecil untuk meja display, turunan kanopi 4.3.
7. **Kincir Angin Warna** — kincir 4 sudut merah-krem-emas yang berputar pelan; satu-satunya dekorasi beranimasi.
8. **Kotak Bunga Malam** — kotak kayu muda dengan bunga merah-krem blob kecil.
9. **Patung Kucing Coin** — kucing duduk semi-real 1,5 stud dengan koin emas di dadanya; feel hoki.
10. **Papan Marquee Bulb** — papan kecil dengan 8 bohlam emas Neon menyala berkedip pelan; satu-satunya dekorasi yang boleh memancarkan cahaya dinamis.
11. **Lentera Tidur** — lentera kayu-gelas krem tinggi 2 stud untuk lantai lapak.
12. **Karpet Entrance** — karpet merah 3×5 stud dengan tepi emas; jadi "pintu ramah" lapak.

Aturan: dekorasi didapat lewat progres/koleksi, bukan pembelian acak (selaras Bagian 3.4 & 4.4 blueprint). Tier musiman pasca-launch cukup **recolor** dari mesh yang sama — bukan mesh baru.

---

## 9. Fasilitas — Panggung Festival & Area Street Goal

**9.1 Panggung Festival.** Panggung 16×12 stud dengan atap kanopi stripe besar tiga sisi, backdrop papan kayu dengan tumpukan lampion emas-merah menyala, dua speaker semi-real di sisi, dan garis lampu bohlam mengelilingi tepi panggung. Dirakit dari 3 mesh (dek ≤2.000 tri, atap ≤2.500 tri, backdrop ≤1.200 tri). Masuk daftar hero props: boleh PBR. Feel: jantung malam saat Festival — saat panggung menyala, seluruh jalan harus terasa ikut menghangat (dipadukan pencahayaan 8.4 dan Festival prestige Bagian 3.4 blueprint).

**9.2 Area Street Goal + Gong.** Papan skor besar 6×4 stud bergaya marquee (bingkai emas, permukaan krem dengan angka dinamis SurfaceGui) berdiri di sisi jalan, di depannya **gong besar diameter 3 stud** tergantung pada rangka kayu. Saat Street Goal server tercapai (Bagian 3.4 blueprint), gong dianimasikan dan dipukul + kilau VFX + seluruh tali bunting di jalan berkedip serentak — murah secara geometri tapi luar biasa sebagai momen bersama. Papan skor masuk hero props (PBR boleh). Feel: "lonceng kemenangan" karnaval — momen yang dibuat untuk diklips 15–30 detik (Bagian 11.2 blueprint).

---

## 10. Urutan produksi (disinkronkan roadmap 12 minggu)

| Tahap | Minggu | Kelompok model | Catatan |
|---|---|---|---|
| 1 | 2 (vertical slice) | Dasar lapak, meja counter, kompor, wok, 1 hidangan (sate) | Loop 90 detik harus sudah terasa |
| 2 | 3–4 | Panci, papan nama, lampion gantung, jalan, tiang lampu tali, 1 fasad rumah toko | Dunia mulai terasa "jalan" |
| 3 | 4–5 | Gerbang Pasar (landmark), area Street Goal + gong | Momen FTUE & Street Goal |
| 4 | 7 (art pass) | Kanopi stripe, tenda karnaval, pohon, tong, tangga, sisa fasad, panggung Festival | Satu gaya utuh, uji 30 FPS |
| 5 | 7–8 | 8 hidangan lengkap, 12 dekorasi koleksi | Penuhi daftar 8.1 blueprint |
| 6 | 10+ (pasca-launch) | Wilayah 2: recolor + 1 fasad baru + 4 hidangan baru | Modular, sesuai kalender live-ops 11.4 |

**Definisi selesai per model:** siluet terbaca 0,5 detik · tri di bawah budget · material/warna dari kamus Bagian 3 · tampil benar di ponsel menengah · nama mengikuti konvensi `NMT_*`. Model yang gagal salah satu kriteria diulang, bukan diperbaiki paksa.

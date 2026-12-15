# Changelog

## 2.3.0

- **Format Rilis Siap Pakai (Gemini Web & Claude Web)**: Mengganti arsip `.skill` pada workflow rilis menjadi berkas `SKILL.md` lepas (siap unggah ke Gemini Web) dan `manusiakan.zip` berstruktur folder `manusiakan/` (sesuai syarat unggah Claude.ai dan Claude Desktop).
- **Pembaruan `SKILL.md` & Sinkronisasi Manifest**: Mengganti blok `<verification_contract>` menjadi `## 5. Verification Checklist`, merapikan duplikasi baris *rich tapestry* pada tabel frasa, mengubah istilah "Kata Lambung" menjadi "Inflasi Leksikal", serta menyelaraskan deskripsi dan kata kunci di `.claude-plugin/plugin.json` dan `marketplace.json`.
- **Rombak Dokumentasi & Panduan Multi-Platform**: Menambahkan banner visual SVG, diagram alur 3-pass Mermaid, contoh diff sebelum/sesudah baru, serta panduan pemasangan untuk Gemini Web, Claude.ai/Desktop, ChatGPT, Claude Code, Google Antigravity, Cursor, Codex, OpenCode, dan Windsurf.

## 2.2.0

- **Anatomi Runbook & Frontmatter Baru**: Merapikan struktur `SKILL.md` dengan `Standing Invariants` afirmatif di bagian atas, kontrak penutup `<verification_contract>`, serta deskripsi `USE WHEN` ringkas bebas *negative boundary*.
- **Tiga Mode Eksekusi**: Menambahkan aturan untuk *Pasted Text*, *File Mode* (sunting berkas di tempat tanpa merusak *frontmatter*, kode, rumus, dan sitasi), serta *Embedded Mode* saat dipanggil dari skill lain.
- **Perluasan Audit Sintaksis & Wacana AI**: Menambahkan deteksi kalk *"di mana"* non-lokatif dan *"dalam hal"*, predikat berbelit (*berfungsi/hadir sebagai*), klausa ekor partisipial semu (*...sekaligus menggarisbawahi...*), serta penutup bergaya khotbah (*Ke depannya, diharapkan...*).
- **Aturan Bibliografi & Wadah Teks Polos**: Mengecualikan *en dash* (`–`) pada rentang halaman daftar pustaka standar APA/IEEE serta kode ISSN, dan mencegah markah Markdown mentah ikut tersalin ke kolom teks polos (OJS, surel, pesan resmi).

## 2.1.0

- **Perluasan Filter Kalk Terjemahan**: Menambahkan 7 frasa sintetis berfrekuensi tinggi ke tabel rujukan (*tapestri*, *solusi tangguh*, *interaksi dinamis*, *pemahaman yang bernuansa*, *menjembatani kesenjangan*, *membuka potensi*, dan *dari X hingga Y* di awal kalimat).
- **Audit Bias Kata Pembuka Model (Pass 1)**: Menambahkan panduan audit untuk mendeteksi dan memvariasikan pola pembuka formulaik probabilitas tinggi khas model LLM (ChatGPT, Claude, Gemini, DeepSeek).
- **Eliminasi Double Hedging (Pass 2)**: Menambahkan aturan satu kualifikasi lugas guna memangkas penumpukan kata keraguan berulang yang melemahkan argumen.

## 2.0.1

- **Format Luaran Murni Tanpa Catatan Default**: Menghapus blok catatan `[!NOTE]` otomatis di akhir luaran agar teks hasil revisi 100% bersih, rapi, dan siap langsung disalin tanpa artefak tag teknis.
- **Catatan Berbasis Permintaan**: Catatan perubahan kini disajikan dengan format teks sederhana (`Catatan Perubahan:`) hanya saat diminta secara eksplisit oleh pengguna.

## 2.0.0

Perombakan total paradigma Manusiakan dari orientasi *ZeroGPT bypass* menuju *Surgical AI Removal* berbasis pedoman komunitas Wikipedia (WP:AISIGNS) dan inspirasi `blader/humanizer`.

- **Bedah Presisi Tanpa Merusak Suara Penulis**: Mengganti frasa bermasalah tepat pada tempatnya, menjaga alur penalaran dan register asli tanpa memaksakan perubahan gaya atau diksi berat.
- **Workflow 3-Pass Terstruktur**: Menerapkan alur audit (Pass 1), refactor terukur (Pass 2), dan finalisasi fakta tanpa halusinasi (Pass 3).
- **Penghapusan Aturan Berlebih**: Mengeliminasi paksaan *burstiness* ekstrem (rasio 3–7 kata vs 30–45 kata), de-nominalisasi kaku, dan pemaksaan gaya editorial tertentu (Prisma/Kompas/Tempo).
- **Format Luaran Transparan**: Teks hasil revisi disajikan langsung disertai blok catatan pembersihan ringkas di akhir.
- **Pembersihan Draf Alami**: Jika teks masukan sudah wajar dan minim pola AI, draf dipertahankan seutuhnya tanpa mencari-cari kesalahan.
- **Pembersihan Repositori**: Menghapus direktori `benchmark/` untuk mengakhiri ketergantungan semu pada skor detektor AI matematis.

## 1.0.0

Rilis perdana Manusiakan: standar kepenulisan agen cerdas untuk merombak teks sintetis AI menjadi bahasa Indonesia bernas, tajam, dan cendekia.

- **Dekonstruksi Kalk Terjemahan (*Translationese*)**: Mengeliminasi pinjaman struktur bahasa Inggris mentah (*dalam lanskap*, *menyelami*, *memainkan peran krusial*, *dalam hal*, *pada akhir hari*) dan menggantinya dengan leksikon alami bahasa Indonesia.
- **De-Nominalisasi & Agensi Aktif**: Membongkar tumpukan kata benda abstrak berimbuhan `pe-an`/`ke-an` menjadi verba tindakan aktif (`meng-`) yang memiliki pelaku konkret.
- **Ritme Asimetris (*Burstiness*)**: Menghilangkan irama kalimat yang monoton (17–22 kata) dengan memadukan kalimat pemukul pendek (3–7 kata) dan kalimat majemuk bertingkat (30–45 kata).
- **Pembersihan Tipografi & Format Mekanis**: Larangan mutlak tanda pisah em dash (`—`), en dash (`–`), dan tanda hubung ganda (`--`). Menghilangkan format daftar vertikal berlabel tebal (`- **Aspek:** ...`) menjadi narasi mengalir.
- **Anti-Tongkat Leksikal**: Membatasi kata transisi favorit sintetis (*kendati*, *walakin*, *tak pelak*, *niscaya*) serta membuang formula pembuka usang (*Di era digital...*, *Tidak dapat dimungkiri bahwa...*).
- **Integritas Fakta & Nol Halusinasi**: Aturan ketat melarang fabrikasi data, klaim, atau nama baru, disertai format pemberitahuan anomali sitasi sumber secara transparan.
- **Integrasi Multi-Platform**: Mendukung instalasi via Claude Plugin Marketplace, `npx skills`, Google Antigravity, dan paket `.skill` untuk Claude Desktop/Web.

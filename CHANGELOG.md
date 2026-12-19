# Changelog

## 2.4.0

Penyederhanaan `SKILL.md` agar lebih luwes dipakai agen AI modern, disertai penyelarasan dokumentasi dan otomatisasi catatan rilis GitHub.

- Menghapus tahapan 3-pass dan daftar periksa kaku di `SKILL.md` menjadi format ringkas berisi aturan inti, penanda struktural, dan tabel kalk terjemahan, serta membersihkan dua tanda pisah non-bibliografi internal.
- Menyelaraskan `README.md` dan `AGENTS.md` dengan struktur baru: mengganti badge statis dengan badge live `flat-square`, mengganti contoh diff monospace menjadi tabel perbandingan prosa, meringkas cuplikan tabel kalk agar tidak tertinggal dari `SKILL.md`, dan melipat panduan platform sekunder ke dalam blok `<details>`.
- Menambahkan dukungan ekstraksi catatan rilis (`--release-notes`) dan verifikasi sinkronisasi tag (`--check-tag`) di `scripts/validate-package.py`, lalu menghubungkannya ke `.github/workflows/release.yml` agar setiap rilis GitHub terisi otomatis dari `CHANGELOG.md`.

## 2.3.0

- Mengganti arsip `.skill` pada workflow rilis menjadi berkas `SKILL.md` lepas (siap unggah ke Gemini Web) dan `manusiakan.zip` berstruktur folder `manusiakan/` (sesuai syarat unggah Claude.ai dan Claude Desktop).
- Mengganti blok `<verification_contract>` menjadi `## 5. Verification Checklist`, merapikan duplikasi baris *rich tapestry* pada tabel frasa, mengubah istilah "Kata Lambung" menjadi "Inflasi Leksikal", serta menyelaraskan deskripsi dan kata kunci di `.claude-plugin/plugin.json` dan `marketplace.json`.
- Menambahkan banner visual SVG, diagram alur 3-pass Mermaid, contoh diff sebelum/sesudah baru, serta panduan pemasangan untuk Gemini Web, Claude.ai/Desktop, ChatGPT, Claude Code, Google Antigravity, Cursor, Codex, OpenCode, dan Windsurf.

## 2.2.0

- Merapikan struktur `SKILL.md` dengan `Standing Invariants` afirmatif di bagian atas, kontrak penutup `<verification_contract>`, serta deskripsi `USE WHEN` ringkas bebas *negative boundary*.
- Menambahkan tiga mode eksekusi: *Pasted Text*, *File Mode* (sunting berkas di tempat tanpa merusak *frontmatter*, kode, rumus, dan sitasi), serta *Embedded Mode* saat dipanggil dari skill lain.
- Memperluas audit sintaksis dan wacana AI dengan deteksi kalk *"di mana"* non-lokatif dan *"dalam hal"*, predikat berbelit (*berfungsi/hadir sebagai*), klausa ekor partisipial semu (*...sekaligus menggarisbawahi...*), serta penutup bergaya khotbah (*Ke depannya, diharapkan...*).
- Mengecualikan *en dash* (`–`) pada rentang halaman daftar pustaka standar APA/IEEE serta kode ISSN, dan mencegah markah Markdown mentah ikut tersalin ke kolom teks polos (OJS, surel, pesan resmi).

## 2.1.0

- Menambahkan 7 frasa sintetis berfrekuensi tinggi ke tabel rujukan (*tapestri*, *solusi tangguh*, *interaksi dinamis*, *pemahaman yang bernuansa*, *menjembatani kesenjangan*, *membuka potensi*, dan *dari X hingga Y* di awal kalimat).
- Menambahkan panduan audit untuk mendeteksi dan memvariasikan pola pembuka formulaik probabilitas tinggi khas model LLM (ChatGPT, Claude, Gemini, DeepSeek).
- Menambahkan aturan satu kualifikasi lugas guna memangkas penumpukan kata keraguan berulang (*double hedging*) yang melemahkan argumen.

## 2.0.1

- Menghapus blok catatan `[!NOTE]` otomatis di akhir luaran agar teks hasil revisi bersih dan siap langsung disalin tanpa artefak tag teknis.
- Menyajikan catatan perubahan dengan format teks sederhana (`Catatan Perubahan:`) hanya saat diminta secara eksplisit oleh pengguna.

## 2.0.0

Perombakan total paradigma Manusiakan dari orientasi *ZeroGPT bypass* menuju *Surgical AI Removal* berbasis pedoman komunitas Wikipedia (`WP:AISIGNS`) dan inspirasi `blader/humanizer`.

- Mengganti frasa bermasalah tepat pada tempatnya, menjaga alur penalaran dan register asli tanpa memaksakan perubahan gaya atau diksi berat.
- Menerapkan alur audit (Pass 1), refactor terukur (Pass 2), dan finalisasi fakta tanpa halusinasi (Pass 3).
- Menghapus paksaan *burstiness* ekstrem (rasio 3-7 kata vs 30-45 kata), de-nominalisasi kaku, dan pemaksaan gaya editorial tertentu (Prisma/Kompas/Tempo).
- Menyajikan teks hasil revisi secara langsung disertai blok catatan pembersihan ringkas di akhir.
- Mempertahankan naskah yang sudah wajar dan minim pola AI seutuhnya tanpa mencari-cari kesalahan.
- Menghapus direktori `benchmark/` untuk mengakhiri ketergantungan semu pada skor detektor AI matematis.

## 1.0.0

Rilis perdana Manusiakan: standar kepenulisan agen untuk merapikan teks sintetis AI menjadi bahasa Indonesia yang lebih jernih dan wajar.

- Menghapus pinjaman struktur bahasa Inggris mentah (*dalam lanskap*, *menyelami*, *memainkan peran krusial*, *dalam hal*, *pada akhir hari*) dan menggantinya dengan leksikon alami bahasa Indonesia.
- Membongkar tumpukan kata benda abstrak berimbuhan `pe-an`/`ke-an` menjadi verba tindakan aktif (`meng-`) yang memiliki pelaku konkret.
- Menghilangkan irama kalimat monoton (17-22 kata) dengan memadukan kalimat pemukul pendek (3-7 kata) dan kalimat majemuk bertingkat (30-45 kata).
- Menerapkan larangan tanda pisah em dash (`—`), en dash (`–`), dan tanda hubung ganda (`--`), serta mengubah daftar vertikal berlabel tebal (`- **Aspek:** ...`) menjadi narasi mengalir.
- Membatasi kata transisi favorit sintetis (*kendati*, *walakin*, *tak pelak*, *niscaya*) serta membuang formula pembuka usang (*Di era digital...*, *Tidak dapat dimungkiri bahwa...*).
- Menetapkan aturan ketat larangan fabrikasi data, klaim, atau nama baru, disertai format pemberitahuan anomali sitasi sumber secara transparan.
- Mendukung instalasi via Claude Plugin Marketplace, `npx skills`, Google Antigravity, dan paket `.skill` untuk Claude Desktop/Web.

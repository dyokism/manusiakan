<p align="center">
  <img src="assets/banner.png" alt="Manusiakan - Agent skill pembersih pola teks sintetis AI berbahasa Indonesia" width="100%">
</p>

<p align="center">
  <a href="https://github.com/dyokism/manusiakan/releases"><img src="https://img.shields.io/github/v/release/dyokism/manusiakan?style=flat-square&label=release&color=B45309" alt="GitHub Release"></a>
  <a href="https://skills.sh/dyokism/manusiakan"><img src="https://skills.sh/b/dyokism/manusiakan" alt="skills.sh installs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/dyokism/manusiakan?style=flat-square&color=57534E" alt="Lisensi MIT"></a>
</p>

Pernah membaca draf bahasa Indonesia yang sejak kalimat pertama sudah terasa seperti terjemahan mesin? Pembuka *"Di era digital saat ini..."*, frasa kaku seperti *"memainkan peran krusial"*, kata *"di mana"* yang bukan merujuk tempat, hingga taburan tanda pisah (`—`) di hampir setiap baris.

**Manusiakan** adalah *agent skill* berbasis [SKILL.md](SKILL.md) untuk membersihkan pola teks sintetis itu secara terukur. Tujuannya agar tulisan enak dibaca manusia, tanpa trik mengecoh detektor AI. Bagian yang janggal dibenahi tepat di tempatnya, suara aslimu tetap terjaga, dan fakta naskah tidak diubah sedikit pun.

## Sebelum dan Sesudah

Contoh draf singkat sebelum dan sesudah dibedah dengan `/manusiakan`:

| Sebelum (Teks AI) | Sesudah (Manusiakan) |
|---|---|
| Di era transformasi digital saat ini, kebijakan kerja jarak jauh memainkan peran krusial dalam membentuk budaya kerja modern. Tidak dapat dimungkiri bahwa fleksibilitas ini, mulai dari penghematan waktu komuter hingga keseimbangan hidup, hadir sebagai solusi tangguh di mana karyawan dapat menavigasi tantangan produktivitas secara lebih mandiri, sekaligus menggarisbawahi pentingnya kepercayaan dalam tim. Ke depannya, diharapkan sinergi antara manajemen dan pekerja terus diperkuat. | Kebijakan kerja jarak jauh mengubah cara tim bekerja sehari-hari. Fleksibilitas ini menghemat waktu tempuh dan memberi batas lebih sehat antara urusan kantor dan rumah. Karyawan bisa mengatur ritme kerja secara mandiri, asalkan komunikasi dan kepercayaan antaranggota tim tetap terjaga. |

Bagian yang dibuang hanya pembuka klise, terjemahan kaku dari bahasa Inggris (*play a crucial role*, *robust*, *navigate challenges*), ekor kalimat semu, dan penutup basa-basi. Makna intinya tetap sama.

## Cara Kerja

Mengacu pada [WP:AISIGNS](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) dan [blader/humanizer](https://github.com/blader/humanizer), `SKILL.md` membenahi naskah langsung pada bagian yang bermasalah tanpa tahapan berbelit:

- Membersihkan terjemahan kaku, pengulangan awal paragraf yang monoton, tumpukan kata ragu (*double hedging*), daftar tiga serangkai yang dipaksakan, dan sisa basa-basi chatbot tepat di posisinya.
- Menjaga seluruh angka, tanggal, nama tokoh atau lembaga, sitasi (`[@kunci]`, `\cite{...}`, daftar pustaka), YAML *frontmatter*, blok kode, dan rumus tetap sama persis.
- Menerapkan aturan tanda pisah EYD V (mengganti `—`, `–`, dan `--` pada prosa, tajuk, dan tabel dengan tanda baca wajar), sambil tetap mempertahankan *en dash* (`–`) untuk rentang halaman daftar pustaka APA/IEEE dan kode ISSN.
- Mengubah format menjadi paragraf dan penomoran polos saat naskah ditujukan untuk kolom teks polos seperti formulir OJS, surel, atau pesan resmi.

Cuplikan pola yang paling sering ditemui (daftar lengkap 22 pola ada di [SKILL.md](SKILL.md#tabel-panduan-frasa--kalk-terjemahan-ai)):

| Frasa Sintetis AI | Pengganti Alami / Solusi |
|---|---|
| `Dalam lanskap...` | di bidang, dalam ranah, pada situasi |
| `Menyelami lebih dalam...` | menelaah, mengkaji, membahas, mendalami |
| `Memainkan peran krusial/penting` | berperan penting, berpengaruh besar, menentukan |
| `...di mana [klausa non-tempat]` | `tempat` (jika lokasi), `ketika`, `yang`, atau pecah kalimat |
| `...sekaligus menggarisbawahi...` | potong ekor klise atau jadikan kalimat terpisah jika faktual |
| `Ke depannya, diharapkan [sinergi]...` | hapus basa-basi penutup; akhiri pada temuan konkret terakhir |

## Cara Pasang

### Coding Agents (Cursor, Codex, OpenCode, Windsurf, Claude Code)

Pasang secara global lewat `skills` CLI:

```bash
npx skills add dyokism/manusiakan --global
```

### Gemini Web (`gemini.google.com`)

1. Unduh berkas `SKILL.md` dari halaman [Releases](https://github.com/dyokism/manusiakan/releases) (atau ambil langsung dari [SKILL.md](SKILL.md)).
2. Buka **More -> Customize -> Skills**, klik **Create -> Upload**, lalu unggah `SKILL.md`.
3. Panggil saat mengobrol dengan `@manusiakan` atau langsung minta Gemini memanusiakan teksmu.

### Claude.ai & Claude Desktop

1. Unduh arsip `manusiakan.zip` dari halaman [Releases](https://github.com/dyokism/manusiakan/releases).
2. Buka **Customize -> Skills** (atau **Settings -> Capabilities**), klik **Upload skill**, lalu pilih `manusiakan.zip`.
3. Untuk memperbarui ke versi terbaru, unduh `manusiakan.zip` terbaru lalu unggah ulang.

<details>
<summary><strong>Platform lain (Claude Code Plugin, Google Antigravity, ChatGPT Projects)</strong></summary>

#### Claude Code (Plugin Marketplace)

```bash
/plugin marketplace add dyokism/manusiakan
/plugin install manusiakan@manusiakan
```

#### Google Antigravity

```bash
git clone https://github.com/dyokism/manusiakan.git ~/.gemini/config/skills/manusiakan
```

#### ChatGPT (Projects / Custom Instructions)

1. Buka [SKILL.md](SKILL.md) lalu salin isinya mulai dari baris `# Manusiakan`.
2. Tempel ke kolom **Instructions** di ChatGPT Project atau **Settings -> Personalization -> Custom Instructions**.

</details>

## Cara Pakai

Panggil skill dengan `/manusiakan` (Claude Code, Antigravity, CLI), `@manusiakan` (Gemini Web), *"manusiakan draf ini"*, atau *"bersihkan gaya bahasa AI di `laporan.md`"*.

| Mode | Perilaku |
|---|---|
| Pasted Text (Default) | Mengeluarkan teks bersih siap salin tanpa basa-basi. Tambahkan *"sertakan catatan perubahan"* bila ingin melihat daftar pola yang dibenahi. |
| File Mode | Menyunting prosa langsung di berkas `.md`, `.txt`, atau `.tex` tanpa menyentuh *frontmatter*, blok kode, rumus, maupun sitasi, lalu memberi ringkasan 1-2 kalimat di obrolan. |
| Embedded Mode | Diterapkan otomatis oleh skill atau alur kerja lain tanpa pengantar tambahan. |

## Integritas Fakta & Etika

> [!IMPORTANT]
> Manusiakan dibuat untuk memoles draf pemikiran aslimu agar jernih dan nyaman dibaca, bukan untuk memalsukan data atau menyamarkan plagiarisme. Angka, nama tokoh, sitasi, dan klaim data dari naskah asal wajib dijaga utuh tanpa tambahan karangan.

## Lisensi

Dirilis di bawah [MIT License](LICENSE). Hak Cipta (c) 2026 dyokism.

<p align="center">
  <img src="assets/banner.svg" alt="Manusiakan - Agent skill pembersih pola teks sintetis AI berbahasa Indonesia" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="Lisensi MIT"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-2.3.0-green.svg" alt="Versi 2.3.0"></a>
  <a href="https://github.com/dyokism/manusiakan/releases"><img src="https://img.shields.io/github/v/release/dyokism/manusiakan?label=release&color=brightgreen" alt="GitHub Release"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/format-SKILL.md-111318.svg" alt="Format SKILL.md"></a>
</p>

Pernah baca draf bahasa Indonesia yang dari kalimat pertama sudah ketahuan bikinan AI? Pembuka *"Di era digital saat ini..."*, frasa terjemahan kaku seperti *"memainkan peran krusial"*, klausa *"di mana"* yang bukan tempat, sampai taburan tanda pisah (`—`) di hampir tiap baris.

**Manusiakan** adalah *agent skill* berbasis [SKILL.md](SKILL.md) untuk membersihkan pola teks sintetis itu secara terukur. Prinsipnya sederhana: **utamakan kenyamanan baca manusia, bukan trik mengecoh detektor AI**. Frasa yang bermasalah dibenahi di tempatnya, suara aslimu tetap terjaga, dan fakta naskah tidak diubah sedikit pun.

## Sebelum dan Sesudah

Contoh draf singkat sebelum dan sesudah dibedah `/manusiakan`:

```diff
- Di era transformasi digital saat ini, kebijakan kerja jarak jauh memainkan peran
- krusial dalam membentuk budaya kerja modern. Tidak dapat dimungkiri bahwa
- fleksibilitas ini—mulai dari penghematan waktu komuter, efisiensi biaya, hingga
- keseimbangan hidup—hadir sebagai solusi tangguh di mana karyawan dapat menavigasi
- tantangan produktivitas secara lebih mandiri, sekaligus menggarisbawahi pentingnya
- kepercayaan dalam tim. Ke depannya, diharapkan sinergi antara manajemen dan pekerja
- terus diperkuat.
+ Kebijakan kerja jarak jauh mengubah cara tim bekerja sehari-hari. Fleksibilitas ini
+ menghemat waktu tempuh, menekan biaya operasional, dan memberi batas lebih sehat
+ antara urusan kantor dan rumah. Karyawan bisa mengatur ritme kerja secara mandiri,
+ asalkan komunikasi dan kepercayaan antaranggota tim tetap terjaga.
```

> [!NOTE]
> Yang dibuang hanya pembuka klise, kalk terjemahan Inggris (*play a crucial role*, *robust*, *navigate challenges*), tanda pisah berulang, ekor kalimat semu, dan penutup khotbah. Makna intinya tetap sama.

## Cara Kerja

Manusiakan menjalankan audit 3-pass berbasis standar [WP:AISIGNS](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) dan [blader/humanizer](https://github.com/blader/humanizer):

```mermaid
flowchart LR
    A["Draf Masuk"] --> B["Pass 1: Audit 5 Kluster AI"]
    B --> C["Pass 2: Bedah Terukur"]
    C --> D["Pass 3: Cek Fakta & EYD V"]
    D --> E["Teks Siap Pakai"]
```

Lima kluster penanda sintetis yang disasar:

1. **Kalk Terjemahan & Inflasi Leksikal**: Terjemahan mentah dari bahasa Inggris (*dalam lanskap*, *menyelami*, *memainkan peran krusial*, *tapestri*) serta kalk sintaksis seperti *"di mana"* non-lokatif dan *"dalam hal"*.
2. **Penghindaran Kopula & Predikat Berbelit**: Konstruksi birokratis pengganti predikat lugas (*berfungsi sebagai*, *hadir sebagai*, *merupakan sebuah wujud dari*).
3. **Retorika Formulaik & Klausa Ekor Semu**: Pembuka generik (*Di era modern...*, *Tidak dapat dimungkiri bahwa...*), pertentangan semu (*Bukan hanya X, melainkan juga Y*), daftar tiga serangkai mekanis, dan ekor partisipial semu (*...sekaligus menggarisbawahi pentingnya...*).
4. **Penutup Khotbah & Harapan Kosong**: Simpulan normatif di ujung tulisan (*Pada akhirnya...*, *Ke depannya, diharapkan sinergi semua pihak...*).
5. **Tipografi Mesin & Artefak Chatbot**: Tanda pisah `—`/`–` di luar daftar pustaka atau ISSN, daftar vertikal berlabel tebal (`**Kategori:** ...`), poin mekanis pengganti paragraf, serta basa-basi chatbot (*Tentu, berikut draf...*, *Semoga bermanfaat!*).

## Cara Pasang

Pilih jalur yang sesuai dengan alat yang biasa kamu pakai.

### Aplikasi Web & Chat (Tanpa Terminal)

#### Gemini Web (`gemini.google.com`)
1. Unduh berkas `SKILL.md` langsung dari halaman [Releases](https://github.com/dyokism/manusiakan/releases) (atau ambil [SKILL.md](SKILL.md) dari repo ini).
2. Di [gemini.google.com](https://gemini.google.com), buka menu **More → Customize → Skills**.
3. Klik **Create → Upload**, lalu unggah berkas `SKILL.md`.
4. Simpan skill, lalu panggil saat mengobrol dengan mengetik `@manusiakan` (atau langsung minta Gemini memanusiakan teksmu).

#### Claude.ai & Claude Desktop
1. Unduh arsip `manusiakan.zip` dari halaman [Releases](https://github.com/dyokism/manusiakan/releases).
2. Buka **Customize → Skills** (atau **Settings → Capabilities**) di [claude.ai](https://claude.ai) atau Claude Desktop.
3. Klik **Upload skill**, pilih `manusiakan.zip`, lalu pastikan status skill dalam posisi aktif.
4. Untuk memperbarui versi di kemudian hari, unduh `manusiakan.zip` terbaru lalu unggah ulang (Claude Web belum mendukung sinkronisasi otomatis dari GitHub).

#### ChatGPT (Projects / Custom Instructions)
1. Buka berkas [SKILL.md](SKILL.md) lalu salin isinya mulai dari baris `# Manusiakan`.
2. Tempel ke kolom **Instructions** di ChatGPT Project (paling rapi untuk naskah khusus) atau **Settings → Personalization → Custom Instructions**.

### Coding Agents & Terminal

#### Claude Code
Pasang lewat marketplace plugin resmi Claude Code (mendukung pembaruan langsung dari GitHub):
```bash
/plugin marketplace add dyokism/manusiakan
/plugin install manusiakan@manusiakan
```

Atau lewat `skills` CLI:
```bash
npx skills add dyokism/manusiakan --global --agent claude-code
```

#### Google Antigravity
Klon langsung ke direktori skill lokal Antigravity:
```bash
git clone https://github.com/dyokism/manusiakan.git ~/.gemini/config/skills/manusiakan
```

#### Cursor, Codex, OpenCode, Windsurf, dan Agen Lainnya
```bash
npx skills add dyokism/manusiakan --global
```

## Cara Pakai

Panggil skill dengan `/manusiakan` (Claude Code/Antigravity/CLI), `@manusiakan` (Gemini Web), *"manusiakan draf ini"*, atau *"bersihkan gaya bahasa AI di `laporan.md`"*.

- **Pasted Text (Default)**: Tempel teks di obrolan; hasilnya langsung bersih siap salin tanpa basa-basi. Tambahkan *"sertakan catatan perubahan"* jika ingin melihat daftar pola yang dibenahi.
- **File Mode**: Arahkan ke berkas `.md`, `.txt`, atau `.tex`. Bagian prosa disunting langsung di tempat tanpa menyentuh *frontmatter* YAML, blok kode, rumus, maupun sitasi.
- **Embedded Mode**: Bisa dipanggil otomatis oleh skill atau alur kerja lain tanpa pengantar tambahan.

<details>
<summary><strong>Tabel Panduan Cepat Kalk Terjemahan AI</strong> (klik untuk membuka)</summary>

| Frasa Sintetis AI | Masalah Semantis / Retoris | Pengganti Alami / Solusi |
|---|---|---|
| `Dalam lanskap...` | Abstraksi bentang alam klise (*in the landscape of*) | di bidang, dalam ranah, pada situasi, di lingkungan |
| `Menyelami lebih dalam...` | Kalk kaku dari *delve deeper* | menelaah, mengkaji, membahas, mendalami |
| `Memainkan peran krusial/penting` | Kalk pasif dari *play a crucial role* | berperan penting, berpengaruh besar, menentukan |
| `Sebuah bukti nyata bagi...` | Kalk indefinit dari *a testament to* | bukti nyata, mencerminkan, menunjukkan |
| `Menavigasi tantangan/isu` | Metafora maritim asing (*navigate challenges*) | menghadapi kendala, mengatasi persoalan, menyiasati |
| `Permadani / Tapestri [gagasan/budaya]` | Metafora tekstil klise (*rich tapestry*) | keberagaman, jalinan ide, perpaduan wawasan |
| `Mercusuar [harapan/inovasi]` | Metafora puitik klise (*beacon of*) | tumpuan, pedoman, acuan, panutan |
| `Solusi/pendekatan yang tangguh` | Kalk kaku dari *robust* di luar konteks fisik | solusi andal, metode mantap, sistem solid |
| `Interaksi dinamis antara X dan Y` | Kalk formulaik dari *interplay* | hubungan timbal balik, kaitan antara X dan Y |
| `Pemahaman yang bernuansa` | Kata pengisi abstrak (*nuanced*) | pemahaman mendalam, telaah utuh, pembacaan cermat |
| `Menjembatani kesenjangan...` | Metafora manajerial klise (*bridge the gap*) | mengatasi celah, menyelaraskan perbedaan |
| `Membuka potensi dari...` | Klise promosi AI (*unlock the potential*) | menggali potensi, mengoptimalkan, memaksimalkan manfaat |
| `Dari X hingga Y...` (di awal kalimat) | Kalk pembuka cakupan kaku (*ranging from*) | sebut langsung cakupan atau uraikan dalam kalimat |
| `...di mana [klausa non-tempat]` | Kalk kata penghubung Inggris (*where / in which*) | `tempat` (jika lokasi), `ketika`, `yang`, atau pecah kalimat |
| `Dalam hal [aspek]...` | Kalk preposisi kaku (*in terms of*) | dari segi, terkait, soal, pada aspek (atau sebut langsung) |
| `Berfungsi/hadir sebagai...` | Penghindaran kopula lugas (*serves/stands as*) | adalah, menjadi, berperan sebagai, atau verba aktif langsung |
| `...sekaligus menggarisbawahi/memastikan...` | Klausa ekor partisipial semu (*...highlighting/ensuring...*) | potong ekor klise atau jadikan kalimat terpisah jika faktual |
| `Penting untuk dicatat bahwa...` | Tiruan subjek semu (*it is important to note that*) | perlu dicatat bahwa, patut diingat, (atau hapus frasa) |
| `Tidak dapat dimungkiri bahwa...` | Pengisi jeda pembuka kalimat klise | sesungguhnya, nyatanya, (atau langsung ke inti argumen) |
| `Bukan hanya X, tetapi juga Y` | Formula dikotomi kaku (*Not only X, but Y*) | sebut langsung kedua poin secara sejajar tanpa kontras semu |
| `Di era [teknologi/digital] yang...` | Klise pembuka generik AI (*In today's era...*) | langsung masuk ke topik atau konteks spesifik |
| `Ke depannya, diharapkan [sinergi/semua pihak]...` | Penutup khotbah/harapan normatif khas LLM | hapus basa-basi penutup; akhiri pada temuan konkret terakhir |

</details>

## Integritas Fakta & Etika

> [!IMPORTANT]
> Manusiakan dibuat untuk memoles draf pemikiran aslimu agar jernih dan nyaman dibaca, bukan untuk memalsukan data atau menyamarkan plagiarisme. Angka, nama tokoh, sitasi, dan klaim data dari naskah asal wajib dijaga utuh tanpa tambahan karangan.

## Lisensi

Dirilis di bawah [MIT License](LICENSE). Hak Cipta (c) 2026 dyokism.

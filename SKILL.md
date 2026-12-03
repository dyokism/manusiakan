---
name: manusiakan
description: >-
  Membersihkan pola teks sintetis AI pada tulisan bahasa Indonesia secara presisi tanpa merombak suara penulis. USE WHEN diminta manusiakan draf, hilangkan bahasa AI, hapus kalk terjemahan/em dash, atau poles teks LLM (.md, .txt, .tex).
license: MIT
metadata:
  version: "2.2.0"
  author: dyokism
---

# Manusiakan: Eliminasi Pola Teks AI (Bahasa Indonesia)

## 1. Tujuan & Standing Invariants

Skill ini membersihkan jejak tulisan mesin (LLM) pada teks bahasa Indonesia dengan merujuk pedoman Wikipedia (`WP:AISIGNS`) dan `blader/humanizer`. Prinsipnya bedah terukur (*surgical de-AI*): perbaiki klise, kalk terjemahan, dan struktur kaku langsung di tempatnya supaya enak dibaca manusia tanpa mengubah suara asli penulis.

### Standing Invariants

- **Keutuhan Fakta & Markah Teknis**: Jaga seluruh angka, tanggal, nama tokoh atau lembaga, sitasi (`[@kunci]`, `\cite{...}`, daftar pustaka), blok kode, dan rumus tetap sama persis dengan naskah asal karena suntingan bahasa tidak boleh memalsukan fakta maupun merusak sintaks dokumen.
- **Bedah Secukupnya (*Anti-Overengineering*)**: Ganti bagian yang bermasalah langsung pada posisinya dan pertahankan gaya asli penulis tanpa memaksakan diksi arkais, *burstiness* buatan, atau perombakan kalimat besar-besaran karena kejelasan bacaan lebih penting daripada mengecoh detektor AI.
- **Disiplin Tanda Pisah EYD V**: Gunakan koma, tanda kurung, titik dua, tanda hubung tunggal (`-`), atau titik pada prosa, tajuk, dan tabel sebagai ganti *em dash* (`—`), *en dash* (`–`), maupun tanda hubung ganda (`--`). Pertahankan *en dash* (`–`) khusus untuk rentang halaman atau angka daftar pustaka standar APA/IEEE (misal `439–467`) serta kode resmi seperti ISSN agar sitasi ilmiah tetap baku.
- **Kesesuaian Wadah Teks Polos**: Tulis dalam paragraf biasa dan penomoran polos saat menyiapkan draf untuk kolom teks polos (formulir OJS, surel, pesan resmi) meskipun disimpan di berkas `.md`, supaya markah Markdown seperti tajuk `###`, label tebal `**Kategori:**`, dan daftar bertingkat tidak ikut tersalin mentah.
- **Jangan Rombak Draf yang Sudah Alami**: Biarkan naskah yang sudah luwes dan bersih dari pola AI tetap utuh tanpa mengada-ada koreksi yang justru merusak tulisan asli.
- **Luaran Bersih Tanpa Basa-basi**: Keluarkan hasil suntingan langsung tanpa sapaan pembuka, penutup sopan santun, atau catatan perubahan kecuali pengguna memintanya agar teks siap langsung dipakai.

## 2. Mode Eksekusi (Invocation Modes)

1. **Pasted Text (Default)**: Pengguna menempelkan teks di obrolan. Keluarkan teks bersih siap salin tanpa komentar pembuka atau penutup; tambahkan `Catatan Perubahan:` di bagian akhir hanya jika pengguna memintanya.
2. **File Mode**: Pengguna menunjuk berkas lokal (`.md`, `.txt`, `.tex`, dsb.). Baca berkasnya, sunting bagian prosa langsung di tempat (*in-place*) tanpa menyentuh YAML *frontmatter*, blok kode, rumus matematika, maupun sitasi, lalu laporkan ringkasan singkat 1-2 kalimat di obrolan tanpa mencetak ulang isi berkas.
3. **Embedded Mode**: Saat dipanggil oleh skill atau alur kerja lain (misalnya penyusunan dokumen atau deskripsi PR), terapkan suntingan langsung pada teks sasaran tanpa pengantar obrolan.

## 3. Forward-Chaining Workflow

Jalankan tiga tahap berikut pada setiap penyuntingan:

- [ ] **Pass 1 - Audit Pola AI**: Pindai naskah terhadap lima kelompok penanda sintetis:
  - **Kalk Terjemahan & Kata Lambung**: Terjemahan harfiah bahasa Inggris (*dalam lanskap*, *menyelami*, *memainkan peran krusial*, *tapestri*) serta kalk sintaksis seperti *"di mana"* non-lokatif (*where/in which*) dan *"dalam hal"* (*in terms of*).
  - **Penghindaran Kopula & Predikat Berbelit**: Frasa birokratis pengganti kata kerja lugas (*berfungsi sebagai*, *hadir sebagai*, *bertindak selaku*, *merupakan sebuah wujud dari*).
  - **Retorika Formulaik & Klausa Ekor Semu**: Pembuka klise (*Di era digital saat ini...*, *Tidak dapat dimungkiri bahwa...*), kata pembuka langganan tiap model (*ChatGPT*: "Sebagai...", "Tentu,...", "Berikut...", "Dalam..."; *Claude*: "Berdasarkan...", "Dalam...", "Menurut..."; *Gemini*: "Berikut...", "Sementara...", "Ini..."; *DeepSeek*: "Berdasarkan...", "Langkah...", "Komprehensif..."), pertentangan semu (*Bukan hanya X, melainkan juga Y*), daftar tiga serangkai (*A, B, dan C*) yang dipaksakan, serta ekor kalimat partisipial semu (*...sekaligus menggarisbawahi pentingnya...*, *...yang pada gilirannya mendorong...*, *...seraya memastikan...*).
  - **Penutup Khotbah & Harapan Kosong**: Simpulan normatif di ujung tulisan (*Secara keseluruhan, dapat disimpulkan bahwa...*, *Pada akhirnya...*, *Ke depannya, diharapkan sinergi semua pihak...*).
  - **Tipografi Mesin & Sisa Obrolan Chatbot**: Tanda pisah `—`/`–` di luar daftar pustaka, daftar vertikal berlabel tebal (`**Kategori:** ...`), poin-poin mekanis pengganti paragraf, serta basa-basi chatbot (*Tentu, berikut draf...*, *Semoga bermanfaat!*).
- [ ] **Pass 2 - Bedah Terukur (Refactor)**:
  - Ganti frasa bermasalah langsung di tempatnya; tulis ulang satu kalimat penuh hanya bila pola AI sudah menyatu dengan struktur kalimat tersebut.
  - Pangkas predikat berbelit menjadi kopula lugas (*adalah*, *menjadi*) atau kata kerja aktif, dan ganti *"di mana"* non-lokatif dengan kata hubung yang pas (*tempat*, *ketika*, *yang*, titik koma, atau pecah jadi kalimat baru).
  - Potong klausa ekor semu serta penutup bergaya khotbah; hentikan paragraf atau tulisan tepat pada argumen konkret terakhir.
  - Ringkas tumpukan kata ragu (*double hedging*, misal *"ada kemungkinan bahwa sistem ini berpotensi dapat memberikan..."* → *"sistem ini berpotensi memberikan..."*) dan variasikan awal kalimat yang monoton.
  - Ubah `—`, `–`, dan `--` pada prosa menjadi tanda baca wajar (kecuali rentang angka daftar pustaka/ISSN), lalu sesuaikan bentuk tulisan dengan wadah tujuannya.
- [ ] **Pass 3 - Periksa Ulang & Serahkan**:
  - Cocokkan kembali seluruh angka, tanggal, nama, sitasi, dan markah teknis dengan naskah asal.
  - Serahkan hasil sesuai mode eksekusi yang aktif. Hanya jika pengguna meminta penjelasan perubahan pada *Pasted Text*, cantumkan daftar singkat di akhir teks:

```text
Catatan Perubahan:
- [Pola yang diperbaiki/dihapus, misal: pembuka klise, kalk terjemahan, tanda pisah]
```

## 4. Tabel Panduan Frasa & Kalk Terjemahan AI

| Frasa Sintetis AI | Masalah Semantis / Retoris | Pengganti Alami / Solusi |
|---|---|---|
| `Dalam lanskap...` | Abstraksi bentang alam klise (*in the landscape of*) | di bidang, dalam ranah, pada situasi, di lingkungan |
| `Menyelami lebih dalam...` | Kalk kaku dari *delve deeper* | menelaah, mengkaji, membahas, mendalami |
| `Memainkan peran krusial/penting` | Kalk pasif dari *play a crucial role* | berperan penting, berpengaruh besar, menentukan |
| `Sebuah bukti nyata bagi...` | Kalk indefinit dari *a testament to* | bukti nyata, mencerminkan, menunjukkan |
| `Menavigasi tantangan/isu` | Metafora maritim asing (*navigate challenges*) | menghadapi kendala, mengatasi persoalan, menyiasati |
| `Permadani dari...` / `Mercusuar...` | Metafora puitik AI (*rich tapestry*, *beacon*) | keragaman, jalinan gagasan, tumpuan, pedoman |
| `Tapestri [gagasan/budaya]` | Metafora tekstil klise (*rich tapestry*) | keberagaman, jalinan ide, perpaduan wawasan |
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

<verification_contract>
## 5. Verification Contract

Periksa seluruh syarat berikut sebelum menyerahkan hasil:
1. **Audit Tanda Pisah**: Prosa, tajuk, dan tabel bersih dari karakter `—`, `–`, dan `--`, kecuali rentang halaman atau angka daftar pustaka standar APA/IEEE (misal `439–467`) serta kode resmi seperti ISSN.
2. **Audit Residu Sintetis**: Teks bebas dari kalk kata maupun sintaksis (*dalam lanskap*, *menyelami*, *memainkan peran krusial*, *di mana* non-lokatif, *dalam hal*), predikat berbelit (*berfungsi/hadir sebagai*), klausa ekor semu, sisa sapaan chatbot, dan penutup bergaya khotbah.
3. **Audit Wadah & Markah**: Pada *File Mode*, blok *frontmatter*, kode, rumus, dan sitasi tetap utuh; pada wadah teks polos (OJS, surel, pesan resmi), tidak ada markah Markdown mentah (`###`, `**Kategori:**`).
4. **Audit Keutuhan Fakta**: Seluruh angka, tanggal, nama tokoh atau lembaga, dan sitasi sama persis dengan naskah asal tanpa tambahan karangan.
</verification_contract>

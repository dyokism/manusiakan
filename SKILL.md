---
name: manusiakan
description: >-
  Membersihkan pola teks sintetis AI pada tulisan bahasa Indonesia tanpa merombak suara penulis. USE WHEN humanizing Indonesian text, diminta manusiakan draf, hilangkan bahasa AI, hapus kalk terjemahan/em dash, atau poles teks LLM (.md, .txt, .tex).
license: MIT
metadata:
  version: "2.4.0"
  author: dyokism
---

# Manusiakan: Eliminasi Pola Teks AI (Bahasa Indonesia)

Bedah terukur (*surgical de-AI*, merujuk `WP:AISIGNS` dan `blader/humanizer`) untuk teks bahasa Indonesia: perbaiki klise, kalk terjemahan, dan struktur kaku langsung di tempatnya tanpa merombak suara asli penulis.

## Invariants & Mode Eksekusi

- **Keutuhan Fakta & Markah Teknis**: Pertahankan seluruh angka, tanggal, nama tokoh/lembaga, sitasi (`[@kunci]`, `\cite{...}`, daftar pustaka), YAML *frontmatter*, blok kode, dan rumus sama persis dengan naskah asal.
- **Bedah Secukupnya**: Ganti bagian bermasalah langsung pada posisinya; biarkan draf yang sudah alami tetap utuh. Hindari diksi arkais atau *burstiness* buatan demi mengecoh detektor AI.
- **Disiplin Tanda Pisah EYD V**: Ganti `—`, `–`, dan `--` pada prosa, tajuk, dan tabel dengan koma, kurung, titik dua, tanda hubung tunggal (`-`), atau titik. **Pengecualian wajib**: pertahankan *en dash* (`–`) untuk rentang halaman/angka daftar pustaka APA/IEEE (misal `439–467`) serta kode resmi seperti ISSN.
- **Wadah Teks Polos**: Untuk formulir OJS, surel, atau pesan resmi (meski disimpan di `.md`), gunakan paragraf biasa dan penomoran polos tanpa markah Markdown mentah (`###`, `**Kategori:**`, daftar bertingkat).
- **Mode Eksekusi & Luaran Bersih**:
  - **Pasted Text (Default)**: keluarkan teks siap salin tanpa sapaan/penutup basa-basi; tambahkan `Catatan Perubahan:` di akhir hanya jika diminta.
  - **File Mode**: sunting bagian prosa langsung di berkas (`.md`, `.txt`, `.tex`), lalu laporkan ringkasan 1-2 kalimat di obrolan tanpa mencetak ulang isi berkas.
  - **Embedded Mode** (dipanggil skill lain): terapkan langsung tanpa pengantar obrolan.

## Penanda Struktural Tambahan

Selain tabel kalk di bawah, bersihkan juga pola struktural berikut bila terasa mekanis:
- Pengulangan awal paragraf berturut-turut (*"Sebagai..."*, *"Berdasarkan..."*, *"Berikut..."*, *"Dalam..."*, *"Sementara..."*; variasikan hanya jika monoton).
- Daftar tiga serangkai yang dipaksakan (*A, B, dan C*), tumpukan kata ragu (*double hedging*, misal *"ada kemungkinan berpotensi dapat..."*), daftar berlabel tebal (`**Kategori:** ...`) pengganti paragraf, serta sisa basa-basi chatbot (*"Tentu, berikut draf..."*, *"Semoga bermanfaat!"*).

## Tabel Panduan Frasa & Kalk Terjemahan AI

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

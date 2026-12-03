# Manusiakan

[![Lisensi MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Versi](https://img.shields.io/badge/version-2.2.0-green.svg)](CHANGELOG.md)

Pernah baca draf tulisan yang langsung kebongkar kalau itu buatan AI? Kalimat pembuka klise *"Di era digital saat ini..."*, frasa terjemahan kaku kayak *"memainkan peran krusial"*, atau taburan em dash (`—`) di mana-mana.

**Manusiakan** hadir buat membersihkan semua penyakit teks sintetis itu secara presisi (surgical). Filosofinya sederhana: **fokus kenyamanan baca manusia, bukan ngibulin detektor**.

Kami nggak merombak suara aslimu atau memaksakan kosakata berat layaknya sastra lama. Frasa yang bermasalah diperbaiki langsung pada tempatnya, alur argumenmu tetap utuh, dan fakta tidak diutak-atik sama sekali.

## Contoh Transformasi (Sebelum & Sesudah)

Biar kelihatan bedanya, intip contoh bedah terukur di bawah ini:

**Sebelum (Draf Sintetis AI):**
> Di era digital yang berkembang pesat saat ini, keberadaan media sosial memainkan peran krusial dalam membentuk pola perilaku konsumtif generasi muda. Tidak dapat dimungkiri bahwa berbagai platform—mulai dari Instagram, TikTok, hingga e-commerce—terus membombardir pengguna dengan konten promosi yang persuasif. Akibatnya, terjadi peningkatan kecenderungan pembelian impulsif di mana mahasiswa sering kali memprioritaskan gaya hidup daripada kebutuhan esensial mereka demi menavigasi tuntutan validasi sosial di lanskap modern.

**Sesudah (Hasil Bedah Presisi `manusiakan`):**
> Keberadaan media sosial sangat memengaruhi pola perilaku konsumtif generasi muda. Berbagai platform seperti Instagram, TikTok, dan e-commerce terus membombardir pengguna dengan konten promosi yang persuasif. Akibatnya, tren pembelian impulsif meningkat; mahasiswa kerap memprioritaskan gaya hidup dibanding kebutuhan pokok demi memenuhi validasi sosial di lingkungannya.

## Lima Kluster yang Dibersihkan

Manusiakan bekerja lewat audit 3-pass (Audit, Refactor, Finalisasi) yang menyasar 5 kluster utama penanda AI berbasis standar [WP:AISIGNS](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing):

1. **Kalk Terjemahan & Inflasi Leksikal**: Frasa klise dan kalk harfiah bahasa Inggris (*dalam lanskap*, *menyelami*, *memainkan peran krusial*) serta kalk sintaksis seperti *"di mana"* non-lokatif dan *"dalam hal"*.
2. **Penghindaran Kopula & Predikat Birokratis**: Konstruksi berbelit pengganti predikat lugas (*berfungsi sebagai*, *hadir sebagai*, *merupakan sebuah wujud dari*).
3. **Retorika Struktural & Klausa Ekor Semu**: Pembuka generik (*Di era modern...*, *Tidak dapat dimungkiri bahwa...*), pertentangan semu (*Bukan hanya X, melainkan juga Y*), enumerasi triadik (*A, B, dan C*) mekanis, serta klausa ekor partisipial semu (*...sekaligus menggarisbawahi pentingnya...*).
4. **Penutup Khotbah & Harapan Normatif**: Simpulan generik di akhir naskah (*Pada akhirnya...*, *Ke depannya, diharapkan sinergi semua pihak...*).
5. **Tipografi Mesin & Artefak Chatbot**: Tanda pisah em dash (`—`) berulang di luar daftar pustaka, daftar tebal vertikal (`**Kategori:** ...`), bullet points mekanis pengganti narasi, serta basa-basi pembuka/penutup khas LLM.

## Tabel Panduan Cepat Kalk Terjemahan

Berikut beberapa kalk terjemahan bahasa Inggris yang paling sering lolos di draf AI dan padanan wajarnya:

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
| `Bukan hanya X, tetapi juga Y` | Formula dikotomi kaku (*Not only X, but Y*) | sebut langsung kedua poin sejajar tanpa kontras semu |
| `Di era [teknologi/digital] yang...` | Klise pembuka generik AI (*In today's era...*) | langsung masuk ke topik atau konteks spesifik |
| `Ke depannya, diharapkan [sinergi/semua pihak]...` | Penutup khotbah/harapan normatif khas LLM | hapus basa-basi penutup; akhiri pada temuan konkret terakhir |

## Cara Pasang & Pemakaian

Panggil skill dengan perintah `/manusiakan`, *"manusiakan naskah ini"*, atau *"hilangkan gaya bahasa AI di draf berikut"*.

### Claude Code

Pasang langsung lewat marketplace plugin Claude Code:
```bash
/plugin marketplace add dyokism/manusiakan
/plugin install manusiakan@manusiakan
```

Atau pasang via skills CLI:
```bash
npx skills add dyokism/manusiakan --global --agent claude-code
```

### Google Antigravity

Klon langsung ke direktori skills Antigravity lokalmu:
```bash
git clone https://github.com/dyokism/manusiakan.git ~/.gemini/config/skills/manusiakan
```

### Claude Desktop & Claude.ai (Web)

1. Buka halaman [Releases](https://github.com/dyokism/manusiakan/releases).
2. Unduh bundle `manusiakan.skill`.
3. Buka menu **Settings → Capabilities / Skills**, lalu unggah arsipnya.

### Agen Lainnya (Codex, OpenCode, Cursor, dsb.)

```bash
npx skills add dyokism/manusiakan --global --agent '*'
```

## Integritas Fakta & Etika

Manusiakan dirancang untuk memoles draf pemikiran aslimu agar jernih dan nyaman dibaca.

> [!IMPORTANT]
> Skill ini bukan sarana fabrikasi data demi plagiarisme. Angka, nama tokoh, sitasi, dan klaim data dari naskah asal wajib dijaga utuh tanpa tambahan karangan.

## Lisensi

Dirilis di bawah lisensi terbuka [MIT License](LICENSE). Hak Cipta (c) 2026 dyokism.

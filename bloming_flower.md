# Prompt Proyek: Animasi Bunga Mekar Sinkron dengan Lagu

## Peran

Bertindaklah sebagai Python Developer yang berpengalaman dalam animasi 2D, pemrosesan audio, dan sinkronisasi multimedia. Bangun aplikasi Python yang menampilkan animasi bunga mekar secara sinematik, disertai lirik lagu **“Merry Christmas, Please Don't Call”** di sisi kanan bunga.

Hasil akhirnya harus berupa program Python yang benar-benar dapat dijalankan, memiliki struktur kode yang rapi, mudah dikonfigurasi, dan sinkron dengan audio lagu yang disediakan pengguna.

---

## 1. Referensi visual

Gunakan gambar referensi yang dilampirkan pengguna sebagai acuan utama bentuk dan warna bunga.

Sebelum menjalankan program, salin gambar referensi ke dalam proyek dengan struktur:

```text
assets/
└── reference_flower.webp
```

Jika nama atau format file berbeda, sesuaikan path-nya di konfigurasi.

### Karakteristik bunga yang harus dipertahankan

- Satu bunga besar berada di sisi kiri layar.
- Bentuk menyerupai bunga hibiscus dengan kelopak lebar, tipis, lembut, dan sedikit bergelombang.
- Warna dominan biru muda, putih kebiruan, dan sedikit gradasi merah muda di bagian pusat bunga.
- Bagian tengah bunga memiliki putik kecil berwarna kuning.
- Latar belakang hitam pekat.
- Pencahayaan lembut, detail kelopak terlihat, dan kesan visual elegan serta sedikit dreamy.
- Jangan mengubahnya menjadi bunga kartun sederhana atau bunga geometris.

Gambar referensi digunakan sebagai panduan visual. Buat animasi kelopak yang dapat bergerak secara bertahap. Jangan hanya memperbesar gambar bunga statis untuk memberi kesan mekar.

---

## 2. Tujuan aplikasi

Buat animasi audiovisual dengan komposisi:

```text
┌──────────────────────────────────────────────────────────────┐
│                                                              │
│       BUNGA MEKAR                  LIRIK LAGU                 │
│                                                              │
│       [Animasi bunga]              Teks lirik tampil di sini  │
│                                                              │
│                                                              │
│                    [Progress / visualisasi audio]             │
└──────────────────────────────────────────────────────────────┘
```

Ketentuan tata letak:

- Gunakan layar horizontal dengan rasio 16:9.
- Latar belakang hitam.
- Bunga berada di bagian kiri dan menjadi fokus visual.
- Area lirik berada di bagian kanan.
- Berikan jarak yang cukup antara bunga dan teks.
- Gunakan font yang elegan, tipis, dan mudah dibaca.
- Teks berwarna putih atau putih kebiruan.
- Baris lirik yang sedang dinyanyikan harus lebih terang atau sedikit lebih besar daripada baris lainnya.
- Gunakan transisi opacity (fade-in dan fade-out) yang lembut.
- Jangan menampilkan seluruh lirik sekaligus.

---

## 3. Animasi bunga

Buat animasi bunga yang berkembang dari kuncup hingga mekar sempurna.

### Tahapan animasi

1. **Kuncup**
   - Kelopak masih tertutup dan mengarah ke pusat.
   - Bunga terlihat kecil.
   - Gerakan sangat halus, hampir tidak terlihat.

2. **Mulai mekar**
   - Kelopak luar mulai terbuka.
   - Setiap kelopak bergerak dari pusat ke arah luar.
   - Pembukaan tidak boleh terjadi serentak secara kaku.

3. **Mekar sebagian**
   - Kelopak semakin melebar.
   - Bentuk bunga mulai menyerupai referensi.
   - Tambahkan sedikit gerakan melengkung atau rotasi pada kelopak.

4. **Mekar sempurna**
   - Seluruh kelopak terbuka.
   - Bentuk, warna, dan komposisi mendekati gambar referensi.
   - Pertahankan posisi bunga dengan gerakan floating yang sangat kecil.

5. **Gerakan setelah mekar**
   - Bunga tetap hidup melalui gerakan lembut.
   - Tambahkan variasi kecil pada sudut kelopak atau efek cahaya.
   - Hindari gerakan berlebihan yang mengganggu pembacaan lirik.

### Persyaratan teknis animasi

- Gunakan interpolasi easing seperti `ease_in_out` agar pergerakan tidak kaku.
- Setiap kelopak sebaiknya memiliki waktu mulai, durasi, sudut awal, dan sudut akhir masing-masing.
- Gunakan alpha/transparency untuk transisi yang lembut.
- Animasi harus berjalan berdasarkan waktu audio, bukan berdasarkan jumlah frame semata.
- Gunakan delta time atau timestamp agar kecepatan animasi tetap konsisten pada FPS yang berbeda.
- Targetkan 30–60 FPS.
- Pastikan gerakan tidak patah-patah.

### Pendekatan pembuatan bunga

Prioritaskan pendekatan berikut:

1. Jika memungkinkan, pisahkan atau gambar ulang kelopak sebagai beberapa layer transparan.
2. Animasi setiap kelopak menggunakan transformasi rotasi, posisi, skala, dan opacity.
3. Gunakan gambar referensi sebagai acuan bentuk, bukan sebagai satu-satunya objek animasi.
4. Jika pemisahan kelopak dari gambar tidak memungkinkan, buat bentuk kelopak menggunakan kurva Bézier atau polygon dengan gradasi warna.
5. Pastikan hasil akhir tetap mendekati bunga pada referensi, bukan bunga generik.

---

## 4. Audio dan sinkronisasi lagu

Gunakan file audio lagu yang disediakan pengguna. Jangan mengunduh atau menyertakan rekaman lagu secara otomatis. Sediakan konfigurasi agar pengguna dapat memasukkan file audio lokal yang dimilikinya.

Contoh struktur:

```text
assets/
├── reference_flower.webp
└── song_audio.mp3
```

### Ketentuan sinkronisasi

- Audio menjadi sumber waktu utama (master clock).
- Animasi bunga dan kemunculan lirik harus mengikuti posisi pemutaran audio.
- Jangan mengandalkan durasi perkiraan untuk menentukan kapan lirik muncul.
- Gunakan timestamp awal dan akhir untuk setiap baris lirik.
- Timestamp harus disesuaikan dengan vokal pada rekaman lagu yang benar-benar digunakan.
- Analisis tempo atau beat otomatis boleh digunakan sebagai bantuan, tetapi jangan menganggap beat selalu sama dengan waktu vokal.
- Jika hasil deteksi otomatis tidak akurat, sediakan file konfigurasi timestamp yang bisa diedit secara manual.
- Pastikan transisi teks terjadi sesuai saat penyanyi mulai menyanyikan baris tersebut.
- Jangan menampilkan baris terlalu cepat atau terlambat.
- Jangan mengubah urutan, ejaan, atau susunan kata dari lirik yang diberikan.

**Penting:** Jangan mengarang timestamp lirik. Program harus menyediakan mekanisme untuk menyelaraskan timestamp dengan audio aktual. Jika timestamp belum dikalibrasi, tampilkan nilai placeholder yang jelas dan minta pengguna melakukan penyesuaian, bukan mengklaim sinkronisasi sudah akurat.

---

## 5. Lirik dan urutan kemunculan teks

Gunakan lirik berikut persis sesuai urutan dan ejaan yang diberikan:

1. I would rather burn forever
2. But you should know that I died slow
3. Running through the halls of your haunted home
4. And the toughest part is that we both know
5. What happened to you
6. Why you're out on your own
7. Merry Christmas, please don't call

### Aturan tampilan lirik

- Tampilkan satu baris utama pada satu waktu.
- Teks muncul tepat ketika baris tersebut mulai dinyanyikan.
- Teks menghilang atau berganti secara halus setelah baris selesai.
- Gunakan fade-in dan fade-out.
- Baris aktif memiliki opacity 100%.
- Baris yang belum dinyanyikan tidak boleh muncul lebih awal.
- Hindari memotong kata atau menampilkan teks terlalu cepat.
- Untuk baris yang panjang, sesuaikan ukuran font atau lebar area teks agar tetap terbaca.
- Jangan menambahkan lirik lain yang tidak tercantum di atas.

### Format data timestamp

Buat file konfigurasi terpisah, misalnya `lyrics_timing.json`, dengan format seperti berikut:

```json
[
  {
    "text": "I would rather burn forever",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "But you should know that I died slow",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "Running through the halls of your haunted home",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "And the toughest part is that we both know",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "What happened to you",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "Why you're out on your own",
    "start": 0.0,
    "end": 0.0
  },
  {
    "text": "Merry Christmas, please don't call",
    "start": 0.0,
    "end": 0.0
  }
]
```

Nilai `0.0` di atas hanya placeholder. Ganti dengan timestamp hasil pencocokan terhadap audio yang digunakan.

---

## 6. Sinkronisasi bunga dengan lirik

Mekarnya bunga harus memiliki hubungan emosional dan temporal dengan lirik.

Gunakan pembagian progres berikut sebagai arahan artistik awal:

| Bagian | Lirik | Arahan animasi |
|---|---|---|
| 1 | I would rather burn forever | Bunga mulai membuka dari kondisi kuncup. |
| 2 | But you should know that I died slow | Kelopak luar mulai terbuka lebih lebar. |
| 3 | Running through the halls of your haunted home | Kelopak bergerak perlahan dan bunga mulai terlihat jelas. |
| 4 | And the toughest part is that we both know | Sebagian besar kelopak mulai terbuka. |
| 5 | What happened to you | Bunga mendekati kondisi mekar sempurna. |
| 6 | Why you're out on your own | Kelopak menyelesaikan gerakan pembukaannya. |
| 7 | Merry Christmas, please don't call | Bunga berada dalam kondisi mekar sempurna dan menjadi fokus visual. |

Pembagian di atas adalah arahan visual, bukan timestamp final.

### Ketentuan penting

- Waktu setiap perubahan animasi harus dikaitkan dengan timestamp audio.
- Gunakan timestamp awal dan akhir baris lirik sebagai referensi untuk progres bunga.
- Jangan memaksakan satu tahap animasi selesai tepat pada pergantian baris jika durasi vokalnya tidak mendukung.
- Pergerakan kelopak harus mengikuti durasi dan dinamika musik.
- Jika lagu memiliki jeda instrumental, manfaatkan jeda tersebut untuk gerakan lanjutan yang lembut.
- Bunga idealnya sudah mekar sempurna pada bagian akhir lirik terakhir.
- Jika durasi lagu tidak cocok dengan pembagian di atas, sesuaikan progres animasi berdasarkan audio aktual.

---

## 7. Teknologi dan library Python

Gunakan library yang sesuai dengan kebutuhan:

- `pygame` untuk window, rendering, animasi, dan pengelolaan audio.
- `Pillow` untuk membaca, mengolah, dan menyiapkan gambar.
- `numpy` untuk perhitungan transformasi dan interpolasi.
- `librosa` untuk analisis tempo, beat, dan karakteristik audio jika diperlukan.
- `json` untuk membaca konfigurasi timestamp lirik dan animasi.
- `math` untuk perhitungan sudut, kurva, dan gerakan kelopak.

Jangan menggunakan library yang tidak diperlukan. Utamakan aplikasi yang ringan dan mudah dijalankan di Windows.

---

## 8. Struktur folder proyek

Buat proyek dengan struktur berikut:

```text
blooming_flower_animation/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── reference_flower.webp
│   └── song_audio.mp3
│
├── data/
│   ├── lyrics_timing.json
│   └── bloom_timing.json
│
├── src/
│   ├── __init__.py
│   ├── flower.py
│   ├── petal.py
│   ├── lyric_display.py
│   ├── audio_manager.py
│   ├── animation_controller.py
│   └── easing.py
│
└── output/
    └── (hasil render video jika fitur ekspor diaktifkan)
```

### Tanggung jawab setiap file

- `main.py`: menjalankan aplikasi dan mengatur game loop.
- `config.py`: mengatur resolusi, FPS, warna, ukuran font, dan path aset.
- `flower.py`: mengatur objek bunga dan seluruh kelopaknya.
- `petal.py`: mengatur bentuk, posisi, rotasi, skala, warna, dan animasi setiap kelopak.
- `lyric_display.py`: mengatur teks, pergantian baris, dan efek fade.
- `audio_manager.py`: memuat, memutar, menjeda, dan membaca posisi audio.
- `animation_controller.py`: menghubungkan waktu audio dengan progres bunga dan lirik.
- `easing.py`: menyediakan fungsi interpolasi gerakan.
- `lyrics_timing.json`: menyimpan timestamp awal dan akhir setiap baris lirik.
- `bloom_timing.json`: menyimpan timestamp tahapan mekar bunga.

---

## 9. Kontrol aplikasi

Sediakan kontrol keyboard berikut:

- `SPACE`: pause dan resume audio serta animasi.
- `R`: mengulang animasi dan audio dari awal.
- `ESC`: keluar dari aplikasi.
- `LEFT`: mundur beberapa detik.
- `RIGHT`: maju beberapa detik.

Saat audio dijeda, animasi dan pergantian lirik juga harus berhenti. Saat audio dilanjutkan, semuanya harus kembali mengikuti posisi audio yang sebenarnya.

Saat pengguna melakukan seek dengan tombol kiri atau kanan, posisi lirik dan progres bunga harus dihitung ulang dari timestamp audio terbaru.

---

## 10. Kualitas visual dan pengalaman pengguna

Hasil akhir harus memiliki karakter:

- Minimalis.
- Elegan.
- Sinematik.
- Lembut.
- Sedikit dreamy dan emosional.

Hindari:

- Efek visual berlebihan.
- Warna yang terlalu mencolok.
- Teks yang terlalu besar.
- Animasi kelopak yang patah-patah.
- Gerakan bunga yang tidak berhubungan dengan musik.
- Pergantian lirik yang tidak sesuai vokal.
- Tampilan seperti slideshow gambar statis.

Buat komposisi yang tetap nyaman dilihat sepanjang lagu.

---

## 11. Pengujian dan validasi

Sebelum menyatakan aplikasi selesai, pastikan:

1. Aplikasi dapat dijalankan tanpa error.
2. Audio dapat diputar dan dijeda.
3. Gambar referensi dapat dimuat.
4. Bunga benar-benar mengalami perubahan bentuk dari kuncup hingga mekar.
5. Setiap baris lirik muncul sesuai timestamp.
6. Tidak ada baris yang tertukar atau terlewat.
7. Sinkronisasi tetap benar setelah pause, resume, restart, dan seek.
8. Animasi berjalan konsisten pada FPS yang berbeda.
9. Teks terbaca dan tidak keluar dari area layar.
10. Bunga sudah mencapai kondisi mekar sempurna pada bagian akhir yang telah ditentukan.

Jika tersedia fitur ekspor, tambahkan opsi untuk merender hasil menjadi video MP4 dengan audio. Sinkronisasi video hasil ekspor harus tetap mengikuti timestamp audio, bukan sekadar merekam tampilan layar.

---

## 12. Instruksi output dari AI coding assistant

Bangun seluruh kode proyek, bukan hanya memberikan potongan kode atau pseudocode.

Ketika menghasilkan kode:

1. Tampilkan struktur folder proyek.
2. Berikan isi lengkap setiap file Python.
3. Berikan isi `requirements.txt`.
4. Berikan contoh `lyrics_timing.json` dan `bloom_timing.json`.
5. Berikan instruksi instalasi library.
6. Berikan cara memasukkan audio dan gambar referensi.
7. Berikan cara menjalankan program di Windows melalui terminal.
8. Jelaskan cara mengkalibrasi timestamp lirik agar tepat dengan rekaman lagu.
9. Pastikan semua file saling terhubung dan tidak ada import yang hilang.
10. Jangan menyatakan sinkronisasi sudah akurat sebelum timestamp diverifikasi terhadap audio aktual.

**Prioritas utama proyek:** bunga harus terlihat seperti referensi, proses mekarnya harus halus dan bertahap, lirik tampil di sebelah kanan, dan keseluruhan animasi harus mengikuti waktu vokal lagu secara akurat.

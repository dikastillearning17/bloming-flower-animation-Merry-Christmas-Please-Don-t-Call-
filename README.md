🌸 Bunga Mekar: Animasi Sinkron dengan Lagu

Aplikasi Python yang menampilkan bunga mekar secara bertahap dari kuncup, dengan lirik di sisi kanan yang mengikuti waktu audio.

Fitur
12 layer kelopak dari gambar referensi, masing-masing dengan jeda, rotasi, dan skala sendiri
Audio sebagai jam utama animasi dan lirik
Cahaya dan goyangan kelopak mengikuti kerasnya audio
Alat kalibrasi waktu lirik dengan tombol SPASI
Ekspor video MP4 1280×720, 30 FPS
Persiapan

Membutuhkan Python 3.10 atau lebih baru.

bash
pip install -r requirements.txt

Jika pygame gagal dipasang, gunakan pip install pygame-ce.

Siapkan file milik Anda sendiri (tidak disertakan di repo):

assets/song_audio.mp3 sebagai audio.
lirik.md di folder utama, dengan format:
markdown
## 5. Lirik
1. Baris pertama
2. Baris kedua

Kalibrasi saat ini dirancang untuk 7 baris, sesuai data/bloom_timing.json.

Cara Menjalankan

1. Kalibrasi waktu lirik

bash
python sync_lyrics.py lirik.md

Klik jendela, tekan ENTER, lalu tahan SPASI selama tiap baris dinyanyikan. Tekan R untuk mengulang.

2. Putar animasi

bash
python main.py

3. Ekspor video (opsional)

bash
python main.py --export output/hasil.mp4
Kontrol
Tombol	Fungsi
SPACE	Jeda / lanjut
R	Ulang dari awal
← / →	Mundur / maju 3 detik
ESC	Keluar
Struktur Proyek
text
├── main.py              # tampilan, lirik, kontrol, ekspor
├── flower.py            # kelopak dan animasi mekar
├── sync_lyrics.py       # kalibrasi waktu lirik
├── requirements.txt
├── assets/              # gambar referensi dan audio
├── data/                # pengaturan waktu
└── output/              # hasil ekspor
Kustomisasi
Progres mekar: data/bloom_timing.json
Bentuk, jeda, dan pusaran kelopak: daftar PETALS di flower.py
Bentuk kelopak mengikuti assets/reference_flower.png, jadi mengganti gambar berarti menyesuaikan PETALS
Catatan Hak Cipta

Lagu dan lirik adalah milik pemegang hak masing-masing dan tidak disertakan dalam repositori ini.
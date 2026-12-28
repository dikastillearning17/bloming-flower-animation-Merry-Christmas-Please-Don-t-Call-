# Bunga Mekar (Windows, Python 3.10-3.12)
Salin Prompt_Animasi_Bunga_Mekar.md ke folder ini, lalu:

    pip install -r requirements.txt
    python sync_lyrics.py Prompt_Animasi_Bunga_Mekar.md --tap
    python main.py
    python main.py --export output/hasil.mp4

Kalibrasi: tahan SPASI saat satu baris mulai dinyanyikan, lepas saat selesai (7 kali). Ulangi perintahnya jika meleset, atau edit data/lyrics_timing.json.
Kontrol: SPACE jeda/lanjut, R ulang, ESC keluar, panah kiri/kanan seek 3 detik.
Progres mekar: data/bloom_timing.json. Kelopak dan gerakan: flower.py (polygon, jeda, pusaran).

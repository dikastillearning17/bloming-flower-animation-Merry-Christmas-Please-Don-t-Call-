"""python sync_lyrics.py Prompt_Animasi_Bunga_Mekar.md
Teks diambil dari bagian 5 file Markdown Anda; waktunya direkam dari tombol SPASI."""
import json, re, sys
from pathlib import Path
import pygame
from main import ROOT, AUDIO

md = Path(sys.argv[1]).read_text(encoding='utf-8-sig')
texts = re.findall(r'^\d+\.\s+(.+?)\s*$', md.split('## 5.')[1].split('###')[0], re.M)
if not texts: sys.exit('Lirik tidak ditemukan di bagian "## 5." file Markdown.')

pygame.init()
screen = pygame.display.set_mode((900, 260))
pygame.display.set_caption('Kalibrasi lirik')
font = pygame.font.Font(None, 32)
pygame.mixer.music.load(AUDIO)
data, started, down, last, msg, saved = [], False, None, 0.0, '', False

while True:
    playing = started and pygame.mixer.music.get_busy()
    if playing: last = round(pygame.mixer.music.get_pos() / 1000, 2)
    elif down is not None:          # lagu habis saat SPASI masih ditahan
        data.append({'text': texts[len(data)], 'start': down, 'end': last}); down = None
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            if not saved: print(f'BELUM TERSIMPAN: baru {len(data)} dari {len(texts)} baris.')
            sys.exit()
        key = getattr(e, 'key', None)
        if e.type == pygame.KEYDOWN and (key == pygame.K_r or (key == pygame.K_RETURN and not started)):
            data, started, down, last, msg, saved = [], True, None, 0.0, '', False
            pygame.mixer.music.play(); playing = True
        elif key == pygame.K_SPACE and playing and len(data) < len(texts):
            if e.type == pygame.KEYDOWN: down, msg = last, ''
            elif e.type == pygame.KEYUP and down is not None:
                if last - down < .3: msg = 'Terlalu singkat: TAHAN SPASI selama baris dinyanyikan.'
                else: data.append({'text': texts[len(data)], 'start': down, 'end': last})
                down = None
    if len(data) == len(texts) and not saved:
        (ROOT / 'data/lyrics_timing.json').write_text(json.dumps(data, indent=2), encoding='utf-8')
        saved = True
        for n, d in enumerate(data, 1): print(n, d['start'], d['end'])
        print('TERSIMPAN. Jalankan: python main.py')

    if saved: rows = ['Tersimpan. Tutup jendela ini, lalu jalankan: python main.py', 'R = ulang kalibrasi']
    elif not started: rows = ['Klik jendela ini, lalu tekan ENTER untuk memutar lagu.', 'Tahan SPASI saat baris dinyanyikan, lepas saat selesai.', 'Baris pertama: ' + texts[0]]
    elif not playing: rows = [f'Lagu habis, baru {len(data)} dari {len(texts)} baris.', 'Tekan R untuk mengulang.']
    else: rows = [f'Baris {len(data)+1} dari {len(texts)}  ({last:.1f} dtk)', texts[len(data)], 'MEREKAM...' if down is not None else msg or 'R = ulang']
    screen.fill((0, 0, 0))
    for k, row in enumerate(rows):
        screen.blit(font.render(row, True, (225, 233, 255)), (20, 40 + k * 60))
    pygame.display.flip(); pygame.time.wait(10)
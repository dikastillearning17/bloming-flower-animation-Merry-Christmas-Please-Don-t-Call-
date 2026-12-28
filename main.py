import argparse, json, subprocess, textwrap
from pathlib import Path
import numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from flower import Flower, SIZE, smooth
ROOT=Path(__file__).parent; W,H,FPS=1280,720,30
AUDIO=str(ROOT/'assets/song_audio.mp3'); FF=imageio_ffmpeg.get_ffmpeg_exe()
def load(n): return json.loads((ROOT/'data'/n).read_text(encoding='utf-8'))
def font(sz):
    for f in ('C:/Windows/Fonts/segoeuil.ttf','C:/Windows/Fonts/georgia.ttf','DejaVuSans-ExtraLight.ttf','DejaVuSans.ttf'):
        try: return ImageFont.truetype(f,sz)
        except OSError: pass
    return ImageFont.load_default()
class Scene:
    def __init__(self):
        raw=subprocess.run([FF,'-v','error','-i',AUDIO,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(raw,np.int16).astype(float); self.dur=len(x)/8000
        rms=np.array([np.sqrt(np.mean(x[i:i+400]**2)) for i in range(0,len(x),400)])
        self.env=np.clip(np.convolve(rms,np.ones(8)/8,'same')/np.percentile(rms,95),0,1)
        self.lines=load('lyrics_timing.json'); self.bloom=load('bloom_timing.json')
        self.ready=all(l['end']>l['start'] for l in self.lines)
        self.flower=Flower(str(ROOT/'assets/reference_flower.png')); self.font=font(38)
    def progress(self,t):
        if not self.ready: return smooth(t/(self.dur*.85))
        v=self.bloom['progress_at_line_start']; last=self.lines[-1]
        full=last['start']+self.bloom['full_at_fraction_of_last_line']*(last['end']-last['start'])
        return float(np.interp(t,[0]+[l['start'] for l in self.lines]+[full],[0]+v+[1]))
    def frame(self,t):
        e=float(np.interp(t,np.arange(len(self.env))*.05,self.env))
        img=Image.new('RGB',(W,H))
        img.paste(Image.fromarray(self.flower.render(self.progress(t),t,e)),(0,0))
        d=ImageDraw.Draw(img)
        for i,l in enumerate(self.lines):
            nxt=self.lines[i+1]['start'] if i+1<len(self.lines) else self.dur
            out=min(l['end']+.5,nxt)
            if self.ready and l['start']<=t<out: self.text(d,l['text'],min(smooth((t-l['start'])/.2),smooth((out-t)/.3)))
        if not self.ready: self.text(d,'Timestamp belum dikalibrasi',.7)
        d.line((440,690,840,690),fill=(35,40,55),width=2)
        d.line((440,690,440+400*min(t/self.dur,1),690),fill=(160,180,225),width=2)
        return img
    def text(self,d,s,a):
        rows=textwrap.wrap(s,24)
        for k,r in enumerate(rows):
            d.text((960,360+(k-(len(rows)-1)/2)*56),r,font=self.font,anchor='mm',fill=tuple(int(c*a) for c in (225,233,255)))
def export(s,path):
    p=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',AUDIO,
        '-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-shortest',path],stdin=subprocess.PIPE)
    for n in range(int(s.dur*FPS)): p.stdin.write(s.frame(n/FPS).tobytes())
    p.stdin.close(); p.wait()
def play(s):
    import pygame
    pygame.mixer.pre_init(44100); pygame.init()
    screen=pygame.display.set_mode((W,H)); clock=pygame.time.Clock(); m=pygame.mixer.music; m.load(AUDIO)
    base=0.; paused=False
    def now(): return base+max(m.get_pos(),0)/1000
    def seek(t):
        nonlocal base
        base=min(max(t,0),s.dur-.1); m.play(start=base)
        if paused: m.pause()
    seek(0)
    while True:
        for ev in pygame.event.get():
            if ev.type==pygame.QUIT or (ev.type==pygame.KEYDOWN and ev.key==pygame.K_ESCAPE): return
            if ev.type!=pygame.KEYDOWN: continue
            if ev.key==pygame.K_SPACE:
                if not paused and not m.get_busy(): seek(0)
                else: paused=not paused; m.pause() if paused else m.unpause()
            elif ev.key==pygame.K_r: paused=False; seek(0)
            elif ev.key in (pygame.K_LEFT,pygame.K_RIGHT): seek(now()+(3 if ev.key==pygame.K_RIGHT else -3))
        t=now() if paused or m.get_busy() else s.dur
        screen.blit(pygame.image.frombuffer(s.frame(t).tobytes(),(W,H),'RGB'),(0,0))
        pygame.display.flip(); clock.tick(FPS)
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--export'); a=a.parse_args()
    s=Scene(); export(s,a.export) if a.export else play(s)

import cv2, numpy as np
CENTER=np.array([292.,265.]); SIZE=720; ZOOM=1.4
def smooth(x):
    x=min(max(x,0.),1.); return x*x*x*(x*(6*x-15)+10)
# (polygon pada gambar referensi, jeda mekar, pusaran derajat); urutan belakang -> depan
PETALS=[
 ("150,330 215,320 293,265 250,345 200,365 162,372",.00,-14),
 ("175,370 215,335 293,265 300,335 290,392 250,445 220,445 180,408",.04,12),
 ("298,338 293,265 345,325 412,365 406,402 368,442 338,448 290,400",.02,-12),
 ("293,265 440,235 472,265 482,297 458,352 408,362 385,300",.08,14),
 ("158,215 165,192 204,158 228,153 265,190 293,265 215,238",.06,-12),
 ("290,145 340,138 376,152 335,200 293,265",.10,10),
 ("216,137 280,117 324,137 332,185 318,245 293,268 260,200 218,168",.18,-10),
 ("293,268 315,230 333,178 370,153 427,151 461,195 457,242 400,215 345,248 308,280",.22,12),
 ("106,275 122,235 148,220 215,230 262,260 297,285 280,300 215,335 168,337 122,315",.15,10),
 ("215,340 250,298 292,270 304,305 272,342 232,345",.34,-16),
 ("300,298 320,280 372,278 408,295 414,338 386,387 345,380 308,382",.26,-10),
 ("255,198 277,190 308,228 314,262 325,298 308,308 278,272 258,238",.44,22)]
class Flower:
    def __init__(self,path):
        img=cv2.cvtColor(cv2.imread(path),cv2.COLOR_BGR2RGB)
        luma=np.clip((img.max(2).astype(np.float32)-6)/22,0,1)
        self.full=(img*luma[...,None]).astype(np.uint8); self.petals=[]
        for poly,delay,swirl in PETALS:
            pts=np.array([p.split(',') for p in poly.split()],np.int32)
            m=np.zeros(luma.shape,np.uint8); cv2.fillPoly(m,[pts],255)
            a=cv2.GaussianBlur(m,(0,0),2.2)/255.*luma
            rgba=np.dstack([img*a[...,None],a*255]).astype(np.uint8)
            d=pts.mean(0)-CENTER
            self.petals.append((rgba,np.degrees(np.arctan2(d[1],d[0])),delay,swirl))
    def render(self,progress,t,energy):
        out=np.zeros((SIZE,SIZE,3),np.uint8)
        drift=np.array([3*np.sin(t*.7),5*np.sin(t*.9)])
        def matrix(axis,angle,sx,sy):
            def rot(a):
                a=np.radians(a); return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
            L=rot(angle)@np.diag([sx,sy])@rot(-axis)
            return np.column_stack([L,SIZE/2+drift-L@CENTER]).astype(np.float32)
        size=ZOOM*(.62+.38*smooth(progress))
        for i,(rgba,axis,delay,swirl) in enumerate(self.petals):
            p=smooth((progress-delay)/(1-delay)*1.08)
            up=(-90-axis+180)%360-180   # arah kuncup: ke atas
            angle=axis+(1-p)*(.82*up+swirl)+np.sin(t*1.1+i*1.7)*(.4+1.2*energy)*p
            layer=cv2.warpAffine(rgba,matrix(axis,angle,size*(.5+.5*p),size*(.32+.68*p)),(SIZE,SIZE))
            inv=cv2.cvtColor(255-layer[...,3],cv2.COLOR_GRAY2RGB)
            shade=.62+.38*p
            out=cv2.add(cv2.multiply(out,inv,scale=1/255),cv2.convertScaleAbs(layer[...,:3],alpha=shade))
        w=.75*smooth((progress-.9)/.1)   # saat mekar penuh, menyatu dengan referensi
        if w>0:
            ref=cv2.warpAffine(self.full,matrix(0,0,size,size),(SIZE,SIZE))
            out=cv2.addWeighted(out,1-w,ref,w,0)
        glow=cv2.GaussianBlur(out,(0,0),14)
        return cv2.addWeighted(out,1,glow,.08+.22*energy,0)

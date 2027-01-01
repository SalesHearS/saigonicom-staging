"""Thay anh cu tren ban thu bang anh studio 20/12/2026 (ca vat cam, ao trang) va anh chi nhanh moi.
Chay sau tao-ban-thu.py: python3 -I _ban-thu/thay-anh-moi.py (can Pillow)."""
import os, re, glob, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.dirname(HERE)
P=os.path.join(HERE,'anh-nguon')
M=P
cut={k:Image.open(f'{P}/{k}.png').convert('RGBA') for k in ['c7750','c7720','c7788','c7590','ctv1','ctv2','ctv3']}

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def card(w,h,key):
    # nen cam chuyen sac + vong tron vang, nguoi dung ben phai
    bg=Image.new('RGB',(w,h))
    d=ImageDraw.Draw(bg)
    c1,c2=(232,98,12),(196,80,10)
    for y in range(h):
        d.line([(0,y),(w,y)],fill=lerp(c1,c2,y/max(1,h-1)))
    bg=bg.convert('RGBA')
    ov=Image.new('RGBA',(w,h),(0,0,0,0)); od=ImageDraw.Draw(ov)
    portrait = h>w*1.05
    cx = int(w*0.5) if portrait else int(w*0.66)
    r = int(min(w,h)*0.42) if not portrait else int(w*0.42)
    cy = int(h*0.52)
    od.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(255,199,44,255))
    # soc cheo trang mo ben trai
    for i in range(3):
        x0=int(w*(0.06+0.07*i)); od.line([(x0,h),(x0+int(h*0.5),0)],fill=(255,255,255,40),width=max(2,w//160))
    bg.alpha_composite(ov)
    p=cut[key]
    th=int(h*0.94); tw=int(p.width*th/p.height)
    maxw=int(w*(0.9 if portrait else 0.6))
    if tw>maxw: tw=maxw; th=int(p.height*tw/p.width)
    pp=p.resize((tw,th),Image.LANCZOS)
    x=cx-tw//2; y=h-th
    bg.alpha_composite(pp,(max(0,min(w-tw,x)),y))
    return bg.convert('RGB')

def photo(w,h,src,focus=(0.5,0.5)):
    im=Image.open(src).convert('RGB')
    return ImageOps.fit(im,(w,h),Image.LANCZOS,centering=focus)

def save(im,path):
    ext=path.lower().rsplit('.',1)[1]
    if ext in('jpg','jpeg'): im.convert('RGB').save(path,'JPEG',quality=86,optimize=True,progressive=True)
    elif ext=='png': im.convert('RGB').save(path,'PNG',optimize=True)
    elif ext=='webp': im.save(path,'WEBP',quality=84)

def variants(rel):
    base=os.path.join(R,rel); d,f=os.path.split(base); stem,ext=os.path.splitext(f)
    out=[base] if os.path.exists(base) else []
    for g in glob.glob(os.path.join(d,glob.escape(stem)+'-*x*'+'.*')):
        if re.fullmatch(re.escape(stem)+r'-\d+x\d+\.(jpe?g|png|webp)',os.path.basename(g)): out.append(g)
    return out

U='wp-content/uploads'
cards={
 f'{U}/2021/06/hinh-anh-11-1.jpg':'c7590',
 f'{U}/2021/06/thanh-lap-chi-nhanh-van-phong-dai-dien-dia-diem-kinh-doanh.jpg':'c7750',
 f'{U}/2021/07/giay-phep-kinh-doanh.webp':'c7788',
 f'{U}/2021/07/dang-ky-bao-hiem-xa-hoi-bao-hiem-y-te.jpg':'ctv2',
 f'{U}/2021/07/bao-hiem.jpg':'c7590',
 f'{U}/2021/07/hoa-don-1.jpg':'ctv1',
 f'{U}/2021/07/go-roi-su-co-thue-hoa-don-1.webp':'c7720',
 f'{U}/2021/07/thue-hang-thang.jpg':'ctv3',
 f'{U}/2021/07/thue-ban-dau-1.jpg':'c7788',
 f'{U}/2021/07/khai-bao-thue-ban-dau.jpg':'c7750',
 f'{U}/2021/07/thue-ban-dau.jpg':'ctv2',
 f'{U}/2021/07/Hinh-anh-chu-ky-so.jpg':'ctv3',
 f'{U}/2021/06/dich-vu-thanh-lap-cong-ty-1.png':'c7720',
 f'{U}/2021/07/lao-dong-1.jpeg':'c7590',
 f'{U}/2021/07/lao-dong.jpeg':'ctv1',
 f'{U}/2021/07/hop-tac1-1.png':'c7750',
 f'{U}/2015/07/us-placeholder-landscape.jpg':'c7788',
}
photos={
 f'{U}/2021/07/HinhChonLETan2.jpg':(f'{M}/binh-thanh-2.jpg',(0.5,0.5)),
 f'{U}/2021/07/z2342155034784_72a209a6dc27acc15b71cbc61df3726d-1.jpg':(f'{M}/tan-phu-1.jpg',(0.5,0.5)),
 f'{U}/2021/07/phong1lau2-1.jpg':(f'{M}/tan-phu-2.jpg',(0.5,0.5)),
 f'{U}/2021/07/phng1lau2_2.jpg':(f'{M}/tan-phu-3.jpg',(0.5,0.5)),
 f'{U}/2021/07/z2342156226016_2a75048cd9679dcd0dcf0d911e762da3.jpg':(f'{M}/tan-phu-1.jpg',(0.3,0.6)),
 f'{U}/2022/08/z3443521261273_c687ed198d2e22a22880ec5937b36050.jpg':(f'{M}/quan-1-2.jpg',(0.5,0.5)),
}
log=[]
for rel,key in cards.items():
    vs=variants(rel); assert vs, rel
    for v in vs:
        w,h=Image.open(v).size; save(card(w,h,key),v); log.append(f'{v[len(R)+1:]} {w}x{h} <- {key}')
for rel,(src,foc) in photos.items():
    vs=variants(rel); assert vs, rel
    for v in vs:
        w,h=Image.open(v).size; save(photo(w,h,src,foc),v); log.append(f'{v[len(R)+1:]} {w}x{h} <- {os.path.basename(src)}')
# co chu: ao trang ca vat cam (7720), nen trong suot
U6=f'{R}/{U}/2026/12'
def fit_rgba(p,w,h):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); s=min(w/p.width,h/p.height); pp=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    c.alpha_composite(pp,((w-pp.width)//2,h-pp.height)); return c
for f,(w,h),k in [('saigonicom-co-chu-2026.webp',(800,1200),'c7720'),('saigonicom-co-chu-2026-600w.webp',(600,900),'c7720'),('saigonicom-co-chu-2026-400w.webp',(400,600),'c7720'),('saigonicom-chu-vest.webp',(611,900),'c7750')]:
    fit_rgba(cut[k],w,h).save(f'{U6}/{f}','WEBP',quality=88); log.append(f'{f} <- {k}')
# anh tron 320: vong vang, dau va vai
p=cut['c7720']; crop=p.crop((0,0,p.width,int(p.width*1.0)))
c=Image.new('RGBA',(320,320),(0,0,0,0)); d=ImageDraw.Draw(c); d.ellipse([0,0,319,319],fill=(255,199,44,255))
cc=crop.resize((290,int(crop.height*290/crop.width)),Image.LANCZOS); layer=Image.new('RGBA',(320,320),(0,0,0,0)); layer.alpha_composite(cc,(15,320-cc.height if cc.height<320 else 20))
mask=Image.new('L',(320,320),0); ImageDraw.Draw(mask).ellipse([0,0,319,319],fill=255)
layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',(320,320),0),mask)); c.alpha_composite(layer)
c.save(f'{U6}/saigonicom-chu-tron.webp','WEBP',quality=88); log.append('saigonicom-chu-tron.webp <- c7720')
print(len(log))

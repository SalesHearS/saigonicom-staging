"""Dua anh van phong da chinh (don day dien, xe may, dep, do lon xon; giu nguyen kien truc that)
len ban thu. Nguon: _ban-thu/anh-nguon/van-phong/*.jpg (da chinh, ca buoc can mau nhe).
Chay sau tao-ban-thu.py va thay-anh-moi.py: python3 -I _ban-thu/chinh-anh-van-phong.py (can Pillow)."""
import os, glob
from PIL import Image, ImageOps
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.dirname(HERE)
SRC=os.path.join(HERE,'anh-nguon','van-phong')
VP=os.path.join(R,'wp-content/uploads/2026/12/van-phong')
U=os.path.join(R,'wp-content/uploads')
# vi tri cat anh vuong 600x600 giong ban goc (tinh tu anh cu)
OFF={'binh-thanh-1':52,'binh-thanh-2':140,'binh-thanh-3':52,'binh-thanh-4':140,'binh-thanh-5':140,
 'da-nang-1':44,'da-nang-2':44,'da-nang-3':44,'da-nang-4':44,'da-nang-5':44,'da-nang-6':44,
 'quan-1-1':52,'quan-1-2':52,'quan-1-3':52,'quan-1-4':52,'quan-1-5':76,
 'tan-binh-1':52,'tan-binh-2':52,'tan-binh-3':140,'tan-binh-4':140,'tan-binh-5':52,'tan-binh-6':76,'tan-binh-7':76,'tan-binh-8':76,
 'tan-phu-1':112,'tan-phu-2':140,'tan-phu-3':108,'thu-duc-1':136,'thu-duc-2':52,'thu-duc-3':52,'thu-duc-4':52}
n=0
for f in sorted(glob.glob(os.path.join(SRC,'*.jpg'))):
    k=os.path.basename(f)[:-4]; im=Image.open(f).convert('RGB')
    w=os.path.join(VP,k+'.webp'); assert os.path.exists(w),w
    W,H=Image.open(w).size
    im.resize((W,H),Image.LANCZOS).save(w,'WEBP',quality=86); n+=1
    j=os.path.join(VP,k+'.jpg')
    if os.path.exists(j):
        jw,jh=Image.open(j).size
        ImageOps.fit(im,(jw,jh),Image.LANCZOS).save(j,'JPEG',quality=88,optimize=True,progressive=True); n+=1
    s=os.path.join(VP,k+'-600x600.webp')
    if os.path.exists(s):
        base=im.resize((W,H),Image.LANCZOS); m=min(W,H); o=OFF[k]
        box=(0,o,m,o+m) if H>W else (o,0,o+m,m)
        base.crop(box).resize((600,600),Image.LANCZOS).save(s,'WEBP',quality=86); n+=1
# anh chi nhanh o duong dan cu (thay-anh-moi.py da thay bang anh ban do, nay dung ban da chinh)
old={'2021/07/HinhChonLETan2.jpg':('binh-thanh-2',(0.5,0.5)),
 '2021/07/z2342155034784_72a209a6dc27acc15b71cbc61df3726d-1.jpg':('tan-phu-1',(0.5,0.5)),
 '2021/07/phong1lau2-1.jpg':('tan-phu-2',(0.5,0.5)),
 '2021/07/phng1lau2_2.jpg':('tan-phu-3',(0.5,0.5)),
 '2021/07/z2342156226016_2a75048cd9679dcd0dcf0d911e762da3.jpg':('tan-phu-1',(0.3,0.6)),
 '2022/08/z3443521261273_c687ed198d2e22a22880ec5937b36050.jpg':('quan-1-2',(0.5,0.5))}
import re
for rel,(k,foc) in old.items():
    base=os.path.join(U,rel); d,fn=os.path.split(base); stem,ext=os.path.splitext(fn)
    vs=[base]+[g for g in glob.glob(os.path.join(d,glob.escape(stem)+'-*x*.*')) if re.fullmatch(re.escape(stem)+r'-\d+x\d+\.(jpe?g|png|webp)',os.path.basename(g))]
    im=Image.open(os.path.join(SRC,k+'.jpg')).convert('RGB')
    for v in vs:
        vw,vh=Image.open(v).size
        out=ImageOps.fit(im,(vw,vh),Image.LANCZOS,centering=foc)
        if v.lower().endswith('.webp'): out.save(v,'WEBP',quality=86)
        else: out.save(v,'JPEG',quality=88,optimize=True,progressive=True)
        n+=1
print('da ghi',n,'tep anh van phong')

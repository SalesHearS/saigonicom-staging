"""Doi anh co chu vest den tren cac the dich vu/bai viet sang anh ao trang ca vat cam (Icom7720), giu nguyen chu.
Dung: python3 -I _ban-thu/doi-anh-co-chu-tren-the.py <duong dan anh the>... (can rembg, numpy, scipy). Chi chay tren the co co chu vest den."""
import sys, os, numpy as np
from PIL import Image
from rembg import remove, new_session
S=new_session('u2net_human_seg')
NEW=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'anh-nguon','c7720.png')).convert('RGBA')
def fix(path,out_dbg=None):
    im=Image.open(path).convert('RGB'); w,h=im.size
    a=np.asarray(im).astype(float)
    m=np.asarray(remove(im,session=S,only_mask=True)).astype(float)/255.0
    mask=m>0.12
    # grow mask a bit
    from PIL import ImageFilter
    mk=Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.MaxFilter(17))
    mask=np.asarray(mk)>0
    ys,xs=np.where(mask); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    # yellow circle: pixels close to yellow
    Y=np.array([255,199,44.])
    XX0,YY0=np.meshgrid(np.arange(w),np.arange(h))
    yel=(np.abs(a-Y).sum(2)<60)&~mask&(YY0>h*0.14)&(YY0<h*0.82)&(XX0>w*(0.3 if w>h*1.3 else 0.02))
    from scipy import ndimage
    yfull=(np.abs(a-Y).sum(2)<60)
    er=ndimage.binary_erosion(yfull,iterations=2)
    nearmask=ndimage.binary_dilation(mask,iterations=6)
    bnd=yel&~er&~nearmask&(XX0>3)&(XX0<w-4)&(YY0>3)&(YY0<h-4)
    yy,yx=np.where(bnd)
    # fit circle by least squares
    A=np.c_[2*yx,2*yy,np.ones(len(yx))]; b=yx**2+yy**2
    cx,cy,c=np.linalg.lstsq(A,b,rcond=None)[0]; r=np.sqrt(c+cx**2+cy**2)
    ycol=np.median(a[yel],axis=0)
    XX,YY=np.meshgrid(np.arange(w),np.arange(h))
    incirc=(XX-cx)**2+(YY-cy)**2<=r**2
    bg=a.copy()
    # orange: fit plane color = p0 + p1*x + p2*y over unmasked non-circle pixels (exclude text: use right half only)
    sel=(~mask)&(~incirc)&(XX>max(w*0.45,x0-80))&(YY<y1+40)&(np.abs(a-Y).sum(2)>80)&(~ndimage.binary_dilation(incirc,iterations=3))
    # drop bright (text/stripes) outliers
    lum=a.mean(2); sel&=lum<np.percentile(lum[sel],90)
    Xf=np.c_[np.ones(sel.sum()),XX[sel],YY[sel],XX[sel]*YY[sel],XX[sel]**2,YY[sel]**2]
    coef=np.linalg.lstsq(Xf,a[sel],rcond=None)[0]
    plane=np.stack([coef[0,k]+coef[1,k]*XX+coef[2,k]*YY+coef[3,k]*XX*YY+coef[4,k]*XX**2+coef[5,k]*YY**2 for k in range(3)],2)
    fill=np.where(incirc[...,None],ycol,plane)
    bg[mask]=fill[mask]
    # antialias circle edge inside mask
    out=Image.fromarray(np.clip(bg,0,255).astype('uint8')).convert('RGBA')
    # place new person: top aligned to old top, width ~ old width
    ow=x1-x0; oh=h-y0
    s=max(ow*1.0/NEW.width, 0)  # width match
    nw=int(NEW.width*s); nh=int(NEW.height*s)
    if nh < oh: s=oh/NEW.height; nw=int(NEW.width*s); nh=int(NEW.height*s)
    p=NEW.resize((nw,nh),Image.LANCZOS)
    px=int((x0+x1)/2-nw/2); py=int(y0)
    out.alpha_composite(p,(px,py)) if px>=0 else out.paste(p,(px,py),p)
    return out.convert('RGB')
if __name__=='__main__':
    for p in sys.argv[1:]:
        o=fix(p); ext=p.rsplit('.',1)[1].lower()
        if ext=='webp': o.save(p,'WEBP',quality=86)
        else: o.save(p,'JPEG',quality=88,optimize=True,progressive=True)
        print('ok',p)

"""Site-2 mockups v05: sign artwork v03 (unchanged) montaged on the correct shop photo.
Wall frame in cm: x right from a band joint, y UP from the top edge of the dark band, z out of the wall.
Scale ASSUMES 30x60 cm wall tiles / 60x30 cm band tiles. Run from _work/."""
import io, re
import numpy as np, cv2, cairosvg
from PIL import Image, ImageOps, ImageDraw, ImageFont
PHOTO='../../../_originals/ahmed-emaar-holding_shopfront-photo_site-2_2027-01-02.jpg'
ART='../ahmed-emaar-holding_shop-sign_letters-on-wall-artwork-1to10_ar-en_v03.svg'
PRE='../ahmed-emaar-holding_shop-sign_letters-on-wall-mockup-site2-'
photo=np.array(ImageOps.exif_transpose(Image.open(PHOTO)).convert('RGB')); PH,PW=photo.shape[:2]
pts=[(0,0,232,591),(60,0,487,610),(120,0,728,626),(180,0,962,639),(240,0,1185,653),(300,0,1398,666),(360,0,1603,681),
(-30,60,117,368),(0,60,248,378),(30,60,377,390),(60,60,497,400),(90,60,615,409),(150,60,849,430),(240,60,1178,458),(360,60,1587,492),
(0,120,263,180),(30,120,385,195),(60,120,505,207),(270,120,1265,282),(330,120,1465,301),(360,120,1565,315)]
A=np.array(pts,float); H,_=cv2.findHomography(A[:,:2],A[:,2:],0)
pr=cv2.perspectiveTransform(A[None,:,:2],H)[0]; print('fit residual px mean/max',np.linalg.norm(pr-A[:,2:],axis=1).mean().round(2),np.linalg.norm(pr-A[:,2:],axis=1).max().round(2))
c=np.array([[1,0,-PW/2],[0,1,-PH/2],[0,0,1.]]); G=c@H
f2=-(G[0,0]*G[0,1]+G[1,0]*G[1,1])/(G[2,0]*G[2,1]); print('focal px from wall orthogonality',np.sqrt(f2) if f2>0 else f2)
f=np.sqrt(f2) if f2>0 and 1500<np.sqrt(f2)<3000 else 2000.
K=np.array([[f,0,PW/2],[0,f,PH/2],[0,0,1]]); R=np.linalg.inv(K)@H
print('row height check |r2|/|r1| (1 = tiles are 30x60)',np.linalg.norm(R[:,1])/np.linalg.norm(R[:,0]))
s=1/np.linalg.norm(R[:,0]); R=R*s
if R[2,2]<0: R=-R
r3=np.cross(R[:,0],R[:,1]/np.linalg.norm(R[:,1]))
Rm=np.column_stack([R[:,0],R[:,1]/np.linalg.norm(R[:,1]),r3]); cam=-np.linalg.lstsq(Rm,R[:,2],rcond=None)[0]; print('camera (cm, wall frame)',cam.round())
if cam[2]<0: r3=-r3
def Hz(z): return K@np.column_stack([R[:,0],R[:,1],R[:,2]+r3*z])
# ---- placement
LW,LH=250.,44.556; BOTTOM=15.; XC=168.
X0=XC-LW/2; M=12; PPC=12
W,Hh=int((LW+2*M)*PPC),int((LH+2*M)*PPC)
T=np.array([[1/PPC,0,X0-M],[0,-1/PPC,BOTTOM+LH+M],[0,0,1.]])
svg=open(ART).read()
def mask(n):
    p=re.search(r'<path id="%s".*?/>'%n,svg,re.S).group(0)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-M} {-M} {LW+2*M} {LH+2*M}">{p}</svg>'
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=W,output_height=Hh))))[...,3].astype(np.float32)/255
masks={n:mask(n) for n in('mark','name-ar','name-en')}
SS=2; D=np.diag([SS,SS,1.]); x1,y1,x2,y2=60,240,1720,720      # photo ROI
TR=np.array([[1,0,-x1],[0,1,-y1],[0,0,1.]]); size=((x2-x1)*SS,(y2-y1)*SS)
def warp(a,z): return cv2.warpPerspective(a,D@TR@Hz(z)@T,size,flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
GOLD=(212,169,95); NAVY=(16,34,50)
SPEC={'v1-gold-navy-edge':dict(mark='ge',ar='ge',en='ge'),'v2-navy-gold-mark':dict(mark='ge',ar='n',en='n'),'v3-all-navy':dict(mark='n',ar='n',en='n')}
rng=np.random.default_rng(3)
def face(col,m):
    yy=np.linspace(1,0,Hh)[:,None]
    g=(0.95+0.10*yy)*np.ones((Hh,W)) if col==GOLD else (1.0+0.35*yy)*np.ones((Hh,W))
    g=g+cv2.GaussianBlur(rng.normal(0,1,(Hh,W)),(0,0),40)*(.9 if col==GOLD else 1.2)
    sm=cv2.GaussianBlur(m,(0,0),2.2); gy=cv2.Sobel(sm,cv2.CV_32F,0,1,ksize=3)   # thin lit top / dim bottom arris
    out=np.array(col,np.float32)*g[...,None].astype(np.float32)+(gy*(70 if col==GOLD else 60))[...,None]
    return np.clip(out,0,255)
def ret(col,m):
    sm=cv2.GaussianBlur(m,(0,0),5); gx=cv2.Sobel(sm,cv2.CV_32F,1,0); gy=cv2.Sobel(sm,cv2.CV_32F,0,1)
    n=np.hypot(gx,gy)+1e-4; up=gy/n                                            # +1 = top side (sky), -1 = underside
    k=np.clip(.95+.45*up,.45,1.5)
    return np.array(col,np.float32)*k[...,None]+6
def build(spec):
    base=cv2.resize(photo[y1:y2,x1:x2],size,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    occ=np.zeros(size[::-1],np.float32); layers=[]
    for key,n in(('en','name-en'),('ar','name-ar'),('mark','mark')):
        m=masks[n]; kind=spec[key]; so=1.5; dep=3.0 if key=='en' else 3.8
        for z,w in((so,.5),(so+dep/2,.3),(so+dep,.2)):
            # overcast: wide overhead sky -> faint soft shadow falling below each part
            sh=np.roll(m,int(z*1.15*PPC),axis=0); occ+=w*warp(cv2.GaussianBlur(sh,(0,0),z*.62*PPC),0)
        occ+=.45*warp(cv2.GaussianBlur(np.roll(m,int(.8*PPC),0),(0,0),.9*PPC),0)   # contact
        layers.append((m,kind,so,dep))
    base*=1-np.clip(occ*.52,0,.72)[...,None]*np.array([.94,.97,1.])
    def put(rgb,a,z):
        nonlocal base
        a2=np.clip(warp(a,z),0,1)[...,None]; c=warp(rgb.astype(np.float32),z); base=base*(1-a2)+c*a2
    for m,kind,so,dep in layers:
        back=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(1.5*PPC)|1,)*2)) if kind=='ge' else m  # ~0.75 cm edge
        rc=ret(NAVY,back)
        zs=np.linspace(so,so+.6,5) if kind=='ge' else []
        for z in zs: put(rc,back,z)
        r=ret(NAVY,m)
        for z in np.linspace(so,so+dep,26): put(r,m,z)
        put(face(GOLD if kind=='ge' else NAVY,m),m,so+dep)
    a=cv2.resize(base,(x2-x1,y2-y1),interpolation=cv2.INTER_AREA)
    o=cv2.resize(cv2.resize(photo[y1:y2,x1:x2],size,interpolation=cv2.INTER_CUBIC).astype(np.float32),(x2-x1,y2-y1),interpolation=cv2.INTER_AREA)
    d=a-o; ch=(np.abs(d).max(2)>1.2)[...,None]                                 # keep untouched photo pixels exact
    grain=cv2.GaussianBlur(rng.normal(0,1,d.shape[:2]),(0,0),.7)[...,None]*2.2
    hard=(np.abs(d).max(2)>60)[...,None]
    out=photo.copy(); out[y1:y2,x1:x2]=np.clip(np.where(ch,photo[y1:y2,x1:x2]+d+grain*hard,photo[y1:y2,x1:x2]),0,255).astype(np.uint8)
    return out
def lum(c):
    c=np.asarray(c,float)/255; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); return c@[.2126,.7152,.0722]
def cr(a,b): a,b=sorted((lum(a),lum(b)),reverse=True); return round((a+.05)/(b+.05),1)
q=cv2.perspectiveTransform(np.array([[[X0,BOTTOM],[X0+LW,BOTTOM],[X0+LW,BOTTOM+LH],[X0,BOTTOM+LH]]]),H)[0]; print('lockup corners px',q.round())
def sample(x0,x1_,y0,y1_):
    p=cv2.perspectiveTransform(np.array([[[x0,y0],[x1_,y0],[x1_,y1_],[x0,y1_]]],float),H)[0]; k=np.zeros((PH,PW),np.uint8); cv2.fillPoly(k,[p.round().astype(int)],1); v=photo[k>0]; return v.mean(0).round(),np.percentile(v,5,0),np.percentile(v,95,0)
for nm,r in(('wall',(X0,X0+LW,BOTTOM,BOTTOM+LH)),('band',(0,360,-27,-3))):
    mean,lo,hi=sample(*r); print(nm,'#%02X%02X%02X'%tuple(int(v) for v in mean),'gold',cr(GOLD,mean),'navy',cr(NAVY,mean),'| dark p5 gold/navy',cr(GOLD,lo),cr(NAVY,lo),'| light p95',cr(GOLD,hi),cr(NAVY,hi))
print('gold on navy',cr(GOLD,NAVY))
if __name__=='__main__':
    ims=[]
    for k,s_ in SPEC.items():
        im=Image.fromarray(build(s_)); im.save(f'{PRE}{k}_ar-en_v05.png',optimize=True); ims.append(im); im.crop((180,180,1700,860)).save(f'v05_site2_detail_{k}.png')
    w=1100; h=int(PH*.62*w/PW); gap=30; tag=90
    ov=Image.new('RGB',(3*w+4*gap,h+tag+2*gap),'white'); dr=ImageDraw.Draw(ov); ft=ImageFont.truetype('/home/user/arwa/assets/fonts/ibmplexsansarabic/IBMPlexSansArabic-SemiBold.ttf',60)
    for i,im in enumerate(ims):
        x=gap+(2-i)*(w+gap)      # RTL: 1 on the right
        ov.paste(im.crop((0,0,PW,int(PH*.62))).resize((w,h),Image.LANCZOS),(x,gap)); dr.text((x+w/2,gap+h+tag/2+5),str(i+1),font=ft,fill=NAVY,anchor='mm')
    ov.save(f'{PRE}overview_ar-en_v05.png',optimize=True)

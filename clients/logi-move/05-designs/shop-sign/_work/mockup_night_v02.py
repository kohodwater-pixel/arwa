"""Night view, halo-lit black letters. Same artwork and position as mockup_v02. Work is in linear light."""
import sys, cv2, numpy as np
from PIL import Image, ImageOps
from camera import proj
from artwork_v02 import OPT, polys
U=4000.; CX,CY=-1486.,-4680.; GAP=25.; DEP=32.; S=4      # GAP = stand-off between wall and letter back, where the light escapes
src='../../../_originals/logi-move_shopfront-photo_site-correct_2027-01-02.jpg'
sRGB=np.asarray(ImageOps.exif_transpose(Image.open(src)).convert('RGB')).astype(np.float32)/255; h,w=sRGB.shape[:2]
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
bl=lambda x,s:cv2.GaussianBlur(x,(0,0),s); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def poly(*P,soft=.8):
    m=np.zeros((h,w),np.float32)
    for p in P: cv2.fillPoly(m,[np.round(np.array(p)*16).astype(np.int32)],1.,cv2.LINE_AA,4)
    return bl(m,soft) if soft else m
L=lin(sRGB).astype(np.float32); Y=L@np.array([.2126,.7152,.0722],np.float32)
# --- 1. remove the sun: everything sunlit is brought down to the level of the open shade
face=poly([(-5,232),(600,161),(1256,84),(1275,372),(1275,463),(1212,467),(1215,425),(1130,478),(207,543),(206,520),(175,511),(115,516),(128,548),(-5,556)])
unlit=poly([(188,432),(220,471),(225,482),(236,502),(245,524),(248,543),(205,545),(175,510)],[(1219,392),(1243,423),(1258,465),(1211,468)])
walls=poly([(122,1097),(218,1097),(226,1037),(300,1037),(165,1690),(-5,1735),(-5,1560),(40,1480)],[(1125,1095),(1262,1097),(1300,1880),(1112,1880),(1110,1700)])
near_sh=cv2.dilate((unlit>.05).astype(np.float32),np.ones((17,17)))
unlit=bl(cv2.morphologyEx(near_sh*(Y<.36).astype(np.float32),cv2.MORPH_OPEN,np.ones((5,5))),.6)   # true shadow edge read from the photo
unlit=np.maximum(unlit,near_sh*0)
# metal shutters, neighbour building, car: found by brightness; plaster and soffit: by outline
metal=poly([(-5,745),(103,745),(72,872),(130,930),(95,1060),(-5,1500)],[(277,735),(1132,697),(1134,838),(1118,905),(1098,905),(1108,1775),(175,1690),(318,918),(246,858)],[(1365,1100),(1385,860),(1470,695),(1515,690),(1515,1105)],soft=0)
gate=poly([(1268,1103),(1515,1103),(1515,1860),(1300,1850)],[(-5,1735),(110,1740),(1108,1800),(1112,1880),(1300,1850),(1515,1860),(1515,2020),(-5,2020)],[(112,1690),(1108,1775),(1108,1800),(110,1740)])
rest=bl(cv2.dilate((Y>.34).astype(np.float32),np.ones((5,5))),.8)   # leftover sunlit slivers anywhere
auto=metal*bl((Y>.175).astype(np.float32),.6)
sun=np.clip(np.maximum(np.where(face>.5,0,auto),np.maximum(np.maximum(walls,rest),gate*.8)),0,1)*(1-face)+face*np.maximum(1-unlit,rest)
sh=np.array([.185,.18,.20],np.float32); A=L*(1-sun[...,None]*(1-sh-metal[...,None]*np.array([-.02,-.012,.008],np.float32)))
# heal the thin traces left along the old shadow edges
ln=np.zeros((h,w),np.uint8)
for p,t in [([(119,1097),(217,1097),(225,1037),(298,1037)],9),([(1124,1096),(1260,1097),(1261,1042)],9),([(250,811),(308,812),(322,856)],5),([(389,856),(402,808),(600,806),(780,801),(1133,786)],6),([(770,800),(786,830)],5),
            ([(326,992),(302,992)],6),([(334,1010),(346,1010),(367,1059),(447,1057),(452,1072),(510,1072),(513,1057),(900,1059),(1100,1046)],6),([(0,1071),(66,1070)],6),([(0,814),(84,811)],5)]:
    cv2.polylines(ln,[np.array(p)],False,255,t)
k8=(np.clip(enc(A)*1.9,0,1)*255).astype(np.uint8); fx=lin(cv2.inpaint(k8,ln,4,cv2.INPAINT_TELEA).astype(np.float32)/255/1.9).astype(np.float32)
lm=bl((ln>0).astype(np.float32),.6)[...,None]; A=A*(1-lm)+fx*lm
# --- 2. sky
r,b=sRGB[...,0],sRGB[...,2]
zone=poly([(-5,-5),(w+5,-5),(w+5,1120),(1262,1108),(1247,800),(1243,690),(1277,463),(1277,372),(1258,82),(600,157),(-5,229)],soft=0)
zone=cv2.dilate(zone,np.ones((7,7)))
sky=ss(.30,.46,(b-r)/np.maximum(b,.05))*zone
sky=np.maximum(sky,cv2.erode(cv2.morphologyEx((sky>.6).astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5))),np.ones((3,3)))); sky=bl(sky,.6)
near=cv2.dilate(sky,np.ones((7,7)))[...,None]; g=A.mean(2,keepdims=True); A=A*(1-near)+np.minimum(A,g*np.array([1.02,1,1.0],np.float32))*near  # no blue fringe
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); t=np.clip(yy/1100,0,1)[...,None]
SKY=np.array([.0022,.0034,.0085],np.float32)*(1-t)+np.array([.0068,.0085,.0165],np.float32)*t
# --- 3. night ambient: cool sky light + weak street light from below
street=ss(500,1750,yy)*(1-.35*np.abs(xx/w-.45))
E=np.array([.17,.215,.33],np.float32)*(1-.25*ss(900,1700,yy))[...,None]+street[...,None]*np.array([.30,.235,.15],np.float32)
E=E*(1-.45*ss(1740,1800,yy))[...,None]
amb=A*E
def draw(g,name):
    H=600; shp=(H*S,w*S); M=np.zeros(shp,np.uint8); F=M.copy(); side=np.zeros(shp,np.float32)
    def P(r,z): return proj(np.c_[r+[CX,CY],np.full(len(r),U-z)]/U)*S
    fill=lambda m,R,c=255:cv2.fillPoly(m,[np.round(q*16).astype(np.int32) for q in R],c,cv2.LINE_AA,4)
    ps=[[np.array(r.coords) for r in (p.exterior,*p.interiors)] for p in polys(g)]
    for z in np.linspace(GAP,GAP+DEP,28):           # body, back to front; the back edge catches a little of the wall glow
        m=np.zeros(shp,np.uint8)
        for R in ps: fill(m,[P(r,z) for r in R])
        a=m.astype(np.float32)/255; side=side*(1-a)+a*np.exp(-(z-GAP)/9.); M=cv2.max(M,m)
    for R in ps: fill(F,[P(r,GAP+DEP) for r in R])
    dn=lambda x:np.vstack([cv2.resize(x.astype(np.float32),(w,H),interpolation=cv2.INTER_AREA),np.zeros((h-H,w),np.float32)])
    M=bl(dn(M)/255,.5); F=bl(dn(F)/255,.5); side=dn(side)
    # light on the wall, computed in millimetres on the wall plane, then projected
    q=2.5; x0,y0,x1,y1=-2600.,-1300.,2600.,1300.; W2,H2=int((x1-x0)/q),int((y1-y0)/q); m=np.zeros((H2,W2),np.uint8)
    for R in ps: fill(m,[(r-[x0,y0])/q for r in R])
    m=m.astype(np.float32)/255; k=lambda s:bl(m,s/q)
    G=1.15*k(16)+1.5*k(42)+1.45*k(95)+.42*k(240)
    c=np.array([[0,0],[W2,0],[W2,H2],[0,H2]],np.float32); d=(c*q+[x0,y0]).astype(float)
    T=cv2.getPerspectiveTransform(c,proj(np.c_[d+[CX,CY],np.full(4,U)]/U).astype(np.float32))
    G=cv2.warpPerspective(G,T,(w,h),flags=cv2.INTER_AREA)
    stub=poly([(128,436),(188,432),(220,471),(205,545),(118,516)],[(1136,338),(1219,338),(1219,425),(1215,440),(1130,478)])
    G=G*face*(1-.75*stub)
    warm=np.array([1.,.765,.475],np.float32)
    out=amb*(1-sky[...,None])+SKY*sky[...,None]+(A*(1-sky[...,None]))*G[...,None]*warm*6.0
    body=np.array([.0030,.0033,.0042],np.float32)*F[...,None]+(1-F[...,None])*(np.array([.0022,.0023,.0027],np.float32)+side[...,None]*warm*.045)
    out=out*(1-M[...,None])+body*M[...,None]
    out=out+.018*bl(out,9)+.008*bl(out,38)            # faint camera veil only
    out=np.where(out>.55,.55+.45*(1-np.exp(-(out-.55)/.45)),out)
    im=enc(out); rng=np.random.default_rng(5); n=bl(rng.normal(0,1,(h,w)).astype(np.float32),.7)*.011; im=im+n[...,None]
    Image.fromarray((np.clip(im,0,1)*255).round().astype(np.uint8)).save(f'../logi-move_shop-sign_option-{name}-mockup-site-night_ar_v02.png')
for k in (sys.argv[1:] or 'abc'): draw(OPT[k](),k)

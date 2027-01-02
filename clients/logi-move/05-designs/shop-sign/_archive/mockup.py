import cv2, numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont
from shapely import affinity as af
from camera import proj
from artwork import OPT, polys
U=4000.; DEP=32.; CX,CY=-1486.,-4690.; S=4      # mm per camera unit (ASSUMED scale); return depth; sign centre on slab face; supersampling
SUN=np.array([.93,1.95])                          # shadow shift per mm of depth, measured from the concrete stub and slab shadows
src='../../../_originals/logi-move_shopfront-photo_site-correct_2027-01-02.jpg'
base=np.asarray(ImageOps.exif_transpose(Image.open(src)).convert('RGB')).astype(np.float32); full=base; base=full[:600]; h,w=base.shape[:2]
lit=np.percentile(base[505:530,252:330].reshape(-1,3),60,0); sh=np.median(base[500:530,214:232].reshape(-1,3),0); ratio=sh/lit; print('lit',lit,'shadow',sh)
def P(xy,z):
    a=np.c_[np.asarray(xy)+[CX,CY],np.full(len(xy),U-z)]/U; return proj(a)*S
def fill(m,rings,col=1.):
    cv2.fillPoly(m,[np.round(r*16).astype(np.int32) for r in rings],col,cv2.LINE_AA,4)
def dens(r,n=12):
    c=np.array(r.coords); o=[]
    for a,b in zip(c[:-1],c[1:]):
        k=max(1,int(np.hypot(*(b-a))//n)); o+=[a+(b-a)*t/k for t in range(k)]
    return np.array(o+[c[0]])
def down(a): return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
def render(g,name):
    shp=(h*S,w*S); shadow=np.zeros(shp,np.float32); L=np.zeros(shp,np.float32); A=np.zeros(shp,np.float32)
    F=np.zeros(shp,np.float32); near=np.zeros(shp,np.float32); HL=np.zeros(shp,np.float32)
    for p in polys(g):
        R=[dens(r) for r in (p.exterior,*p.interiors)]
        for t in np.linspace(0,DEP,24):
            m=np.zeros(shp,np.uint8); fill(m,[P(r+SUN*t,0) for r in R],255); np.maximum(shadow,m/255.,out=shadow) if False else cv2.max(shadow,m.astype(np.float32)/255,shadow)
        m=np.zeros(shp,np.uint8); fill(m,[P(r,0) for r in R],255); cv2.max(near,m.astype(np.float32)/255,near)
        o=p.exterior.is_ccw
        for ri,r in enumerate(R):
            # outward normal from orientation
            ar=np.sum(r[:-1,0]*r[1:,1]-r[1:,0]*r[:-1,1]); sg=(1 if ar>0 else -1)*(1 if ri==0 else -1)
            NZ=6; z=[P(r,DEP*k/NZ) for k in range(NZ+1)]
            for i in range(len(r)-1):
                d=r[i+1]-r[i]; n=sg*np.array([d[1],-d[0]])/max(np.hypot(*d),1e-6)
                mid=(r[i]+r[i+1])/2+[CX,CY]
                if n@(-mid)<=0: continue               # not facing the camera
                for k in range(NZ):
                    q=np.array([z[k][i],z[k][i+1],z[k+1][i+1],z[k+1][i]])
                    v=10+12*max(n[0],0)+5*(1-k/NZ)       # unlit returns: weak bounce, a little more near the wall
                    c=np.round(q*16).astype(np.int32); cv2.fillConvexPoly(L,c,float(v),8,4); cv2.polylines(L,[c],True,float(v),1,8,4); cv2.fillConvexPoly(A,c,1.,8,4); cv2.polylines(A,[c],True,1.,1,8,4)
        m=np.zeros(shp,np.uint8); rs=[P(r,DEP) for r in R]; fill(m,rs,255); cv2.max(F,m.astype(np.float32)/255,F)
        for r,q in zip(R,rs):
            ar=np.sum(r[:-1,0]*r[1:,1]-r[1:,0]*r[:-1,1]); sg=(1 if ar>0 else -1)*(1 if r is R[0] else -1)
            for i in range(len(r)-1):
                d=r[i+1]-r[i]; n=sg*np.array([d[1],-d[0]])/max(np.hypot(*d),1e-6); e=max(0,-(n@SUN)/np.hypot(*SUN))
                if e>.15: cv2.line(HL,*[tuple(int(v) for v in np.round(q[j]*16)) for j in(i,i+1)],float(e),3,cv2.LINE_AA,4)
    yy,xx=np.mgrid[0:h*S,0:w*S].astype(np.float32)/S
    rng=np.random.default_rng(3); b=proj([( (CX)/U,(CY-500)/U,1),(CX/U,(CY+500)/U,1)])
    t=np.clip((yy+.085*(xx-b[0,0])-b[0,1])/(b[1,1]-b[0,1]),0,1)
    front=58-10*t
    col=L*(1-F)+front*F+HL*F*75
    a=np.maximum(A,F); lay=col*a
    a1,l1,s1,n1=down(a),down(lay),down(shadow),down(near)
    bl=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
    s1=bl(s1,.8); ao=.10*bl(n1,7)                     # slight ambient occlusion around the letters
    f=(1-s1[...,None]*(1-ratio))*(1-ao[...,None]); out=base*f
    a1,l1=bl(a1,.55),bl(l1,.55)
    gr=bl(rng.normal(0,1,(h,w)).astype(np.float32),.8)*3.0
    c=(l1+gr*a1)[...,None]*np.array([1.0,.985,1.0])
    out=out*(1-a1[...,None])+c
    out=np.concatenate([out,full[600:]]); im=Image.fromarray(np.clip(out,0,255).round().astype(np.uint8)); im.save(f'../logi-move_shop-sign_option-{name}-mockup-site_ar-en_v01.png'); return im
ims=[render(OPT[k]()[0],k) for k in 'abc']
# overview: three mockups, tags only
g=36; h=full.shape[0]; W=3*w+4*g; ov=Image.new('RGB',(W,h+2*g+110),(244,243,240)); d=ImageDraw.Draw(ov); ft=ImageFont.truetype('/home/user/arwa/assets/fonts/ibmplexsans-static/IBMPlexSans-Bold.ttf',76)
for i,im in enumerate(ims): x=g+i*(w+g); ov.paste(im,(x,g+110)); d.text((x+w/2,g+48),'ABC'[i],font=ft,fill=(25,25,25),anchor='mm')
ov.save('../logi-move_shop-sign_options-overview_ar-en_v01.png')
sh=Image.new('RGB',(1950,2610))
for i,im in enumerate(ims): sh.paste(im.crop((0,60,1300,640)).resize((1950,870),3),(0,870*i))
sh.save('crops.png')

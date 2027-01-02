"""Lettering -> shapely outlines in mm, Y down, width 2500. Options A, B from OFL fonts; C drawn on a grid."""
import io, numpy as np, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, LineString, MultiPolygon, box
from shapely.ops import unary_union
from shapely import affinity as af
F='/home/user/arwa/assets/fonts/'
def font(path,**ax):
    t=TTFont(F+path)
    if ax: t=instantiateVariableFont(t,ax)
    b=io.BytesIO(); t.save(b); return TTFont(io.BytesIO(b.getvalue())),b.getvalue()
def flat(rec,dx,dy,n=24):
    cs=[];c=[]
    for op,a in rec:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='qCurveTo':
            p=c[-1]; pts=list(a)
            if pts[-1] is None:
                pts=pts[:-1]; s=((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2); c=[s];p=s;pts.append(s)
            for i,q in enumerate(pts[:-1]):
                e=pts[i+1] if i==len(pts)-2 else ((q[0]+pts[i+1][0])/2,(q[1]+pts[i+1][1])/2)
                for t in np.linspace(0,1,n)[1:]: c.append(tuple((1-t)**2*np.array(p)+2*t*(1-t)*np.array(q)+t*t*np.array(e)))
                p=e
        elif op=='curveTo':
            p0=np.array(c[-1]);p1,p2,p3=map(np.array,a)
            for t in np.linspace(0,1,n)[1:]: c.append(tuple((1-t)**3*p0+3*t*(1-t)**2*p1+3*t*t*(1-t)*p2+t**3*p3))
        elif op in('closePath','endPath'):
            if len(c)>2: cs.append([(x+dx,y+dy) for x,y in c])
            c=[]
    return cs
def nonzero(cs):
    # glyph-level: outer contours are one winding, holes the other
    P=[(Polygon(c).buffer(0),np.sign(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(c,c[1:]+c[:1])))) for c in cs]
    s=max(P,key=lambda p:p[0].area)[1]
    return unary_union([p for p,k in P if k==s]).difference(unary_union([p for p,k in P if k!=s]))
def text(f,s,rtl=False,track=0,space=None):
    t,d=f; hf=hb.Font(hb.Face(d)); b=hb.Buffer(); b.add_str(s); b.direction='rtl' if rtl else 'ltr'
    b.script='Arab' if rtl else 'Latn'; b.language='ar' if rtl else 'en'; hb.shape(hf,b)
    gs=t.getGlyphSet(); x=0; out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=t.getGlyphName(i.codepoint); r=DecomposingRecordingPen(gs); gs[n].draw(r)
        cs=flat(r.value,x+p.x_offset,p.y_offset)
        if cs: out.append(nonzero(cs))
        x+=p.x_advance+track
        if space is not None and not cs: x+=space
    return af.scale(unary_union(out),1,-1,origin=(0,0))
def fitw(g,w):
    k=w/(g.bounds[2]-g.bounds[0]); g=af.scale(g,k,k,origin=(0,0)); return af.translate(g,-g.bounds[0]-w/2,-g.bounds[1])
def soften(g,r): return g.buffer(-r*.55).buffer(r*1.1).buffer(-r*.55)   # rounds both corner types
def spread(ar,low,high=14):
    # open the dots away from the strokes so they stay separate when seen from below
    ps=polys(ar); mid=(ar.bounds[1]+ar.bounds[3])/2; big=max(p.area for p in ps); o=[]
    for p in ps:
        if p.area<big*.2: p=af.translate(p,0,low if p.centroid.y>mid else -high)
        o.append(p)
    return unary_union(o)
def stack(ar,la,gap):
    ar=spread(ar,26); ar=af.translate(ar,0,-ar.bounds[1])
    la=af.translate(la,0,ar.bounds[3]+gap-la.bounds[1]); g=unary_union([ar,la])
    return af.translate(g,0,-(g.bounds[1]+g.bounds[3])/2),ar,la
W=2500
def A():
    k=font('notokufiarabic/NotoKufiArabic[wght].ttf',wght=900); l=font('inter/Inter[opsz,wght].ttf',wght=900,opsz=32)
    return stack(fitw(text(k,'لوجي موف',1,space=-60),W),fitw(text(l,'LOGI MOVE',track=620),W*.84),100)
# ---- drawn options: constant stroke on a skeleton. ch = corner size; rnd -> true fillets and round caps (B), else chamfers (C)
def st(pts,w,ch=.55,closed=False,rnd=False):
    P=[np.array(p[:2],float) for p in pts]; R=[p[2] if len(p)>2 else ch for p in pts]; out=[]; n=len(P)
    for i in range(n):
        if not closed and i in(0,n-1): out.append(P[i]);continue
        a,b,c=P[i-1],P[i],P[(i+1)%n]; u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); r=R[i]
        if r==0: out.append(b);continue
        p,q=b+u*r,b+v*r
        if rnd:
            k=.5523; out+=[(1-t)**3*p+3*t*(1-t)**2*(p-u*r*k)+3*t*t*(1-t)*(q-v*r*k)+t**3*q for t in np.linspace(0,1,40)]
        else: out+=[p,q]
    kw=dict(cap_style=1,join_style=1,quad_segs=24) if rnd else dict(cap_style=2,join_style=2,mitre_limit=5)
    if closed:
        r=Polygon(out); kw.pop('cap_style'); return r.buffer(w/2,**kw).difference(r.buffer(-w/2,**kw))
    return LineString(out).buffer(w/2,**kw)
flip=lambda g:af.scale(g,1,-1,origin=(0,0))
def B():
    w=.92; o=[]; pr=lambda *a,**k:o.append(st(*a,w,rnd=True,**k)); R=1.2
    dot=lambda x,y:o.append(LineString([(x,y),(x,y+.001)]).buffer(.6,quad_segs=32))
    ring=lambda x:pr([(x,0),(x+2.4,0),(x+2.4,2.4),(x,2.4)],closed=True,ch=R)
    def waw(x): ring(x); pr([(x+2.4,1.2),(x+2.4,-1.85,1.5),(x-.3,-1.85)])
    pr([(21.3,4.7),(21.3,0,1.1),(18,0)]); waw(16.2); n=len(o)
    pr([(11.5,2.4),(14.4,2.4,1.3),(14.4,0,.35),(10.2,0)]); dot(12.9,-1.55)
    pr([(11,0),(9.3,0,.85),(9.3,-1.85,1.0),(6.1,-1.85,1.3),(6.1,.55)]); dot(6.95,-3.35); dot(8.45,-3.35); o[n:]=[af.translate(g,.45,0) for g in o[n:]]; n=len(o)
    ring(1.9); pr([(3.1,0),(0,0)]); waw(-1.9)
    f=-5.7; ring(f); pr([(f+1.2,0),(f-3.0,0,1.3),(f-3.0,1.75)]); dot(f+1.2,4.05); o[n:]=[af.translate(g,-.65,0) for g in o[n:]]
    ar=unary_union(o); o.clear()
    def L(x): pr([(x,4),(x,0,.5),(x+2.1,0)])
    def O(x): pr([(x,0),(x+3.4,0),(x+3.4,4),(x,4)],closed=True,ch=1.7)
    def G(x): pr([(x+3.0,3.45),(x+2.4,4,.7),(x,4,1.7),(x,0,1.7),(x+3.2,0,1.5),(x+3.2,1.85,.2),(x+2.0,1.85)])
    def I(x): pr([(x,0),(x,4)])
    def M(x): pr([(x,0),(x,4,0),(x+1.9,1.2,0),(x+3.8,4,0),(x+3.8,0)])
    def V(x): pr([(x,4),(x+1.6,0,0),(x+3.2,4)])
    def E(x): pr([(x+2.3,4),(x,4,.5),(x,0,.5),(x+2.3,0)]); pr([(x,2),(x+2.0,2)])
    x=0
    for fn,ad in((L,3.9),(O,5.2),(G,5.1),(I,4.0),(M,5.6),(O,4.9),(V,5.0),(E,0)): fn(x); x+=ad
    return stack(fitw(flip(ar),W),fitw(flip(unary_union(o)),1380),100)
def para(x,y,w=1.05,h=.95,s=.4): return Polygon([(x-w/2-s/2,y-h/2),(x+w/2-s/2,y-h/2),(x+w/2+s/2,y+h/2),(x-w/2+s/2,y+h/2)])
def C_():
    w=1.0; o=[]; pr=lambda *a,**k:o.append(st(*a,w,**k))
    ring=lambda x:pr([(x,0),(x+2.3,0),(x+2.3,2.3),(x,2.3)],closed=True)
    tri=lambda x,y:Polygon([(x-.6,y+.1),(x-.6,y-.5),(x-.5,y-.5),(x+.5,y),(x+.6,y+.1)])      # slanted cut on a vertical end
    tl=lambda x,y:Polygon([(x-.1,y-.6),(x-.1,y+.6),(x,y+.5),(x+.5,y-.5),(x+.5,y-.6)])        # slanted cut on a left-pointing end, '/' direction
    tL=lambda x,y:Polygon([(x-.1,y+.6),(x+.45,y+.6),(x+.42,y+.5),(x,y-.5),(x-.1,y-.6)])
    def waw(x): ring(x); pr([(x+2.3,1.2),(x+2.3,-1.9),(x-.5,-1.9)]); cuts.append(tL(x-.5,-1.9))
    cuts=[]
    pr([(21.7,5),(21.7,0),(18.6,0)]); cuts.append(tri(21.7,5)); waw(16.7); n=len(o); m=len(cuts)
    pr([(11.4,2.3),(13.7,2.3),(14.75,0),(10.2,0)],ch=0); cuts.append(tL(11.4,2.3)); o.append(para(12.6,-1.6))
    pr([(11,0),(9.2,0),(9.2,-1.9),(6.3,-1.9),(6.3,.8)]); cuts.append(tri(6.3,.8)); o+= [para(6.95,-3.3),para(8.55,-3.3)]; o[n:]=[af.translate(g,.35,0) for g in o[n:]]; cuts[m:]=[af.translate(g,.35,0) for g in cuts[m:]]; n=len(o); m=len(cuts)
    ring(2.2); pr([(2.9,0),(.3,0)]); waw(-1.6)
    f=-5.6; ring(f); pr([(f+.8,0),(f-3.3,0),(f-3.3,1.8)]); cuts.append(tri(f-3.3,1.8)); o.append(para(f+1.15,3.75)); o[n:]=[af.translate(g,-.7,0) for g in o[n:]]; cuts[m:]=[af.translate(g,-.7,0) for g in cuts[m:]]
    ar=unary_union(o).difference(unary_union(cuts)); o.clear(); cuts.clear()
    def L(x): pr([(x,4.5),(x,0,0),(x+2.7,0)])
    def O(x): pr([(x,0),(x+3,0),(x+3,4),(x,4)],closed=True,ch=.9)
    def G(x): pr([(x+3.3,4),(x,4,.9),(x,0,.9),(x+3,0,.9),(x+3,2.1,0),(x+1.6,2.1)])
    def I(x): pr([(x,-.5),(x,4.5)])
    def M(x): o.append(Polygon([(x-.5,-.5),(x-.5,4.5),(x+.6,4.5),(x+2,2.2),(x+3.4,4.5),(x+4.5,4.5),(x+4.5,-.5),(x+3.5,-.5),(x+3.5,2.75),(x+2,.35),(x+.5,2.75),(x+.5,-.5)]))
    def V(x): o.append(Polygon([(x-.5,4.5),(x+.6,4.5),(x+1.85,1.0),(x+3.1,4.5),(x+4.2,4.5),(x+2.4,-.5),(x+1.3,-.5)]))
    def E(x): pr([(x+3,4),(x,4,0),(x,0,0),(x+3,0)]); pr([(x,2),(x+2.6,2)])
    x=0
    for fn,ad in((L,5.3),(O,6.2),(G,6.2),(I,5.4),(M,7.2),(O,5.6),(V,6.8),(E,0)): fn(x); x+=ad
    return stack(fitw(flip(ar),W),fitw(flip(unary_union(o)),W*.78),100)
OPT={'a':A,'b':B,'c':C_}
def polys(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>50]
def svgpath(g): return ' '.join('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords[:-1])+' Z' for p in polys(g) for r in [p.exterior,*p.interiors])
if __name__=='__main__':
    from PIL import Image,ImageDraw
    sh=Image.new('RGB',(1400,2100),'white'); d=ImageDraw.Draw(sh)
    for i,(k,fn) in enumerate(OPT.items()):
        g,ar,la=fn(); b=g.bounds; ab=ar.bounds; lb=la.bounds
        def thin(h):
            lo=2
            for r in np.arange(4,60,1):
                if h.buffer(-r).area==0 or len(polys(h.buffer(-r).buffer(r*1.02)))!=len(polys(h)): return 2*r
        print(k,'total h',round(b[3]-b[1]),'Arabic h',round(ab[3]-ab[1]),'Latin h',round(lb[3]-lb[1]),'min stroke ar/la',thin(ar),thin(la),'pieces',len(polys(ar)),len(polys(la)))
        m=60; s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{b[2]-b[0]+2*m:.0f}mm" height="{b[3]-b[1]+2*m:.0f}mm" viewBox="{b[0]-m:.1f} {b[1]-m:.1f} {b[2]-b[0]+2*m:.1f} {b[3]-b[1]+2*m:.1f}"><title>LOGI MOVE shop sign, option {k.upper()}, 1:1 mm</title><path id="arabic" fill="#000" fill-rule="evenodd" d="{svgpath(ar if k else ar)}"/><path id="latin" fill="#000" fill-rule="evenodd" d="{svgpath(la)}"/></svg>'
        dy=b[1]-min(ab[1],0); s=s.replace('<path id="arabic"',f'<path id="arabic" transform="translate(0 {b[1]-ab[1]:.2f})"').replace('<path id="latin"',f'<path id="latin" transform="translate(0 {b[1]-ab[1]:.2f})"')
        open(f'../logi-move_shop-sign_option-{k}-artwork_ar-en_v01.svg','w').write(s)
        for p in polys(g):
            T=lambda r:[(700+x*.5,350+700*i+y*.5) for x,y in r.coords]
            d.polygon(T(p.exterior),fill='black'); [d.polygon(T(h),fill='white') for h in p.interiors]
    sh.save('artwork-preview.png')

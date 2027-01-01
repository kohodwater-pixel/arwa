import numpy as np,random
random.seed(8);rng=np.random.default_rng(8);N=[0]
def noise(n,amp,k=5):
    v=rng.normal(size=n+4*k);w=np.hanning(2*k+1);v=np.convolve(v,w/w.sum(),'same')[2*k:2*k+n];return amp*v/(v.std()+1e-9)
P=lambda xs,ys:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(xs,ys))
def tower(cx,w,top,base,pal,cap=.3):
    """weathered sandstone mass: flat-rounded cap, vertical facets lit from the left, a few strata"""
    N[0]+=1;i=N[0];n=70
    lit,mid,sh,line=pal;h=base-top
    u=np.linspace(-1,1,60);d=w*cap
    sil=top+d*(1-(1-np.abs(u)**3.4)**.5)+noise(60,w*.014,3)+random.uniform(-.05,.05)*w*u
    t=np.linspace(0,1,n);ya=top+d+(h-d)*t
    L=cx-w/2-w*.07*t**1.5+noise(n,w*.014,5)*np.minimum(1,t*6);R=cx+w/2+w*.07*t**1.5+noise(n,w*.014,5)*np.minimum(1,t*6)
    xs=np.r_[L[::-1],cx+u*w/2,R];ys=np.r_[ya[::-1],sil,ya]
    s=f'<clipPath id="c{i}"><path d="{P(xs,ys)}Z"/></clipPath><g clip-path="url(#c{i})"><rect x="{cx-w:.0f}" y="{top-15:.0f}" width="{2*w:.0f}" height="{h+25:.0f}" fill="{lit}"/>'
    y=np.linspace(top-15,base+5,n);e=[-.27,-.2,.02,.1,.24]
    e=[v+random.uniform(-.05,.05) for v in e];B=[cx+v*w*(1+.25*np.linspace(0,1,n))+noise(n,w*.018,6) for v in e]
    for l,r,c in[(B[0],B[1]+w*.04*np.linspace(-1,1.2,n),sh),(B[2],B[4],mid),(B[4],np.full(n,cx+w),sh),(B[3],B[3]+w*.035*np.linspace(-.6,1.5,n),sh)]:
        r=np.maximum(r,l);s+=f'<path d="{P(np.r_[l,r[::-1]],np.r_[y,y[::-1]])}Z" fill="{c}"/>'
    for f in [.17,.24,.47,.53,.78]:
        x=np.linspace(cx-w*.75,cx+w*.75,40);y1=top+h*(f+random.uniform(-.03,.03))+noise(40,2.4,4);th=np.maximum(0,random.uniform(2,6)+noise(40,2.5,4))
        s+=f'<path d="{P(np.r_[x,x[::-1]],np.r_[y1,(y1+th)[::-1]])}Z" fill="{line}" opacity="{random.uniform(.2,.4):.2f}"/>'
    return s+'</g>'
def palm(x,y,h,c1='#4F5B2E',c2='#6B7838'):
    s=f'<path d="M{x-3} {y}Q{x+h*.05} {y-h*.5} {x+h*.02} {y-h}l4 0Q{x+h*.05+7} {y-h*.5} {x+5} {y}Z" fill="#6E4427"/>'
    X,Y=x+h*.02+2,y-h
    for j,a in enumerate(np.linspace(-205,25,11)):
        r=np.radians(a+random.uniform(-6,6));l=h*.5*random.uniform(.85,1.05)
        ex,ey=X+l*np.cos(r),Y+l*np.sin(r)*.62+l*.3;mx,my=X+l*.55*np.cos(r),Y+l*.75*np.sin(r)-l*.1;d=h*.055
        s+=f'<path d="M{X:.1f} {Y:.1f}Q{mx:.1f} {my-d:.1f} {ex:.1f} {ey:.1f}Q{mx:.1f} {my+d:.1f} {X:.1f} {Y:.1f}Z" fill="{c1 if j%2 else c2}"/>'
    return s
far=('#F3DEC3','#EFD5B5','#E8C8A3','#DDB58B'); mid=('#EBC496','#DFAE78','#C98F5A','#A9683A'); near=('#E6B27A','#D2925A','#AC663A','#85452A')
H=900;S=''
for a in [(330,190,768,H,far),(470,150,800,H,far),(610,170,812,H,far),(745,200,772,H,far)]:S+=tower(*a)
for a in [(372,58,742,H,mid,.5),(262,190,690,H,mid),(716,52,770,H,mid,.5),(812,190,704,H,mid)]:S+=tower(*a)
for a in [(70,270,622,H+10,near),(1022,260,634,H+10,near),(218,66,716,H+10,near,.5),(878,74,738,H+10,near,.5)]:S+=tower(*a)
for a in [(150,200,790,H+10,near),(960,190,800,H+10,near)]:S+=tower(*a)
# sand floor then oasis palms
xs=np.linspace(0,1080,60)
S+=f'<path d="{P(np.r_[xs,1080,0],np.r_[868+9*np.sin(xs/150)+4*np.sin(xs/47),1000,1000])}Z" fill="#EFCFA2"/>'
for x,y,h in [(352,892,78),(398,896,104),(446,893,70),(640,893,74),(690,897,108),(738,893,82),(566,892,56),(508,893,62)]:S+=palm(x,y,h)
for x in range(325,775,17):S+=f'<ellipse cx="{x}" cy="{897+random.uniform(-3,3):.0f}" rx="{random.uniform(12,20):.0f}" ry="{random.uniform(7,13):.0f}" fill="{random.choice(["#4F5B2E","#5D6933","#6B7838"])}"/>'
g=896+7*np.sin(xs/170+1)
S+=f'<path d="{P(np.r_[xs,1080,0],np.r_[g,1350,1350])}Z" fill="url(#gr)"/>'
ic='fill="none" stroke="#F6DDB8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
cup=f'<svg class="ic" viewBox="0 0 100 100" {ic}><path d="M20 42h50v20a20 20 0 0 1-20 20H40a20 20 0 0 1-20-20z"/><path d="M70 48h6a10 10 0 0 1 0 20h-7"/><path d="M14 93h62"/><path d="M35 30c-6-7 6-10 0-18M54 30c-6-7 6-10 0-18"/></svg>'
grill=f'<svg class="ic" viewBox="0 0 100 100" {ic}><path d="M14 50h72a36 27 0 0 1-72 0z"/><path d="M34 74 24 95M66 74l10 21"/><path d="M8 34h84"/><g fill="#F6DDB8" stroke="none"><rect x="23" y="24" width="15" height="20" rx="5"/><rect x="42" y="24" width="15" height="20" rx="5"/><rect x="61" y="24" width="15" height="20" rx="5"/></g></svg>'
open('waai-travel_trip-post_alula_ar_v01.html','w').write(f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Waai Travel - AlUla trip post</title><style>
@font-face{{font-family:Cairo;src:url(assets/cairo-variable.ttf);font-weight:200 1000}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:Cairo}}
.a{{position:absolute}}.scene{{inset:0;width:1080px;height:1350px}}
.logo{{width:520px;left:280px;top:26px}}
h1{{left:0;right:0;top:326px;text-align:center;font-weight:900;font-size:200px;line-height:1.25;color:#8C0B10;white-space:nowrap}}
.date{{left:0;right:0;top:580px;text-align:center;font-weight:900;font-size:120px;line-height:1.3;color:#3A3A3A;white-space:nowrap}}
.lab{{right:72px;top:926px;font-weight:700;font-size:36px;line-height:1.5;color:#F6DDB8}}
.m{{top:1000px;display:flex;gap:22px;align-items:flex-start;color:#fff}}
.ic{{width:96px;height:96px;flex:none;margin-top:14px}}
.m b{{display:block;font-weight:900;font-size:56px;line-height:1.35}}.m span{{display:block;font-weight:700;font-size:42px;line-height:1.5;white-space:nowrap}}
</style></head><body>
<svg class="a scene" viewBox="0 0 1080 1350"><defs><linearGradient id="sk" x2="0" y2="1"><stop offset=".3" stop-color="#fff"/><stop offset=".62" stop-color="#FCEFDF"/></linearGradient><linearGradient id="gr" x2="0" y2="1"><stop stop-color="#8C0B10"/><stop offset="1" stop-color="#6E090D"/></linearGradient></defs><rect width="1080" height="1350" fill="url(#sk)"/>{S}</svg>
<img class="a logo" src="assets/waai-travel_logo_full-colour_en_v01.png" alt="Waai Travel">
<h1 class="a">رحلة العُلا</h1><div class="a date">8 يناير</div>
<div class="a lab">الرحلة تشمل:</div>
<div class="a m" style="right:72px">{cup}<div><b>فطور</b><span>هيبو</span></div></div>
<div class="a m" style="right:452px">{grill}<div><b>غداء</b><span>بوفيه مفتوح أو مشاوي</span><span>في مزرعة</span></div></div>
</body></html>''')

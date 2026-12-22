# New Year editions: adds a vector decoration layer to the finished stories, nothing else is changed
import os,math,random
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
JOBS=[('year-end-story/wonder-car_year-end-story_all-packages%s','_ar_v03',(680,644,82),(352,598,.62),[(64,372,1016,512),(795,515,1000,760),(560,560,800,680),(100,500,560,770)],760),
      ('year-end-wash-polish/wonder-car_year-end-story_wash-polish%s','_ar_v01',(893,634,92),(566,690,1),[(64,372,1016,535),(765,545,1020,655),(110,535,985,1070)],1055)]
def build(stem,ver,year,glint,avoid,limit,light):
    R=random.Random(2027)
    gold,red,sil=('#A67A22','#BD2025','#85858f') if light else ('#E9CB8B','#EC4249','#FFFFFF')
    avoid=[(300,225,780,388)]+avoid
    B=[(182,212,176,34,gold,.95),(912,186,196,38,red,.95),(545,112,108,26,sil,.75),(1000,430,92,22,gold,.8),(66,446,88,22,red,.8)]
    free=lambda x,y,p=14:not any(a-p<x<c+p and b-p<y<d+p for a,b,c,d in avoid) and all(math.hypot(x-q[0],y-q[1])>q[2]*.8 for q in B)
    grads=''; out=''
    def burst(i,cx,cy,r,n,col,op):
        nonlocal grads,out
        grads+=f'<radialGradient id="b{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset=".1" stop-color="{col}" stop-opacity="0"/><stop offset=".55" stop-color="{col}" stop-opacity=".55"/><stop offset="1" stop-color="{col}"/></radialGradient>'
        g=''
        for ring,(k,m) in enumerate(((1,n),(.66,int(n*.7)))):
            for j in range(m):
                t=2*math.pi*(j+.5*ring)/m+R.uniform(-.05,.05); L=r*k*R.uniform(.84,1); d=r*.10*k
                x0,y0=cx+math.cos(t)*L*.2,cy+math.sin(t)*L*.2
                xm,ym=cx+math.cos(t)*L*.65,cy+math.sin(t)*L*.65; x1,y1=cx+math.cos(t)*L,cy+math.sin(t)*L+d
                g+=f'<path d="M{x0:.1f} {y0:.1f}Q{xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f}" stroke="url(#b{i})" stroke-width="{2.6 if ring==0 else 1.8}"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="{R.uniform(2.2,3.8):.1f}" fill="{col}"/>'
        out+=f'<g opacity="{op}" fill="none" stroke-linecap="round">{g}</g>'
    for i,b in enumerate(B): burst(i,*b)
    def star(x,y,s,col,o=1): return f'<path opacity="{o:.2f}" fill="{col}" d="M{x} {y-s:.1f}Q{x} {y} {x+s:.1f} {y}Q{x} {y} {x} {y+s:.1f}Q{x} {y} {x-s:.1f} {y}Q{x} {y} {x} {y-s:.1f}Z"/>'
    c=''; k=0
    while k<80:                                  # confetti: slanted slips like the logo bars, thinner towards the cards
        x,y=R.uniform(20,1060),24+(limit-24)*R.random()**1.35
        if not free(x,y): continue
        k+=1; col=R.choice([gold,gold,red,red,sil]); w,h=R.uniform(5,9),R.uniform(11,20); a=R.uniform(0,180)
        c+=f'<rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1" fill="{col}" opacity="{R.uniform(.55,.95):.2f}" transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) skewX(16)"/>'
    for x,y,a,col in((70,300,20,gold),(1022,318,-24,sil),(300,70,64,red),(765,58,-50,gold),(38,620,8,gold),(1046,560,-10,red)):   # streamers
        c+=f'<path d="M0 -34c16 8 16 16 0 23s-16 15 0 23 16 15 0 23" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round" opacity=".9" transform="translate({x} {y}) rotate({a})"/>'
    k=0
    while k<28:
        x,y=round(R.uniform(24,1056)),round(R.uniform(30,limit-40))
        if free(x,y,22): c+=star(x,y,R.uniform(6,15),R.choice([gold,gold,sil]),R.uniform(.6,1)); k+=1
    yx,yy,ys=year
    stops=('#8A6216','#C79A3C','#7D5712') if light else ('#F7E3B4','#D9AE5C','#F3DCA6')
    grads+=''.join(('<linearGradient id="yr" x1="0" y1="0" x2="1" y2="1">',*(f'<stop offset="{o}" stop-color="{s}"/>' for o,s in zip((0,.5,1),stops)),'</linearGradient>'))
    grads+='<radialGradient id="gw"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".3" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    # rays fade out behind the logo and headline
    mask='<filter id="mb" x="-.2" y="-.5" width="1.4" height="2"><feGaussianBlur stdDeviation="13"/></filter><mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><rect width="1080" height="1920" fill="#fff"/><g filter="url(#mb)"><rect x="305" y="228" width="470" height="156"/><rect x="%d" y="392" width="%d" height="112"/></g></mask>'%((180,720) if 'all-' in stem else (165,750))
    back=f'<svg class="scene" viewBox="0 0 1080 1920"><defs>{grads}{mask}</defs><g mask="url(#mk)">{out}</g>{c}<text x="{yx}" y="{yy}" text-anchor="middle" direction="ltr" font-family="Cairo" font-weight="900" font-size="{ys}" fill="url(#yr)">2027</text></svg>'
    gx,gy,gs=glint
    front=f'<svg class="scene" viewBox="0 0 1080 1920"><circle cx="{gx}" cy="{gy}" r="{48*gs}" fill="url(#gw)"/><g transform="translate({gx} {gy})"><path fill="#fff" d="M0 {-38*gs:.1f}C{1.6*gs:.1f} {-6*gs:.1f} {6*gs:.1f} {-1.6*gs:.1f} {38*gs:.1f} 0C{6*gs:.1f} {1.6*gs:.1f} {1.6*gs:.1f} {6*gs:.1f} 0 {38*gs:.1f}C{-1.6*gs:.1f} {6*gs:.1f} {-6*gs:.1f} {1.6*gs:.1f} {-38*gs:.1f} 0C{-6*gs:.1f} {-1.6*gs:.1f} {-1.6*gs:.1f} {-6*gs:.1f} 0 {-38*gs:.1f}Z"/></g></svg>'
    v='-light' if light else ''
    s=open(stem%v+ver+'.html').read()
    i=s.index('</svg>',s.index('<svg class="scene"'))+6; s=s[:i]+back+s[i:]
    i=s.index('<svg style="left:'); i=s.index('</svg>',i)+6; s=s[:i]+front+s[i:]
    open(stem%v+'_new-year'+ver+'.html','w').write(s)
for j in JOBS:
    for l in (0,1): build(*j,l)

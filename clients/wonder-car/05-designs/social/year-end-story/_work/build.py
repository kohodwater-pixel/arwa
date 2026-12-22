import os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
src=open('../../../01-brief/content_year-end-story_2026-12-22.md').read()
P={}                                              # text comes straight from the content file
for k,lab,z in (('ELITE START','الباقة الثالثة','start'),('ELITE FRONT','الباقة الثانية','front'),('ELITE FULL','الباقة الأولى','full')):
    b=[x for x in src.split('## '+lab)[1].split('\n\n')[0].split('\n')[1:] if not x.startswith('Sent by')]
    it=[x[2:].strip() for x in b if x.startswith('- ')]
    tier=re.search(k+r' [–—-] (حماية \w+)',src).group(1)
    P[k]=dict(z=z,tier=tier,desc=b[0],price=b[1].split()[0],items=[x if x.endswith('.') else x+'.' for x in it])
CAMP=re.search('Campaign: (.+)',src).group(1); LINE=re.search('marketing line: (.+)',src).group(1)
s=open('../story-offer-template/wonder-car_story-offer_template-empty_ar_v01.html').read()
i=s.index('<svg class="car"');stage=s[i:s.index('</svg>',i)+6]
def car(z,left,roof,w,extra=''):
    return stage.replace('class="car"',f'style="left:{left}px;top:{roof-28*w/1672:.0f}px;width:{w}px;{extra}"').replace('assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png',f'assets/wonder-car_suv_zone-{z}.png')
def scene(y,top):
    return f'''<svg class="scene" viewBox="0 0 1080 1920"><defs>
<linearGradient id="s1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BD2025" stop-opacity="0"/><stop offset=".6" stop-color="#BD2025" stop-opacity=".5"/><stop offset="1" stop-color="#BD2025" stop-opacity="0"/></linearGradient>
<radialGradient id="s3"><stop offset="0" stop-color="#4a4a52"/><stop offset=".55" stop-color="#1e1e22" stop-opacity=".8"/><stop offset="1" stop-color="#070709" stop-opacity="0"/></radialGradient>
<linearGradient id="s2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f1f23" stop-opacity="0"/><stop offset=".25" stop-color="#1f1f23"/><stop offset="1" stop-color="#08080a"/></linearGradient></defs>
<ellipse cx="540" cy="{y}" rx="760" ry="340" fill="url(#s3)"/>
<g fill="url(#s1)" transform="translate(0 {top})"><path d="M160 0H340L540 800H360Z"/><path d="M400 0H580L780 800H600Z"/><path d="M640 0H820L1020 800H840Z"/></g>
<rect y="{y+130}" width="1080" height="{1920-y-130}" fill="url(#s2)"/></svg>'''
price=lambda k:f'<div class="pricebox"><span class="r">&#x20C1;</span><span>{P[k]["price"]}</span></div>'
ul=lambda k:'<ul>'+''.join(f'<li><span>{x}</span></li>' for x in P[k]['items'])+'</ul>'
step=lambda n:'<div class="step">'+''.join(f'<i{" class=on" if j<n else ""}></i>' for j in range(3))+'</div>'
badge='<div class="badge"><span class="a">ضمان</span><span class="b">10</span><span class="c">سنوات</span></div>'
logo='<img class="logo" src="assets/wonder-car_logo_white_en_v01.svg" alt="Wonder Car">'
ICON='<svg viewBox="0 0 24 24"><rect width="24" height="24" rx="7" fill="#BD2025"/><path transform="translate(4.4 4.4) scale(.633)" fill="#fff" d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.6.1.3 0 .7-.2 1z"/></svg>'
foot=f'<div class="foot"><div class="row"><p>{LINE}</p><div class="phone">{ICON}<span>0566707043</span></div></div><div class="row follow"><span>تابعونا على حسابات التواصل</span><b>wondercar.med</b></div></div>'
def save(n,cls,body):
    open(f'wonder-car_year-end-story_{n}_ar_v02.html','w').write(f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Wonder Car</title>\n<link rel="stylesheet" href="assets/story.css"></head><body><div class="story {cls}">\n{body}\n</div></body></html>')
cards=''.join(f'<div class="panel p{i}"><div class="who">{step(i)}<div class="en">{k}</div><div class="tier">{P[k]["tier"]}</div><div class="desc">{P[k]["desc"]}</div></div>{ul(k)}{price(k)}</div>\n' for i,k in enumerate(P,1))
save('all-packages','all',scene(620,350)+logo+car('none',90,516,468,'filter:brightness(1.12);')+f'<div class="t head">{CAMP}</div>'+badge+'<div class="scope">لجميع الباقات</div>'+cards+foot)
for k,v in P.items():
    save(k.lower().replace(' ','-'),'one',scene(900,360)+logo+car(v['z'],126,714,786)+f'<div class="t camp">{CAMP}</div><div class="t name en">{k}</div><div class="t tier">{v["tier"]}</div><div class="t desc">{v["desc"]}</div>'+badge+f'<div class="panel">{ul(k)}{price(k)}</div>'+foot)

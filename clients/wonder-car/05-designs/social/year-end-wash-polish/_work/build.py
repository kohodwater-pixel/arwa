import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
Y='../year-end-story/wonder-car_year-end-story_all-packages%s_ar_v03.html'
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)+len(b)]
for v in ('','-light'):
    s=open(Y%v).read()
    scene=cut(s,'<svg class="scene"','</svg>').replace('cy="620"','cy="780"').replace('y="750" width="1080" height="1170"','y="930" width="1080" height="990"').replace('y="650" width="1080" height="900"','y="880" width="1080" height="800"').replace('translate(0 350)','translate(0 370)')
    car=cut(s,'<svg style="left:','</svg>')
    car=car.replace('left:90px;top:508px;width:468px','left:92px;top:529px;width:896px').replace('wonder-car_suv_zone-none','wonder-car_suv_dark-bg')
    icon=cut(s,'<svg viewBox="0 0 24 24">','</svg>')
    logo='full-colour' if v else 'white'
    p=lambda c,n,x:f'<div class="card {c}"><div class="name">{n}</div><div class="price"><span class="r">&#x20C1;</span><span>{x}</span></div></div>'
    open(f'wonder-car_year-end-story_wash-polish{v}_ar_v01.html','w').write(f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Wonder Car</title>
<link rel="stylesheet" href="assets/story.css"></head><body><div class="story {v[1:]}">
{scene}<img class="logo" src="assets/wonder-car_logo_{logo}_en_v01.svg" alt="Wonder Car">
<div class="head">عروض نهاية العام</div>
{car}
{p('wash','الغسيل','20.27')}
{p('polish','تلميع الخارجي','227')}
<div class="foot"><div class="phone">{icon}<span>0566707043</span></div><div class="follow"><span>Follow us on social media</span><b>wondercar.med</b></div></div>
</div></body></html>''')

import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
C='assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png'
old=open('../year-end-packages/wonder-car_year-end-package_gold_ar_v01.html').read()
i=old.index('<svg class="stage"');stage=old[i:old.index('</svg>',i)+6].replace('class="stage"','class="car"').replace('assets/wonder-car_suv_zone-gold.png',C)
rows=''.join(f'<li class="row"><span class="row-text" id="row-{n}"></span></li>\n' for n in range(1,9))
pr=''.join(f'<div class="price glass price-{n}"><div class="price-label" id="price-{n}-label"></div><div class="price-value" id="price-{n}-value"></div></div>\n' for n in (1,2,3))
h=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Wonder Car story</title>
<link rel="stylesheet" href="assets/story.css"></head><body><div class="story">
<svg class="scene" viewBox="0 0 1080 1920"><defs>
<linearGradient id="s1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BD2025" stop-opacity="0"/><stop offset=".45" stop-color="#BD2025" stop-opacity=".34"/><stop offset="1" stop-color="#BD2025" stop-opacity="0"/></linearGradient>
<linearGradient id="s2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1d21" stop-opacity="0"/><stop offset=".3" stop-color="#1d1d21"/><stop offset="1" stop-color="#08080a"/></linearGradient></defs>
<g fill="url(#s1)"><path d="M70 60H270L540 1180H340Z"/><path d="M340 60H540L810 1180H610Z"/><path d="M610 60H810L1080 1180H880Z"/></g>
<rect y="1290" width="1080" height="630" fill="url(#s2)"/></svg>
{stage}
<div class="headline" id="headline"></div>
<div class="tag" id="tag"></div>
<div class="offer glass"><div class="offer-title" id="offer-title"></div><div class="offer-sub" id="offer-sub"></div>
<svg class="divider" viewBox="0 0 34 138"><path d="M0 0H10L34 138H24Z" fill="#D9292F"/></svg>
<div class="discount" id="discount"></div></div>
{pr}<div class="package"><div class="package-title" id="package-title"></div><ul class="list">
{rows}</ul></div>
<div class="foot"></div>
<div class="badge" id="badge"></div>
<img class="logo" src="assets/wonder-car_logo_white_en_v01.svg" alt="Wonder Car">
<div class="contacts glass" id="contacts"></div>
</div></body></html>'''
open('wonder-car_story-offer_template-empty_ar_v01.html','w').write(h)
open('wonder-car_story-offer_template-year-end-headline_ar_v01.html','w').write(h.replace('id="headline"></div>','id="headline">عروض<br>نهاية العام</div>').replace('id="tag"></div>','id="tag">في وندر كار</div>'))

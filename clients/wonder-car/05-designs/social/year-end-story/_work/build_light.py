# makes the light story from the dark v03 HTML, so the text is the same by construction
import os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
s=open('wonder-car_year-end-story_all-packages_ar_v03.html').read()
i=s.index('<svg class="scene"');j=s.index('</svg>',i)+6
scene='''<svg class="scene" viewBox="0 0 1080 1920"><defs>
<linearGradient id="s1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c9d0" stop-opacity="0"/><stop offset=".55" stop-color="#c9c9d0" stop-opacity=".5"/><stop offset="1" stop-color="#c9c9d0" stop-opacity="0"/></linearGradient>
<linearGradient id="s2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcdce1" stop-opacity="0"/><stop offset=".12" stop-color="#dcdce1" stop-opacity=".55"/><stop offset="1" stop-color="#f4f4f6" stop-opacity="0"/></linearGradient></defs>
<g fill="url(#s1)" transform="translate(0 350)"><path d="M160 0H340L540 800H360Z"/><path d="M400 0H580L780 800H600Z"/><path d="M640 0H820L1020 800H840Z"/></g>
<rect y="650" width="1080" height="900" fill="url(#s2)"/></svg>'''
s=s[:i]+scene+s[j:]
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('href="assets/story.css">','href="assets/story.css"><link rel="stylesheet" href="assets/story-light.css">')
r('wonder-car_logo_white_en_v01','wonder-car_logo_full-colour_en_v01')
r('wonder-car_suv_zone-none','wonder-car_suv_light-bg')
r('filter:brightness(1.12);','')
r('opacity=".42" filter="url(#f3)"','opacity=".2" filter="url(#f3)"')
r('opacity=".8" filter="url(#f1)"','opacity=".34" filter="url(#f1)"')
r('opacity=".95" filter="url(#f2)"','opacity=".6" filter="url(#f2)"')
open('wonder-car_year-end-story_all-packages-light_ar_v03.html','w').write(s)

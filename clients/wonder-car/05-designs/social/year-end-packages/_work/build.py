import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
RED=[(0,'#8E161A'),(.5,'#E2373D'),(1,'#8E161A')]
P={'thermal':('باقة','العازل الحراري',RED),
   'economy':('الباقة','الاقتصادية',RED),
   'silver':('الباقة','الفضية',[(0,'#7d8186'),(.5,'#f2f4f6'),(1,'#8b8f94')]),
   'gold':('الباقة','الذهبية',[(0,'#8a6526'),(.5,'#f0d596'),(1,'#9a7330')]),
   'diamond':('الباقة','الماسية',[(0,'#9fb4c4'),(.35,'#ffffff'),(.6,'#bcd6e6'),(1,'#ffffff')])}
CSS='''@font-face{font-family:Cairo;src:url("../../../../../../assets/fonts/cairo/Cairo[slnt,wght].ttf");font-weight:200 1000}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
.post{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Cairo;direction:rtl;color:#fff;
 background:radial-gradient(62% 30% at 50% 66%,#34343a 0%,#1b1b1f 45%,rgba(8,8,10,0) 100%),#070709}
.post>*{position:absolute}
.beams{left:0;top:0;width:1080px;height:1350px}
.floor{left:0;right:0;top:1010px;bottom:0;background:linear-gradient(180deg,rgba(7,7,9,0),rgba(26,26,30,.9) 35%,#0b0b0d 100%)}
.logo{left:72px;top:72px;width:250px}
.camp{right:72px;top:66px;font-weight:700;font-size:46px;line-height:1.7;white-space:nowrap}
.rule{left:72px;right:72px;top:176px;height:1px;background:rgba(255,255,255,.22)}
.kind{left:0;right:0;top:216px;text-align:center;font-weight:500;font-size:76px;line-height:1.5}
.name{left:0;right:0;top:300px;text-align:center;font-weight:900;font-size:158px;line-height:1.5;white-space:nowrap}
.long{font-size:142px;top:312px}
.tier{left:474px;top:560px;width:132px;height:26px}
.stage{left:10px;top:660px;width:1060px}'''
open(os.path.join(OUT,'assets/packages.css'),'w').write(CSS)
T=r'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Wonder Car</title>
<link rel="stylesheet" href="assets/packages.css"></head><body><div class="post">
<svg class="beams" viewBox="0 0 1080 1350"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BD2025" stop-opacity="0"/><stop offset=".5" stop-color="#BD2025" stop-opacity=".42"/><stop offset="1" stop-color="#BD2025" stop-opacity="0"/></linearGradient></defs>
<g fill="url(#b)"><path d="M250 470H400L560 1110H410Z"/><path d="M450 470H600L760 1110H610Z"/><path d="M650 470H800L960 1110H810Z"/></g></svg>
<div class="floor"></div>
<svg class="stage" viewBox="0 0 1672 1090"><defs>
<filter id="f1" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="20"/></filter><filter id="f2" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="6"/></filter><filter id="f3"><feGaussianBlur stdDeviation="2"/></filter>
<linearGradient id="gl" gradientUnits="userSpaceOnUse" x1="400" y1="791.6" x2="458" y2="621"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<linearGradient id="gr" gradientUnits="userSpaceOnUse" x1="1070" y1="852.7" x2="1049" y2="674"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="ml" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="url(#gl)"/></mask>
<mask id="mr" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="url(#gr)"/></mask>
<clipPath id="cl"><rect width="705" height="1090"/></clipPath><clipPath id="cr"><rect x="705" width="967" height="1090"/></clipPath></defs>
<g opacity=".42" filter="url(#f3)"><g clip-path="url(#cl)"><g transform="matrix(1 .678 0 -1 0 1312)"><image href="@CAR" width="1672" height="941" mask="url(#ml)"/></g></g>
<g clip-path="url(#cr)"><g transform="matrix(1 -.232 0 -1 0 1953.6)"><image href="@CAR" width="1672" height="941" mask="url(#mr)"/></g></g></g>
<polygon points="80,702 705,908 1475,818 845,604" opacity=".8" filter="url(#f1)"/>
<g opacity=".95" filter="url(#f2)"><ellipse cx="150" cy="690" rx="85" ry="10"/><ellipse cx="725" cy="890" rx="110" ry="13"/><ellipse cx="1435" cy="806" rx="100" ry="11"/></g>
<image href="@CAR" width="1672" height="941"/></svg>
<img class="logo" src="assets/wonder-car_logo_white_en_v01.svg" alt="Wonder Car">
<div class="camp">عروض نهاية العام</div><div class="rule"></div>
<div class="kind">@KIND</div><div class="name@L">@NAME</div>
<svg class="tier" viewBox="0 0 132 26"><defs><linearGradient id="t" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="132" y2="0">@STOPS</linearGradient></defs><g fill="url(#t)"><path d="M0 0H34L42 26H8Z"/><path d="M45 0H79L87 26H53Z"/><path d="M90 0H124L132 26H98Z"/></g></svg>
</div></body></html>'''
for n,(k,t,m) in P.items():
    st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in m)
    h=T.replace('@CAR',f'assets/wonder-car_suv_zone-{n}.png').replace('@KIND',k).replace('@NAME',t).replace('@L',' long' if n=='thermal' else '').replace('@STOPS',st)
    open(f'{OUT}/wonder-car_year-end-package_{n}_ar_v01.html','w').write(h)

"""Builds the four v03 posts (HTML). Car stage = shadow/reflection layer + car layer, same geometry."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
CAR = "assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png"
VB_W, VB_H = 1672, 1120
# ground contact points in the cutout's own pixels: rear-left, front-left, front-right tyres
RL, FL, FR = (115, 695), (705, 895), (1435, 810)
RR = (FL[0] + (RL[0] - FL[0]) + (FR[0] - FL[0]), RL[1] + (FR[1] - FL[1]))  # hidden rear-right


def stage(uid, left, top, width, shadow="#000", sh_op=0.75, refl_op=0.22, z_floor=2, z_car=5):
    s = width / VB_W
    h = VB_H * s
    pos = f"position:absolute;left:{left}px;top:{top}px;width:{width}px;height:{h:.1f}px;"
    poly = " ".join(f"{x},{y}" for x, y in [(RL[0]-40, RL[1]+8), (FL[0], FL[1]+14), (FR[0]+40, FR[1]+8), (RR[0], RR[1]-6)])
    floor = f"""
<svg style="{pos}z-index:{z_floor}" viewBox="0 0 {VB_W} {VB_H}" aria-hidden="true">
  <defs>
    <filter id="b22{uid}" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
    <filter id="b6{uid}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="6"/></filter>
    <filter id="b2{uid}"><feGaussianBlur stdDeviation="1.6"/></filter>
    <linearGradient id="gL{uid}" gradientUnits="userSpaceOnUse" x1="400" y1="791.6" x2="451.4" y2="640.1">
      <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <linearGradient id="gR{uid}" gradientUnits="userSpaceOnUse" x1="1070" y1="852.7" x2="1051.6" y2="693.8">
      <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <mask id="mL{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="url(#gL{uid})"/></mask>
    <mask id="mR{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="url(#gR{uid})"/></mask>
    <clipPath id="cL{uid}"><rect x="0" y="0" width="{FL[0]}" height="{VB_H}"/></clipPath>
    <clipPath id="cR{uid}"><rect x="{FL[0]}" y="0" width="{VB_W-FL[0]}" height="{VB_H}"/></clipPath>
  </defs>
  <g opacity="{refl_op}" filter="url(#b2{uid})">
    <g clip-path="url(#cL{uid})"><g transform="matrix(1 0.678 0 -1 0 1312)"><image href="{CAR}" width="1672" height="941" mask="url(#mL{uid})"/></g></g>
    <g clip-path="url(#cR{uid})"><g transform="matrix(1 -0.232 0 -1 0 1953.6)"><image href="{CAR}" width="1672" height="941" mask="url(#mR{uid})"/></g></g>
  </g>
  <polygon points="{poly}" fill="{shadow}" opacity="{sh_op*0.8}" filter="url(#b22{uid})"/>
  <g fill="{shadow}" opacity="{sh_op}" filter="url(#b6{uid})">
    <ellipse cx="{RL[0]}" cy="{RL[1]-2}" rx="62" ry="12" transform="rotate(19 {RL[0]} {RL[1]})"/>
    <ellipse cx="{FL[0]}" cy="{FL[1]-2}" rx="100" ry="16" transform="rotate(19 {FL[0]} {FL[1]})"/>
    <ellipse cx="{FR[0]}" cy="{FR[1]-2}" rx="80" ry="14" transform="rotate(-7 {FR[0]} {FR[1]})"/>
    <polygon points="{FL[0]-60},{FL[1]-10} {FR[0]+10},{FR[1]-12} {FR[0]},{FR[1]+6} {FL[0]-40},{FL[1]+8}"/>
  </g>
</svg>"""
    car = f"""<img src="{CAR}" alt="" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;height:{941*s:.1f}px;z-index:{z_car}">"""
    return floor, car


HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>wonder-car offer post — {name} v03</title>
<link rel="stylesheet" href="assets/offer.css">
<style>
{css}
</style>
</head>
<body>
<div class="post">
{body}
</div>
</body>
</html>
"""

RIYAL = '<span class="riyal">&#x20C1;</span><span class="num">18</span>'


def write(name, css, body):
    p = os.path.join(OUT, f"wonder-car_offer-post_{name}_ar_v03.html")
    open(p, "w").write(HEAD.format(name=name, css=css, body=body))


# 1. DARK DRAMATIC ---------------------------------------------------------
f, c = stage("d", left=-90, top=440, width=1150, sh_op=0.9, refl_op=0.30)
write("black-hero", """
  .post { background: #060607; color: #fff; }
  .glow { position:absolute; inset:0; background:
      radial-gradient(55% 30% at 45% 47%, rgba(189,32,37,.55) 0%, rgba(189,32,37,.16) 50%, rgba(189,32,37,0) 80%),
      radial-gradient(70% 16% at 50% 76%, rgba(70,70,78,.85) 0%, rgba(40,40,46,.45) 50%, rgba(6,6,7,0) 100%); }
  .bigbars { position:absolute; right:-40px; top:300px; height:700px; z-index:1; }
  .bigbars i { width:120px; height:700px; margin-left:34px; background: linear-gradient(180deg, #D3272D 0%, #BD2025 45%, rgba(126,18,22,0) 100%); }
  .floorline { position:absolute; left:0; right:0; top:1012px; height:2px; z-index:1; background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.10) 30%, rgba(255,255,255,.10) 70%, rgba(255,255,255,0)); }
  .logo { width: 236px; top: 70px; z-index: 6; }
  .head { position:absolute; top:52px; right:64px; text-align:right; z-index:6; }
  .head h1 { font-weight:900; font-size:96px; line-height:1.25; }
  .head h2 { font-weight:800; font-size:62px; line-height:1.3; color: var(--red); }
  .panel { position:absolute; left:64px; right:64px; bottom:84px; height:206px; border-radius:30px; overflow:hidden; display:flex; z-index:4;
           background: rgba(18,18,20,.92); border:2px solid rgba(255,255,255,.14); box-shadow: 0 30px 60px rgba(0,0,0,.6); }
  .pricebox { width:320px; background: linear-gradient(160deg, #D3272D 0%, var(--red) 50%, var(--red-deep) 100%); display:flex; flex-direction:column; align-items:center; justify-content:center; }
  .pricebox small { font-size:32px; font-weight:800; line-height:1.3; }
  .row { display:flex; direction:ltr; align-items:flex-end; gap:10px; }
  .pricebox .num { font-size:136px; line-height:.9; letter-spacing:-3px; }
  .pricebox .riyal { font-size:52px; margin-bottom:16px; }
  .info { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px; padding-top: 18px; }
  .info h3 { font-weight:900; font-size:44px; line-height:1.3; white-space:nowrap; }
  .info .sizes { font-weight:800; font-size:38px; line-height:1; padding:14px 38px 20px; border-radius:999px; border:3px solid var(--red); }
  .cta { position:absolute; bottom:26px; left:0; right:0; text-align:center; font-size:29px; color:rgba(255,255,255,.86); font-weight:600; line-height:1.4; z-index:6; }
""", f"""
  <div class="glow"></div>
  <div class="bars bigbars"><i></i><i></i><i></i></div>
  <div class="floorline"></div>
  {f}
  <img class="logo" src="assets/wonder-car_logo_white_en_v01.svg" alt="Wonder Car">
  <div class="head"><h1>عرض ما يتفوّت!</h1><h2>في وندر كار</h2></div>
  <div class="panel">
    <div class="pricebox"><small>السعر واحد وبس</small><div class="row">{RIYAL}</div></div>
    <div class="info"><h3>غسيل جميع أحجام السيارات</h3><div class="sizes">صغيرة - كبيرة - SUV</div></div>
  </div>
  {c}
  <div class="cta">لا تفوّت الفرصة وخلي سيارتك جاهزة لكل مشاويرك بأفضل مظهر</div>
""")

# 2. RED PRICE-LED ---------------------------------------------------------
f, c = stage("p", left=14, top=640, width=1040, shadow="#2a0204", sh_op=0.85, refl_op=0.22)
write("price", """
  .post { background: radial-gradient(110% 70% at 55% 38%, #D2272D 0%, var(--red) 40%, #8E161A 100%); color:#fff; }
  .bg-bars { left:-330px; top:-100px; height:1600px; opacity:.09; z-index:0; }
  .bg-bars i { width:170px; height:1600px; background:#000; margin-left:52px; }
  .floor { position:absolute; left:0; right:0; top:1000px; bottom:0; z-index:1; background: linear-gradient(180deg, rgba(60,4,6,0) 0%, rgba(60,4,6,.45) 40%, rgba(40,2,4,.75) 100%); }
  .logo-tab { position:absolute; top:0; left:64px; background:#fff; padding:46px 30px 30px; border-radius:0 0 26px 26px; box-shadow:0 12px 30px rgba(40,0,0,.25); z-index:6; }
  .logo-tab img { width:214px; display:block; }
  .head { position:absolute; top:58px; right:64px; text-align:right; z-index:6; }
  .head h1 { font-weight:900; font-size:86px; line-height:1.25; }
  .head h2 { font-weight:800; font-size:52px; line-height:1.3; color:#111; }
  .what { position:absolute; top:282px; left:0; right:0; text-align:center; font-weight:800; font-size:48px; line-height:1.4; z-index:3; }
  .price { position:absolute; top:330px; left:0; right:0; display:flex; justify-content:center; align-items:flex-end; direction:ltr; gap:6px; padding-right:120px; z-index:2; }
  .price .num { font-size:560px; line-height:.84; letter-spacing:-14px; text-shadow: 0 24px 60px rgba(60,0,0,.35); }
  .price .riyal { font-size:130px; margin-bottom:250px; }
  .bar { position:absolute; left:0; right:0; bottom:0; height:120px; background:#0B0B0C; z-index:6; display:flex; align-items:center; justify-content:center; gap:30px; }
  .bar .one { background: var(--red); font-weight:800; font-size:40px; line-height:1; padding:16px 40px 24px; border-radius:999px; white-space:nowrap; }
  .bar .sizes { font-weight:800; font-size:42px; line-height:1.4; white-space:nowrap; }
""", f"""
  <div class="bars bg-bars"><i></i><i></i><i></i></div>
  <div class="floor"></div>
  <div class="logo-tab"><img src="assets/wonder-car_logo_full-colour_en_v01.svg" alt="Wonder Car"></div>
  <div class="head"><h1>عرض ما يتفوّت!</h1><h2>في وندر كار</h2></div>
  <div class="what">غسيل جميع أحجام السيارات</div>
  <div class="price">{RIYAL}</div>
  {f}
  {c}
  <div class="bar"><span class="one">السعر واحد وبس</span><span class="sizes">صغيرة - كبيرة - SUV</span></div>
""")

# 3. HEADLINE-LED (shine) --------------------------------------------------
f, c = stage("s", left=-40, top=540, width=1100, sh_op=0.95, refl_op=0.34)
write("shine", """
  .post { background: #07070A; color:#fff; }
  .spot { position:absolute; inset:0; background:
      radial-gradient(55% 30% at 55% 64%, rgba(255,255,255,.13) 0%, rgba(255,255,255,0) 70%),
      radial-gradient(40% 22% at 80% 72%, rgba(189,32,37,.45) 0%, rgba(189,32,37,0) 75%); }
  .streaks { position:absolute; inset:0; z-index:1; }
  .softbox { position:absolute; left:-40px; right:-40px; top:700px; height:16px; z-index:1; border-radius:20px;
             background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.95) 25%, #fff 50%, rgba(255,255,255,.95) 75%, rgba(255,255,255,0));
             box-shadow: 0 0 40px 14px rgba(255,255,255,.35), 0 0 120px 40px rgba(255,255,255,.12); }
  .floor { position:absolute; left:0; right:0; top:708px; bottom:0; z-index:1; background: linear-gradient(180deg, rgba(40,40,46,.9) 0%, rgba(14,14,17,1) 45%, #07070A 100%); }
  .logo { width:220px; top:60px; z-index:6; }
  .head { position:absolute; top:140px; right:64px; left:64px; text-align:right; z-index:3; }
  .head h1 { font-weight:900; font-size:120px; line-height:1.3; }
  .head h1 .hl { color: var(--red); }
  .offer { position:absolute; left:64px; right:64px; bottom:56px; height:176px; display:flex; align-items:center; gap:34px; z-index:6; }
  .pill { flex:none; height:176px; padding:0 44px; border-radius:28px; background:linear-gradient(160deg,#D3272D,var(--red) 55%,var(--red-deep)); display:flex; flex-direction:column; align-items:center; justify-content:center; box-shadow:0 20px 40px rgba(0,0,0,.5); }
  .pill small { font-weight:800; font-size:30px; line-height:1.3; }
  .row { display:flex; direction:ltr; align-items:flex-end; gap:10px; }
  .pill .num { font-size:116px; line-height:.9; letter-spacing:-2px; }
  .pill .riyal { font-size:46px; margin-bottom:12px; }
  .txt { flex:1; text-align:right; }
  .txt h3 { font-weight:900; font-size:46px; line-height:1.4; white-space:nowrap; }
  .txt p { font-weight:700; font-size:40px; line-height:1.4; color:rgba(255,255,255,.80); white-space:nowrap; }
""", f"""
  <div class="spot"></div>
  <div class="floor"></div>
  <div class="softbox"></div>
  <svg class="streaks" viewBox="0 0 1080 1350" fill="none" stroke-linecap="round">
    <path d="M-20 1010 C 300 960, 700 930, 1100 840" stroke="rgba(255,255,255,.16)" stroke-width="2"/>
    <path d="M140 1350 L1100 900" stroke="rgba(189,32,37,.55)" stroke-width="3"/>
    <path d="M300 1350 L1100 975" stroke="rgba(189,32,37,.30)" stroke-width="2"/>
  </svg>
  {f}
  <img class="logo" src="assets/wonder-car_logo_white_en_v01.svg" alt="Wonder Car">
  <div class="head"><h1>سيارتك تستاهل<br>ترجع <span class="hl">تلمع</span><br>من جديد</h1></div>
  {c}
  <div class="offer">
    <div class="pill"><small>السعر واحد وبس</small><div class="row">{RIYAL}</div></div>
    <div class="txt"><h3>غسيل جميع أحجام السيارات</h3><p>صغيرة - كبيرة - SUV</p></div>
  </div>
""")

# 4. LIGHT -------------------------------------------------------------------
f, c = stage("l", left=-40, top=520, width=1100, shadow="#1a1a1e", sh_op=0.6, refl_op=0.16)
write("light", """
  .post { background: linear-gradient(180deg, #FFFFFF 0%, #F6F6F5 62%, #E9E9E8 100%); color: var(--ink); }
  .lines { position:absolute; inset:0; z-index:0; }
  .redbars { position:absolute; right:40px; top:620px; height:520px; z-index:1; }
  .redbars i { width:118px; height:520px; margin-left:30px; background: linear-gradient(180deg, #D3272D, var(--red) 60%, rgba(189,32,37,.0)); }
  .logo { width:250px; top:66px; z-index:6; }
  .head { position:absolute; top:46px; right:64px; text-align:right; z-index:6; }
  .head h1 { font-weight:900; font-size:90px; line-height:1.25; color:#0B0B0C; }
  .head h2 { font-weight:800; font-size:58px; line-height:1.3; color: var(--red); }
  .head p { font-weight:700; font-size:36px; line-height:1.6; color:#4A4D50; }
  .card { position:absolute; left:64px; right:64px; top:360px; height:196px; background:#fff; border-radius:30px; display:flex; overflow:hidden; z-index:3; box-shadow:0 24px 50px rgba(20,20,25,.14), 0 0 0 2px #E6E6E6; }
  .pricebox { width:310px; background:linear-gradient(160deg,#D3272D,var(--red) 55%,var(--red-deep)); color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; }
  .pricebox small { font-weight:800; font-size:32px; line-height:1.3; }
  .row { display:flex; direction:ltr; align-items:flex-end; gap:10px; }
  .pricebox .num { font-size:126px; line-height:.9; letter-spacing:-2px; }
  .pricebox .riyal { font-size:50px; margin-bottom:14px; }
  .info { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px; }
  .info h3 { font-weight:900; font-size:44px; line-height:1.3; white-space:nowrap; color:#0B0B0C; }
  .info .sizes { font-weight:800; font-size:36px; line-height:1; padding:14px 40px 20px; border-radius:999px; background:#0B0B0C; color:#fff; }
  .cta { position:absolute; left:50%; transform:translateX(-50%); bottom:46px; z-index:6; background:#0B0B0C; color:#fff; font-size:32px; line-height:1.5; padding:14px 44px 20px; border-radius:999px; box-shadow:0 16px 30px rgba(0,0,0,.22); }
""", f"""
  <svg class="lines" viewBox="0 0 1080 1350" fill="none" stroke="#E2E2E2" stroke-width="2">
    <path d="M-40 380 L380 -40 M700 -40 L1120 380 M-40 1000 L560 400"/>
  </svg>
  <div class="bars redbars"><i></i><i></i><i></i></div>
  {f}
  <img class="logo" src="assets/wonder-car_logo_full-colour_en_v01.svg" alt="Wonder Car">
  <div class="head"><h1>عرض ما يتفوّت!</h1><h2>في وندر كار</h2><p>سيارتك تستاهل ترجع تلمع من جديد</p></div>
  <div class="card">
    <div class="pricebox"><small>السعر واحد وبس</small><div class="row">{RIYAL}</div></div>
    <div class="info"><h3>غسيل جميع أحجام السيارات</h3><div class="sizes">صغيرة - كبيرة - SUV</div></div>
  </div>
  {c}
  <div class="cta">لا تفوّت الفرصة وخلي سيارتك جاهزة لكل مشاويرك بأفضل مظهر</div>
""")
print("ok")

#!/bin/bash
# build -> PDF -> Arabic check + previews -> contact sheet
set -e
P=/home/user/arwa/clients/labih-fast-logistics/06-profiles
N=labih-fast-logistics_company-profile_screen_ar-en_v01
python3 $P/_work/build_profile_v01.py
node /home/user/arwa/scripts/html2pdf.cjs $P/$N.html $P/$N.pdf --size 297x210mm
python3 /home/user/arwa/scripts/check_arabic_pdf.py $P/$N.pdf --png $P/_work/preview_v01 --expect "لبيه" --dpi ${DPI:-110}
python3 - <<PY
from PIL import Image; import glob
fs=sorted(glob.glob('$P/_work/preview_v01/${N}_p*.png')); ims=[Image.open(f) for f in fs]
w,h=ims[0].size; s=0.36; tw,th=int(w*s),int(h*s); cols=4; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*(tw+16)+16,rows*(th+16)+16),(200,204,210))
for k,im in enumerate(ims): S.paste(im.resize((tw,th),Image.LANCZOS),(16+(k%cols)*(tw+16),16+(k//cols)*(th+16)))
S.save('$P/_work/contact-sheet_v01.png'); print('sheet',len(ims))
PY

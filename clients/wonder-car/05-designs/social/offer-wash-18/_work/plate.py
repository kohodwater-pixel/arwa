from PIL import Image, ImageDraw, ImageFilter
import numpy as np
src=Image.open('../../../_originals/photo_black-car_client_2026-12-19.jpg').convert('RGB')
S=4  # supersample
PW,PH=1300,300
plate=Image.new('RGBA',(PW,PH),(0,0,0,0))
d=ImageDraw.Draw(plate)
d.rounded_rectangle((0,0,PW-1,PH-1),radius=34,fill=(150,152,150,255))
d.rounded_rectangle((10,10,PW-11,PH-11),radius=28,fill=(222,223,220,255))
logo=Image.open('_work/logo_1200.png')
lw=860; lh=int(logo.height*lw/logo.width)
logo=logo.resize((lw,lh),Image.LANCZOS)
plate.alpha_composite(logo,((PW-lw)//2,(PH-lh)//2))
# target quad (slightly larger than the real plate)
dst=[(52,769),(380,730),(389,809),(61,853)]  # TL TR BR BL
srcq=[(0,0),(PW,0),(PW,PH),(0,PH)]
def coeffs(pa,pb):
    A=[];B=[]
    for (x,y),(X,Y) in zip(pa,pb):
        A.append([X,Y,1,0,0,0,-x*X,-x*Y]);A.append([0,0,0,X,Y,1,-y*X,-y*Y]);B+= [x,y]
    return np.linalg.solve(np.array(A,float),np.array(B,float)).tolist()
# map output coords (dst) -> input (plate)
big=(src.width*S,src.height*S)
c=coeffs(srcq,[(x*S,y*S) for x,y in dst])
warped=plate.transform(big,Image.PERSPECTIVE,c,Image.BICUBIC).resize(src.size,Image.LANCZOS)
# gentle shading to sit in the photo's light (darker toward the bottom/left)
out=src.convert('RGBA')
sh=Image.new('L',src.size,0)
w=warped.split()[3]
arr=np.array(warped).astype(float)
ys=np.arange(src.height)[:,None]; xs=np.arange(src.width)[None,:]
f=np.clip(1-0.12*((ys-730)/120)-0.06*((380-xs)/330),0.8,1.0)
arr[...,:3]*=f[...,None]
warped=Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA')
warped=warped.filter(ImageFilter.GaussianBlur(0.4))
out.alpha_composite(warped)
out.convert('RGB').save('assets/wonder-car_photo_black-car_plate-covered.jpg',quality=95)
out.crop((0,680,460,900)).resize((920,440)).save('_work/plate_check.png')

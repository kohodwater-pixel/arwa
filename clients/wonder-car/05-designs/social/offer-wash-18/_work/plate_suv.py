from PIL import Image, ImageDraw, ImageFilter
import numpy as np
car=Image.open('assets/wonder-car_photo_black-suv_cutout.png')
PW,PH=1400,400
plate=Image.new('RGBA',(PW,PH),(0,0,0,0)); d=ImageDraw.Draw(plate)
d.rounded_rectangle((0,0,PW-1,PH-1),radius=40,fill=(120,122,124,255))
d.rounded_rectangle((12,12,PW-13,PH-13),radius=32,fill=(236,237,236,255))
logo=Image.open('_work/logo_1200.png'); lw=1000; lh=int(logo.height*lw/logo.width)
plate.alpha_composite(logo.resize((lw,lh),Image.LANCZOS),((PW-lw)//2,(PH-lh)//2))
dst=[(1290,580.5),(1518,568.5),(1518,636.5),(1290,648)]
srcq=[(0,0),(PW,0),(PW,PH),(0,PH)]
def coeffs(pa,pb):
    A=[];B=[]
    for (x,y),(X,Y) in zip(pa,pb):
        A.append([X,Y,1,0,0,0,-x*X,-x*Y]);A.append([0,0,0,X,Y,1,-y*X,-y*Y]);B+=[x,y]
    return np.linalg.solve(np.array(A,float),np.array(B,float)).tolist()
S=4
c=coeffs(srcq,[(x*S,y*S) for x,y in dst])
w=plate.transform((car.width*S,car.height*S),Image.PERSPECTIVE,c,Image.BICUBIC).resize(car.size,Image.LANCZOS)
arr=np.array(w).astype(float); xs=np.arange(car.width)[None,:]
f=np.clip(0.98-0.10*((xs-1290)/228),0.85,1); arr[...,:3]*=f[...,None]
w=Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA')
out=car.copy(); out.alpha_composite(w)
out.save('assets/wonder-car_photo_black-suv_cutout_logo-plate.png')
bg=Image.new('RGBA',car.size,(255,255,255,255)); bg.alpha_composite(out); bg.crop((1200,500,1650,720)).resize((900,440)).convert('RGB').save('_work/plate_suv_check.png')

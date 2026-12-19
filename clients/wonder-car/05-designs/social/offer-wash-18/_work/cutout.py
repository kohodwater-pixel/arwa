import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
src='../../../_originals/photo_black-suv_client_2026-12-19.png'
I=np.array(Image.open(src).convert('RGB')).astype(np.float32)
H,W,_=I.shape
L=I.mean(2); sat=I.max(2)-I.min(2)
cand=(L>105)&(L<215)&(sat<22)
cand=ndi.binary_opening(cand,np.ones((3,3)))
lab,n=ndi.label(cand)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(border))
# checker transition lines between squares are mid-grey too; they are included in cand range
car=~bg
car=ndi.binary_fill_holes(car)
# keep largest component
lab2,n2=ndi.label(car); sizes=ndi.sum(car,lab2,range(1,n2+1)); car=lab2==(1+np.argmax(sizes))
# remove small bg islands inside car region too
bg=~car
# alpha in a band around the edge
dist_in=ndi.distance_transform_edt(car); dist_out=ndi.distance_transform_edt(bg)
band=(dist_in<=2.5)|(dist_out<=1.5)
# local background estimate: nearest bg pixel value well outside the edge
deep_bg=dist_out>=2
idx=ndi.distance_transform_edt(~deep_bg,return_distances=False,return_indices=True)
B=I[idx[0],idx[1]]
deep_car=dist_in>=3
idc=ndi.distance_transform_edt(~deep_car,return_distances=False,return_indices=True)
C=I[idc[0],idc[1]]
Lb=B.mean(2); Lc=np.minimum(C.mean(2),Lb-25)
a=np.clip((Lb-L)/np.maximum(Lb-Lc,1),0,1)
alpha=np.where(car,1.0,0.0)
alpha=np.where(band,a,alpha)
alpha=np.where(dist_in>2.5,1.0,alpha)
alpha=np.where(dist_out>1.5,0.0,alpha)
# light feather
alpha=cv2.GaussianBlur(alpha.astype(np.float32),(0,0),0.6)
alpha=np.where(dist_in>3,1.0,alpha); alpha=np.where(dist_out>2.5,0,alpha)
# decontaminate edge colour: remove the background contribution
A=np.clip(alpha,1e-3,1)[...,None]
F=(I-(1-A)*B)/A
F=np.where(band[...,None],np.clip(np.minimum(F,C+40),0,255),I)
out=np.dstack([F,alpha*255]).clip(0,255).astype(np.uint8)
Image.fromarray(out,'RGBA').save('assets/wonder-car_photo_black-suv_cutout.png')
print('car px',car.sum(),'components bg',len(border))
# previews on red, white, black
for name,col in [('white',(255,255,255)),('red',(189,32,37)),('black',(8,8,9))]:
    bgim=Image.new('RGBA',(W,H),col+(255,)); bgim.alpha_composite(Image.fromarray(out,'RGBA')); bgim.convert('RGB').save(f'_work/cut_{name}.png')

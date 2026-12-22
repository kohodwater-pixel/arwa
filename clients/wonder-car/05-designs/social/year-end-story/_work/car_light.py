# light-background car: the photo's red rim light at the outline is turned to neutral black; tail lamp kept
import os,numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as D,gaussian_filter as G
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets'))
a=np.array(Image.open('wonder-car_suv_zone-none.png').convert('RGBA')).astype(float)
d=D(np.pad(a[...,3]>200,1))[1:-1,1:-1]
w=np.clip((34-d)/12,0,1); h,wd=d.shape; y,x=np.mgrid[:h,:wd]
w[(x<115)&(y>195)&(y<300)]=0; w[y>640]=0
red=np.clip((a[...,0]-np.maximum(a[...,1],a[...,2])-4)/10,0,1)
w=G(w,1)*red
n=np.minimum(a[...,1],a[...,2])*.75
for c in range(3): a[...,c]=a[...,c]*(1-w)+n*w
Image.fromarray(a.clip(0,255).astype('uint8')).save('wonder-car_suv_light-bg.png')

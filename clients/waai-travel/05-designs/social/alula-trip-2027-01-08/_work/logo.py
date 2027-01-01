import numpy as np
from PIL import Image
from scipy.ndimage import minimum_filter,binary_dilation
im=np.asarray(Image.open('_originals/logo_waai-travel_screenshot_client_2027-01-01.png').convert('RGB')).astype(float)[985:1810]
m=im.min(2); m[m>246]=255
loc=minimum_filter(m,9); a=np.where(loc<200,(255-m)/np.maximum(255-loc,1),0).clip(0,1)
a[(a>.93)|(m<135)]=1; a[a<.03]=0
core=binary_dilation(a>.6,iterations=3); a[~core]=0
c=np.where(a[...,None]>0,(im-(1-a[...,None])*255)/np.maximum(a[...,None],.03),0).clip(0,255)
ys,xs=np.where(a>0);p=4
o=np.dstack([c,a*255]).round().astype('uint8')[ys.min()-p:ys.max()+p+1,xs.min()-p:xs.max()+p+1]
Image.fromarray(o).save('04-identity/02-logo/waai-travel_logo_full-colour_en_v01.png')
w=Image.new('RGB',(o.shape[1],o.shape[0]),'white');i=Image.fromarray(o);w.paste(i,(0,0),i)
d=np.abs(np.asarray(w).astype(float)-im[ys.min()-p:ys.max()+p+1,xs.min()-p:xs.max()+p+1]);print(o.shape,'maxdiff',d.max(),'mean',d.mean())
q=c[a==1].astype(int);r=q[q[:,0]-q[:,1]>70]
print('red pct',[np.percentile(r,k,axis=0) for k in(5,50,95)],'grey',np.median(q[q[:,0]-q[:,1]<20],axis=0))

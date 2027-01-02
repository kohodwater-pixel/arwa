"""Camera from vanishing points of the site photo (1512x2016). Axes: X right along facade, Y down, Z into the wall. Slab face = plane Z=0."""
import numpy as np
C=np.array([756,1008.])
H=[((0,232),(1255,85)),((250,540),(1130,478)),((275,735),(1130,700)),((247,858),(1130,838)),((180,1660),(1070,1758))]
V=[((340,920),(190,1650)),((1075,910),(1080,1750)),((1257,85),(1275,460))]
def vp(L):
    A=[]
    for a,b in L:
        l=np.cross([a[0]-C[0],a[1]-C[1],1000],[b[0]-C[0],b[1]-C[1],1000]); A.append(l/np.hypot(*l[:2])*np.hypot(a[0]-b[0],a[1]-b[1]))
    v=np.linalg.svd(np.array(A))[2][-1]; return v[:2]/v[2]*1000
vh,vv=vp(H),vp(V); f=np.sqrt(max(-(vh@vv),1))
X=np.r_[vh,f];X/=np.linalg.norm(X);X*=np.sign(X[0])
Y=np.r_[vv,f];Y-=X*(X@Y);Y/=np.linalg.norm(Y);Y*=np.sign(Y[1]); Z=np.cross(X,Y); R=np.c_[X,Y,Z]
def ray(p): return np.r_[np.asarray(p,float)-C,f]
def hit(p,d):  # point on plane Z=d (facade coords, camera at origin)
    w=R.T@ray(p); return w*(d/w[2])
def proj(P):
    c=np.asarray(P,float)@R.T; return np.c_[f*c[:,0]/c[:,2]+C[0],f*c[:,1]/c[:,2]+C[1]]
# unit: slab face at Z=1. Overhang from slab-corner -> wall-corner of the soffit

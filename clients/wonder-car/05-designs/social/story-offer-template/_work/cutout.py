"""Clean SUV silhouette + hand-drawn package zones (coordinates = source photo pixels)."""
import numpy as np, cv2, os
from scipy import ndimage as ndi
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
S='/tmp/claude-0/s/354474810129/scratchpad/'
I=np.array(Image.open('../../../_originals/photo_black-suv_client_2026-12-19.png').convert('RGB')).astype(np.float32)
old=np.array(Image.open('../offer-wash-18/assets/wonder-car_photo_black-suv_cutout_logo-plate.png')).astype(np.float32)
I[560:656,1280:1526]=old[560:656,1280:1526,:3]          # logo plate from the approved cutout
H,W=I.shape[:2]; K=4
def poly(*ps):
    m=np.zeros((H*K,W*K),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.round((np.array(p,float)+.5)*K).astype(np.int32)],255)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def line(p,w):
    p=np.array(p,float); t=np.arange(len(p)); u=np.linspace(0,len(p)-1,200)
    p=np.c_[ndi.gaussian_filter1d(np.interp(u,t,p[:,0]),9,mode='nearest'),ndi.gaussian_filter1d(np.interp(u,t,p[:,1]),9,mode='nearest')]
    m=np.zeros((H*K,W*K),np.uint8)
    cv2.polylines(m,[np.round((np.array(p,float)+.5)*K).astype(np.int32)],False,255,int(w*K),cv2.LINE_AA)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
TAIL=[(56,273),(59,252),(65,233),(75,219),(86,213),(82,232),(70,252)]
LAMPR=[(1552,402),(1575,381),(1591,361),(1600,370),(1608,382),(1611,398),(1611,414),(1613,425),(1598,437),(1572,447),(1563,432),(1556,415)]
ROOF=[(395,44),(440,37),(480,32),(520,29),(560,28),(600,28),(650,29),(700,32),(750,37),(800,42),(850,47.5),(900,53.5),(940,62),(985,79),(1165,219),(620,214),(380,100)]
BONNET=[(622,216),(1165,219),(1215,229),(1250,238),(1300,246),(1350,254),(1400,266),(1450,281),(1500,302),(1550,327),(1588,355),(1550,400),(1300,400),(900,340)]
MIRR0=[(1168,183),(1175,178),(1195,181),(1232,193),(1242,209),(1247,221),(1245,232),(1225,233),(1200,218)]
# --- silhouette
L=I.mean(2); sat=I.max(2)-I.min(2)
bg=(L>104)&(sat<24); lab,_=ndi.label(bg); ids=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); bg=np.isin(lab,ids[ids>0])
car=~bg | ((np.maximum.reduce([poly(q) for q in (TAIL,LAMPR,ROOF,BONNET,MIRR0)]) + poly([(1590,500),(1640,480),(1649,476),(1651,505),(1650,530),(1600,530)]))>.5)
cut=poly([(520,0),(520,28),(600,27),(700,31),(750,36),(800,41),(850,46.5),(900,52.5),(930,58),(930,0)],[(1593,361),(1601,369),(1607,382),(1609,398),(1609,412),(1612,424),(1660,424),(1660,340),(1593,340)])>.5
car=ndi.binary_fill_holes(car); car&=~cut; car=ndi.binary_opening(car,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)).astype(bool))
lab,_=ndi.label(car); car=lab==1+np.argmax(ndi.sum(car,lab,range(1,lab.max()+1)))
# smooth the upper contour column by column (roof, bonnet), leaving mirror and lamps alone
top=np.where(car.any(0),car.argmax(0),H).astype(float)
for a,b in [(100,1160),(1256,1588)]:
    seg=ndi.median_filter(top[a:b],15,mode='nearest'); seg=ndi.gaussian_filter1d(seg,5,mode='nearest')
    yy=np.arange(H)[:,None]; up=yy<top[a:b]+40
    car[:,a:b]=np.where(up,yy>=np.round(seg)[None,:],car[:,a:b])
big=cv2.resize(car.astype(np.float32),(W*K,H*K),interpolation=cv2.INTER_LINEAR)
big=cv2.GaussianBlur(big,(0,0),2.0*K)>.5
big=ndi.distance_transform_edt(big)>1.3*K               # smooth, then inset past the fringe
A=cv2.resize(big.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
din=ndi.distance_transform_edt(A>.5)
ix=ndi.distance_transform_edt(din<3,return_distances=False,return_indices=True)
C=np.where((din<3)[...,None],I[ix[0],ix[1]],I)
C=np.where((din<3)[...,None],cv2.GaussianBlur(C,(0,0),1),C)
# --- zones
REARQ=[(192,168),(194,158),(200,148),(225,127),(254,110),(251,118),(210,193),(202,188),(194,178)]
STRIP=[(262,104),(281,95),(262,146),(241,201),(217,196)]
RDOOR=[(286,94),(320,80),(355,69),(384,63),(370,95),(357,130),(347,175),(341,215),(290,208),(246,201),(262,150)]
FDOOR=[(410,62),(440,61),(465,62),(480,68),(497,88),(510,115),(524,152),(518,175),(513,200),(511,217),(500,222),(380,221),(367,218),(376,165),(390,110)]
WIND=[(546,61),(650,55),(750,56),(850,65),(930,74),(985,81),(1000,89),(1050,118),(1100,152),(1130,178),(1160,210),(1165,219),(1000,216),(850,215),(700,214),(620,214),(608,210),(592,200),(575,160),(560,110)]
MIRL=[(379,207),(383,198),(390,188),(400,176),(425,167),(455,161),(468,161),(480,166),(497,180),(499,212),(505,222),(500,236),(430,235),(405,231),(388,222)]
MIRR=[(1168,183),(1175,178),(1195,181),(1232,193),(1242,209),(1249,225),(1247,234),(1225,233),(1212,228),(1200,218),(1190,206),(1170,191)]
HAND=[[(158,266),(163,261),(180,263),(195,268),(196,274),(192,276),(162,274)],[(314,291),(318,285),(340,289),(357,294),(359,300),(352,302),(316,298)]]
LAMPL=[(782,370),(805,358),(822,355),(900,366),(960,378),(1040,390),(1140,401),(1148,408),(1145,418),(1122,452),(1100,461),(1000,456),(900,446),(870,436),(850,421),(820,397)]
E1=[(200,202),(190,213),(177,222),(170,235),(157,248),(150,268),(142,285),(136,315),(138,343)]
E2=[(336,217),(330,228),(317,244),(312,262),(303,285),(300,310),(298,350),(300,375),(305,410),(305,440),(300,475),(296,495),(301,530),(306,556)]
E3=[(557,262),(548,275),(538,290),(525,325),(519,360),(517,400),(518,440),(520,490),(515,525),(517,560),(523,618)]
HOODL=[(618,225),(622,237),(640,244),(680,255),(730,268),(780,283),(830,303),(870,322),(900,340),(922,355)]
HOOD=[(622,216)]+HOODL+[(960,362),(1040,377),(1100,388),(1160,399),(1180,384),(1200,372),(1215,369),(1300,369),(1340,375),(1375,383),(1388,398),(1406,398),(1415,383),(1440,374),(1500,369),(1515,371),(1535,385),(1551,400),(1575,380),(1591,360),(1600,340),(1540,290),(1400,230),(1262,215),(1250,234),(1225,233),(1200,232),(1180,232),(1140,224),(1060,220),(900,217)]
LIPL=[(735,430),(700,410),(655,403),(625,410),(605,425),(585,450),(572,480),(563,515),(559,560),(554,600),(552,632)]
WING=[(592,201),(608,212),(622,216)]+HOODL+[(860,347),(830,346),(815,349),(782,370),(750,390),(741,413)]+LIPL+[(523,620)]+E3[::-1]+[(588,264),(576,236),(566,216)]
BUMP=[(750,390),(782,370),(820,399),(850,425),(870,440),(900,449),(1000,459),(1100,464),(1125,453),(1148,414),(1168,400),(1152,430),(1144,465),(1165,492),(1200,532),(1230,556),(1250,559),(1350,557),(1372,553),(1386,535),(1390,517),(1400,517),(1410,537),(1425,551),(1500,546),(1525,536),(1545,490),(1557,455),(1559,430),(1564,449),(1572,454),(1600,440),(1613,424),(1670,470),(1670,740),(1610,735),(1590,729),(1560,738),(1500,748),(1300,765),(1150,778),(1100,786),(1000,794),(930,794),(908,789),(880,783),(857,766),(850,745),(850,700),(838,640),(830,600),(822,562),(812,540),(800,515),(785,490),(765,460),(735,430),(741,413)]
INTAKES=[[(908,545),(925,533),(945,533),(1085,540),(1112,556),(1100,562),(1050,589),(1066,640),(1083,692),(1070,722),(932,720),(905,703)],[(1156,612),(1165,592),(1200,574),(1585,555),(1599,568),(1599,684),(1575,712),(1240,747),(1190,728),(1158,703)],[(1602,565),(1637,535),(1660,530),(1660,650),(1602,682)]]
REAR=[(190,524),(188,490),(180,445),(170,410),(155,378),(135,357),(110,350),(90,356),(74,375),(63,405),(57,440),(57,480),(60,530),(20,530),(20,0),(1040,0),(1300,150),(1260,234),(1180,232),(1165,219),(622,215),(592,201),(566,216),(576,236),(588,264)]+E3+[(420,593),(300,555)]
glass=np.maximum.reduce([poly(p) for p in (REARQ,STRIP,RDOOR,FDOOR,WIND)])
mir=poly(MIRL,MIRR); mirL=poly(MIRL); glass*=1-mirL
hand=poly(*HAND); lamps=poly(LAMPL,LAMPR); tail=poly(TAIL)
edges=np.maximum.reduce([line(e,3.6) for e in (E1,E2,E3)])
emb=np.zeros((H*K,W*K),np.uint8); cv2.ellipse(emb,(int(1368.5*K),int(350.5*K)),(28*K,16*K),20,0,360,255,-1); emb=cv2.resize(emb,(W,H),interpolation=cv2.INTER_AREA)/255.
hood=poly(HOOD)*(1-emb)*(1-mir); wing=poly(WING); bump=poly(BUMP)*(1-poly(*INTAKES))*(1-lamps)
front=poly([(690,440),(690,366),(722,320),(764,279),(860,272),(1000,266),(1200,259),(1340,256),(1430,250),(1700,200),(1700,900),(690,900)])
rear=poly(REAR)*(1-tail)*(1-glass)
mx=lambda *a: np.maximum.reduce(a)
Z={'thermal':(mx(glass,lamps,tail),0*A),
   'economy':(mx(glass,lamps),mx(mir,hand,edges)),
   'silver':(glass,mx(np.minimum(mx(hood,wing),front),bump,mir,hand)),
   'gold':(0*A,mx(hood,wing,bump,mir,hand)),
   'diamond':(glass,mx(hood,wing,bump,mir,rear))}
def ramp(v,cols):
    xs=[c[0] for c in cols]; return np.dstack([np.interp(v,xs,[c[1][i] for c in cols]) for i in range(3)])
RED=[(0,(26,2,4)),(.13,(70,8,11)),(.25,(150,20,25)),(.38,(196,32,38)),(.55,(224,58,62)),(.75,(248,150,150)),(1,(255,245,245))]
Lc=C.mean(2)/255; v=Lc**.5
paint=ramp(np.clip(v*1.02+.01,0,1),RED)
gl=ramp(np.clip(v*.8+.10,0,1),RED)
edgecol=np.array([214,36,42],np.float32)
ys=np.arange(H)[:,None]
# quiet red rim light along the upper contour, inside the car only
sh=np.roll(A,7,0); rim=cv2.GaussianBlur(np.clip(A-sh,0,1),(0,0),2.2)*A
for n,(g,p) in Z.items():
    g=g*A; p=p*A*(1-g)
    base=C*1.12+3                                          # slight lift so the black body reads on black
    o=base*(1-g-p)[...,None]+gl*g[...,None]+paint*p[...,None]
    if n=='economy': e=(edges*A*.85*(1-mir))[...,None]; o=o*(1-e)+edgecol*e
    m=np.clip(g+p,0,1); bloom=cv2.GaussianBlur(m,(0,0),14)*(1-m)*A
    o+=bloom[...,None]*np.array([70,8,10])+ (rim*(1-m))[...,None]*np.array([95,14,18])
    out=np.dstack([o,A*255]).clip(0,255).astype(np.uint8)
    Image.fromarray(out,'RGBA').save(f'assets/wonder-car_suv_zone-{n}.png')
    B=np.full((H,W,3),(120,120,125),np.float32); a=A[...,None]
    Image.fromarray((o*a+B*(1-a)).clip(0,255).astype(np.uint8)).save(f'_work/zone_{n}.png')
Image.fromarray(np.dstack([C,A*255]).clip(0,255).astype(np.uint8),'RGBA').save('assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png')

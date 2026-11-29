import sys, os, numpy as np, cv2
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)
SRC=os.path.join(os.path.dirname(os.path.dirname(OUT)),'_originals','dar-alulfa_offers-story_original_ar.jpg')
STEM='dar-alulfa_offers-story_no-logo-no-prices-'
o=Image.open(SRC).convert('RGB'); O=np.asarray(o).astype(int)
KEEP={'80':[(376,500,400,545),(444,500,505,548)],'130':[(360,885,391,932),(449,885,512,934)],'200':[(368,1188,400,1236),(463,1188,528,1238)]}
for tag in sys.argv[1:]:
    e=Image.open(os.path.join(OUT,f'{STEM}{tag}-1x_ar_v02.png')).convert('RGB'); E=np.asarray(e).astype(int)
    mask=np.load(os.path.join(HERE,f'mask_v02_{tag}.npy')); d=np.abs(E-O).max(2)
    print(f'== {tag} v02: changed px {int((d>0).sum())}; max diff outside masks {int(d[~mask].max())}; changed px outside masks {int(((d>0)&~mask).sum())}')
    n2,lab2,_,_=cv2.connectedComponentsWithStats(cv2.dilate((d>0).astype(np.uint8),np.ones((13,13),np.uint8)),8)
    for i in range(1,n2):
        ys,xs=np.nonzero((lab2==i)&(d>0)); print(f'   changed region: x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()} ({len(xs)} px)')
    print('   riyal/word boxes max diff:',max(int(d[y0:y1,x0:x1].max()) for b in KEEP.values() for (x0,y0,x1,y1) in b))
    dm=(0.75*255+0.25*np.asarray(o.convert('L').convert('RGB'))).astype(np.uint8); dm[d>0]=(255,0,0); Image.fromarray(dm).save(os.path.join(HERE,f'v02_diffmap_{tag}.png'))
    box=(236,84,566,276); s=3
    im=Image.new('RGB',(330*s,192*s*2+6),(255,0,0)); im.paste(o.crop(box).resize((330*s,192*s),Image.BICUBIC),(0,0)); im.paste(e.crop(box).resize((330*s,192*s),Image.BICUBIC),(0,192*s+6)); im.save(os.path.join(HERE,f'v02_ba300_{tag}_logo.png'))
    # 10x contrast stretch around the panel colour
    c=E[84:290,236:640].astype(float); st=np.clip((c-np.array([222,214,203]))*10+128,0,255).astype(np.uint8)
    Image.fromarray(st).resize((404*3,206*3),Image.NEAREST).save(os.path.join(HERE,f'v02_x10contrast_{tag}_logo.png'))
    bt=(400,70,470,135); im=Image.new('RGB',(70*8*2+6,65*8),(255,0,0)); im.paste(o.crop(bt).resize((560,520),Image.NEAREST),(0,0)); im.paste(e.crop(bt).resize((560,520),Image.NEAREST),(566,0)); im.save(os.path.join(HERE,f'v02_topray800_{tag}.png'))
    up=e.resize((e.width*2,e.height*2),Image.LANCZOS)
    up.save(os.path.join(OUT,f'{STEM}{tag}_ar_v02.png'),optimize=True); up.save(os.path.join(OUT,f'{STEM}{tag}_ar_v02.jpg'),quality=95,subsampling=0,optimize=True)
    for ext in ('png','jpg'):
        p=os.path.join(OUT,f'{STEM}{tag}_ar_v02.{ext}'); print('  ',os.path.basename(p),Image.open(p).size,os.path.getsize(p),'bytes')
    up.crop((472,168,1132,552)).save(os.path.join(HERE,f'v02_2x_logo-area_{tag}.png'))

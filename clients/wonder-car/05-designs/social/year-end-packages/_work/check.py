from PIL import Image
N=['thermal','economy','silver','gold','diamond']
s=Image.new('RGB',(5*1080+160,1350),'#777')
for i,n in enumerate(N): s.paste(Image.open(f'wonder-car_year-end-package_{n}_ar_v01.png'),(i*1120,0))
s.resize((2000,486)).save('_work/contact_sheet.png')
c=Image.open('assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png');b=Image.new('RGBA',c.size,(255,0,255,255));b.alpha_composite(c)
W=Image.new('RGB',(1800,1400))
for i,(x) in enumerate([(380,10,1000,130),(1450,330,1672,560),(1150,160,1600,370),(30,130,330,330)]):
    q=b.crop(x);k=min(890/q.width,690/q.height);W.paste(q.resize((int(q.width*k),int(q.height*k)),0).convert('RGB'),(i%2*900,i//2*700))
W.save('_work/edge_check.png')

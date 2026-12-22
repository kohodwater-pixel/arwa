from PIL import Image
S=Image.new('RGB',(2240,980),'#777')
for i,n in enumerate(['all-packages','elite-start','elite-front','elite-full']):
    f=f'wonder-car_year-end-story_{n}_ar_v03'
    a=Image.open(f+'.png').convert('RGB');print(n,a.size,Image.open(f+'@2x.png').size);S.paste(a.resize((540,960)),(i*560+10,10))
S.save('_work/contact-sheet_v03.png')

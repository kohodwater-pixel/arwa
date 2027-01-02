from camera import *
print('vh',vh,'vv',vv,'f',f); print(R)
a=hit((1275,462),1)
w=R.T@ray((1245,685)); print('D by X',a[0]/w[0]*w[2]-1,'by Y',a[1]/w[1]*w[2]-1)
for D in(.1,.15,.2,.25):
    sw=hit((1075,910),1+D)-hit((340,920),1+D); sh=hit((1080,1750),1+D)-hit((1075,910),1+D)
    zone=hit((1130,390),1)-hit((260,465),1); ht=hit((690,430),1)-hit((690,151),1)
    s1=hit((208,545),1); s2=hit((222,1097),1+D); s3=hit((1275,462),1); s4=hit((1262,1097),1+D)
    print(D,'shutter w/h',sw[0],sh[1],'zone',zone[0],'ht',ht[1],'sun',(s2-s1)/D,(s4-s3)/D)
print('---')
# stub depth
a=R.T@ray((175,510)); b=hit((205,543),1); z=[b[0]/a[0]*a[2], b[1]/a[1]*a[2]]; print('stub front Z',z)
e=hit((247,540),1); print('shadow dx',e[0]-b[0])
for n,p in dict(topL=(260,202),topM=(690,151),topR=(1130,100),crL=(240,470),cr330=(330,458),crM=(690,432),crR=(1130,391),botL=(250,540),botR=(1130,478),stubL=(205,543),stubR=(1133,478),rebL=(213,272),rebR=(1143,180)).items(): print(n,(hit(p,1)[:2]*4000).round())

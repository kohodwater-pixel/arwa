# Retimes source/timeline.js to the voice-over and builds the aligned WAV.
import re,subprocess,json,os
W=[(0,0.56),(0.64,1.28),(1.413,2.16),(2.24,2.96),(3.093,3.84),(3.947,4.8),(4.933,5.28),(5.333,5.44),(5.52,6.16),(6.24,6.96),(7.04,7.2),(7.296,7.68),(7.792,8.4),(8.56,9.36),(9.44,9.68),(9.76,10.32),(10.48,11.6),(11.72,12),(12.1,12.96),(13.067,13.28),(13.36,13.68),(13.84,14.32),(14.38,15.04),(15.152,16.16),(16.22,16.8),(17,17.76),(17.84,18.64),(18.76,19.76),(19.84,20.24),(20.36,21.12),(21.2,22.16),(22.267,23.12),(23.18,23.6),(23.66,24.48),(24.64,25.52),(25.6,26.24),(26.4,26.96),(27.06,27.92),(28.04,28.56),(28.64,29.2),(29.36,30.16),(30.24,31.04),(31.12,31.68),(31.84,32.32),(32.4,32.56),(32.667,33.2),(33.232,34.16),(34.32,35.12),(35.227,35.44),(35.504,36.16),(36.24,36.48),(36.544,37.2),(37.36,38.08),(38.2,38.72),(38.92,39.76),(39.88,40.72),(40.92,41.44),(41.573,42.32),(42.4,43.12),(43.18,44),(44.08,45.04),(45.2,45.6),(45.707,46.48),(46.573,47.2),(47.36,48.16),(48.293,49.2),(49.28,50.08),(50.12,51.12),(51.227,51.92),(52.027,52.64),(52.72,53.6),(53.707,54.16),(54.22,54.72),(54.8,55.36),(55.44,56.4),(56.48,56.88),(56.94,57.12),(57.2,57.6),(57.68,57.92),(58,58.72),(58.76,59.44),(59.52,59.68),(59.72,60.4)]
N=[6,7,6,6,6,3,6,7,5,4,5,3,7,7,5]            # spoken words per caption line
SC=['intro','intro','hero','hero','maintenance','maintenance','cleaning','cleaning','contracting','contracting','workforce','workforce','more','end','end']
assert sum(N)==len(W)
TEMPO=1.08; GAP=0.75; LEAD0=0.60
src='audio/otlobny-emaar_site-demo-video_voiceover_ar_v01.mp3'
lines=[];i=0
for n in N: lines.append((W[i][0],W[i+n-1][1])); i+=n
# scene chunks
chunks=[];k=0
while k<15:
    j=k
    while j+1<15 and SC[j+1]==SC[k]: j+=1
    chunks.append((k,j)); k=j+1
t=LEAD0; out=[None]*15; parts=[]
for ci,(a,b) in enumerate(chunks):
    cs=max(0,lines[a][0]-0.06); ce=lines[b][1]+0.10
    parts.append((cs,ce,t))
    for L in range(a,b+1):
        out[L]=(round(t+(lines[L][0]-cs)/TEMPO,2), round(t+(lines[L][1]-cs)/TEMPO,2))
    t+= (ce-cs)/TEMPO + GAP
fc=[];ins=[]
for n,(cs,ce,at) in enumerate(parts):
    fc.append(f"[0:a]atrim={cs}:{ce},asetpts=PTS-STARTPTS,atempo={TEMPO},afade=t=in:d=0.02,adelay={int(at*1000)}:all=1[a{n}]")
    ins.append(f"[a{n}]")
fc.append("".join(ins)+f"amix=inputs={len(parts)}:normalize=0,aresample=48000[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',";".join(fc),'-map','[o]','-ac','2','audio/voice_aligned_v02.wav'],check=True)
s=open('source/timeline.js').read()
for L in range(15):
    s,c=re.subn(r"(\{id:%d,\s+scene:'\w+',\s+start:)\s*[\d.]+, end:\s*[\d.]+"%(L+1), lambda m:"%s %.2f, end: %.2f"%(m.group(1),out[L][0],out[L][1]), s); assert c==1,L
open('source/timeline.js','w').write(s)
print(out, 'total≈',round(t-GAP+1.6,1))

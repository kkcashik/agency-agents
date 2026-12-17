"""Mix Chris VO + upbeat music (ducked) + whooshes, paper slaps and a boing for '5 Vendors vs 1 Loop'."""
import json,subprocess
W=json.load(open('words.json')); D=42.2
sfx=[('../vo/whoosh.mp3',0.32,[W[i][1]-.3 for i in [13,22,28,37,49,79,89,95]]),
     ('slap.mp3',0.5,[W[i][1]-.05 for i in [0,2,4,7,11]]),
     ('boing.mp3',0.35,[W[22][1]+.35])]
ins=['-i','base.mp4','-i','vo.mp3','-i','../vo/up_83.mp3']
fl=['[1:a]highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,apad,asplit[v1][v2]',
    f'[2:a]atrim=0:{D},volume=0.55,afade=t=in:d=0.3,afade=t=out:st={D-2.5}:d=2.5[m]',
    '[m][v2]sidechaincompress=threshold=0.015:ratio=8:attack=30:release=600[md]']
tags=[]
for k,(f,vol,ts) in enumerate(sfx):
    ins+=['-i',f]; n=3+k
    fl.append(f'[{n}:a]highpass=f=120,volume={vol},asplit={len(ts)}'+''.join(f'[s{k}_{j}]' for j in range(len(ts))) if len(ts)>1 else f'[{n}:a]highpass=f=120,volume={vol}[s{k}_0]')
    for j,t in enumerate(ts): ms=int(max(0,t)*1000); fl.append(f'[s{k}_{j}]adelay={ms}|{ms}[d{k}_{j}]'); tags.append(f'[d{k}_{j}]')
fl.append(''.join(tags)+f'amix=inputs={len(tags)}:normalize=0,apad[sfx]')
fl.append('[v1][md][sfx]amix=inputs=3:normalize=0,loudnorm=I=-15:TP=-1.5[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(D),'../out/northai-5-vendors-vs-1-loop.mp4'],check=True)

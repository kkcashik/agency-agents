"""Mix Chris VO + upbeat music (ducked) + whooshes on beat changes for the multi-clinic reel."""
import json,subprocess
W=json.load(open('words.json')); D=56.0
cuts=[W[i][1] for i in [19,30,45,53,63,85,96,112,124,134]]
fl=['[1:a]highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,apad,asplit[v1][v2]',
    f'[2:a]atrim=0:{D},volume=0.55,afade=t=in:d=0.3,afade=t=out:st={D-2.5}:d=2.5[m]',
    '[m][v2]sidechaincompress=threshold=0.015:ratio=8:attack=30:release=600[md]',
    f'[3:a]highpass=f=200,volume=0.32,asplit={len(cuts)}'+''.join(f'[w{j}]' for j in range(len(cuts)))]
for j,c in enumerate(cuts): ms=int((c-.3)*1000); fl.append(f'[w{j}]adelay={ms}|{ms}[wd{j}]')
fl.append(''.join(f'[wd{j}]' for j in range(len(cuts)))+f'amix=inputs={len(cuts)}:normalize=0,apad[sfx]')
fl.append('[v1][md][sfx]amix=inputs=3:normalize=0,loudnorm=I=-15:TP=-1.5[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','base.mp4','-i','vo.mp3','-i','../vo/up_83.mp3','-i','../vo/whoosh.mp3','-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(D),'../out/northai-clinics-ai-receptionist.mp4'],check=True)

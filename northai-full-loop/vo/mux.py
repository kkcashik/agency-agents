"""Mix voiceover clips + upbeat music (ducked under the voice) + whooshes on scene cuts (ducked under the voice) onto a silent film.
Usage: python3 mux.py 83|35"""
import subprocess,sys
mode=sys.argv[1]
OFF=.45   # voice enters just after each scene starts
cfg={'83':dict(pre='a',scenes=[0,6.5,14.7,20.7,29.1,37.1,43.6,51.1,59.3,68.8,76.8],ln=[6.5,8.2,6,8.4,8,6.5,7.5,8.2,9.5,8,6.5],
              vid='../out/base-83s.mp4',music='up_83.mp3',out='../out/northai-full-loop-83s-final.mp4'),
     '35':dict(pre='b',scenes=[0,6,12,20,28,32],ln=[6,6,8,8,4,3],
              vid='../out/base-35s.mp4',music='up_35.mp3',out='../out/northai-full-loop-35s-final.mp4')}[mode]
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).strip())
D=dur(cfg['vid']); ins=['-i',cfg['vid']]; fl=[]; n=len(cfg['scenes'])
for i,(s,L) in enumerate(zip(cfg['scenes'],cfg['ln']),1):
    f=f"{cfg['pre']}{i}.mp3"; d=dur(f); room=L-OFF-.15
    t=min(1.06,max(1.0,d/room))                      # barely-there speed-up only if a line would run past its scene
    ins+=['-i',f]; ms=int((s+OFF)*1000); fl.append(f'[{i}:a]atempo={t:.3f},adelay={ms}|{ms}[a{i}]')
ins+=['-i',cfg['music'],'-i','whoosh.mp3']
cuts=cfg['scenes'][1:]; W=n+2
fl.append(''.join(f'[a{i}]' for i in range(1,n+1))+f'amix=inputs={n}:normalize=0[vo0]')
fl.append('[vo0]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=120:makeup=2,apad[vo]')
fl.append('[vo]asplit=2[voa][vok]')
fl.append(f'[{W}:a]highpass=f=200,volume=0.32,asplit={len(cuts)}'+''.join(f'[w{j}]' for j in range(len(cuts))))
for j,c in enumerate(cuts): ms=int(max(0,c-.3)*1000); fl.append(f'[w{j}]adelay={ms}|{ms}[wd{j}]')
fl.append(''.join(f'[wd{j}]' for j in range(len(cuts)))+f'amix=inputs={len(cuts)}:normalize=0,apad[sfx]')
fl.append(f'[{n+1}:a]atrim=0:{D},afade=t=in:d=0.8,afade=t=out:st={D-3:.2f}:d=3,volume=0.55[mus]')
fl.append('[mus][vok]sidechaincompress=threshold=0.015:ratio=8:attack=30:release=600:makeup=1[md]')
fl.append('[voa][md][sfx]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-16:TP=-1.5[out]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',';'.join(fl),'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(D),cfg['out']],check=True)
print(cfg['out'])

"""Mix reel voiceover (r1..r5) + techno bed (ducked) onto out/base-reel.mp4"""
import subprocess
starts=[.3,3.5,11.6,17.4,21.6]; D=24.0
vid='../out/base-reel.mp4'; out='../out/northai-reel-recreation.mp4'
ins=['-i',vid];fl=[]
for i,s in enumerate(starts,1):
    ins+=['-i',f'r{i}.mp3'];ms=int(s*1000);fl.append(f'[{i}:a]adelay={ms}|{ms}[a{i}]')
ins+=['-i','music_reel.mp3']
fl.append(''.join(f'[a{i}]' for i in range(1,6))+'amix=inputs=5:normalize=0[vo0]')
fl.append('[vo0]highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=120:makeup=2,apad[vo]')
fl.append('[vo]asplit=2[voa][vok]')
fl.append(f'[6:a]atrim=0:{D},afade=t=in:d=0.4,afade=t=out:st={D-1.5}:d=1.5,volume=0.75[mus]')
fl.append('[mus][vok]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=500:makeup=1[md]')
fl.append('[voa][md]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5[out]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',';'.join(fl),'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(D),out],check=True)
print(out)

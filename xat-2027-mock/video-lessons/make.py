import os,sys,wave,subprocess
import numpy as np
from PIL import Image
from lessons import V
SR=24000;FPS=25
def rd(f):
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
    i=np.where(np.abs(a)>0.004)[0];a=a[max(0,i[0]-480):i[-1]+1200] if len(i) else a
    return a
def tick(n):
    s=np.zeros(SR,np.float32)
    if n<=3: t=np.arange(int(.09*SR))/SR; s[:len(t)]=.09*np.sin(2*np.pi*740*t)*np.exp(-t*45)
    return s
v=[x for x in V if x['id'].startswith(sys.argv[1])][0];vid=v['id'];os.makedirs(f'bl/{vid}',exist_ok=True);os.makedirs('out',exist_ok=True)
A=[];L=[];prev=None;t=0;cues=[]
def add(img,sec,blend=True):
    global prev,t
    n=round(sec*FPS);b=6 if blend and prev else 0;t0=t
    if b:
        x,y=Image.open(prev),Image.open(img)
        for q in range(1,b+1):
            f=f'bl/{vid}/{len(L)}.jpg';Image.blend(x,y,(q/(b+1))**.8).save(f,quality=93);L.append((f,1/FPS))
    L.append((img,(n-b)/FPS));prev=img;t+=n/FPS;return n
for i,s in enumerate(v['scenes']):
    for j,b in enumerate(s[2]):
        if isinstance(b,str):
            a=rd(f'wav/{vid}_{i}_{j}.wav');lead=.45 if j==0 else .18;tail=.95 if j==len(s[2])-1 else .5
            if i==len(v['scenes'])-1 and j==len(s[2])-1: tail=2.2
            sec=lead+len(a)/SR+tail;n=add(f'fr/{vid}/{i}_{j}_0.jpg',sec);tot=int(round(n*SR/FPS))
            z=np.zeros(tot,np.float32);o=int(lead*SR);z[o:o+len(a)]=a[:tot-o];A.append(z)
        else:
            for k in range(b[1]): add(f'fr/{vid}/{i}_{j}_{k}.jpg',1,blend=k==0);A.append(tick(b[1]-k))
a=np.concatenate(A);w=wave.open(f'out/{vid}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes());w.close()
R=os.getcwd()
open(f'out/{vid}.txt','w').write('ffconcat version 1.0\n'+''.join(f"file '{R}/{f}'\nduration {d:.4f}\n" for f,d in L)+f"file '{R}/{L[-1][0]}'\n")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'out/{vid}.txt','-i',f'out/{vid}.wav','-vf',f'fps={FPS},scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','20','-tune','stillimage','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','128k','-t',f'{t:.3f}','-movflags','+faststart',f'out/{vid}.mp4'],check=True)
print(vid,round(t,1),'s',round(os.path.getsize(f'out/{vid}.mp4')/1e6,1),'MB')

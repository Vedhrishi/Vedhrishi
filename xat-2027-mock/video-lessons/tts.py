import sys,os
from lessons import V
import say
k=int(sys.argv[1]); os.makedirs('wav',exist_ok=True)
jobs=[(v['id'],i,j,b) for v in V for i,s in enumerate(v['scenes']) for j,b in enumerate(s[2]) if isinstance(b,str)]
jobs=[x for x in jobs if not os.path.exists(f'wav/{x[0]}_{x[1]}_{x[2]}.wav')]
jobs.sort(key=lambda x:-len(x[3]))
for n,(a,i,j,b) in enumerate(jobs):
    if n%4==k and not os.path.exists(f'wav/{a}_{i}_{j}.wav'):
        say.save(say.say(b),f'wav/{a}_{i}_{j}.tmp'); os.rename(f'wav/{a}_{i}_{j}.tmp',f'wav/{a}_{i}_{j}.wav')

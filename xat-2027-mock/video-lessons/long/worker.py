import os,time,importlib,say
for n in ('v5','v6','v7'):
    while not os.path.exists(n+'.ready'): time.sleep(.3)
    v=importlib.import_module(n).V[0]
    J=sorted([(i,j,b) for i,s in enumerate(v['scenes']) for j,b in enumerate(s[2]) if isinstance(b,str)],key=lambda x:-len(x[2]))
    for i,j,b in J:
        f=f"wav/{v['id']}_{i}_{j}"
        if os.path.exists(f+'.wav'): continue
        try: os.close(os.open(f+'.lock',os.O_CREAT|os.O_EXCL))
        except FileExistsError: continue
        say.save(say.say(b),f+'.tmp'); os.rename(f+'.tmp',f+'.wav')

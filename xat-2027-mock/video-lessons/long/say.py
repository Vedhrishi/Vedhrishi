import json,re,subprocess,sys,wave,glob
import numpy as np, onnxruntime as ort
R='kok/'
V=json.load(open(glob.glob(R+'pykx/**/config.json',recursive=True)[0]))['vocab']
E2M=sorted({'ʔˌn\u0329':'tn','ʔn\u0329':'tn','ʔn':'tn','ʔ':'t','a^ɪ':'I','a^ʊ':'W','d^ʒ':'ʤ','e^ɪ':'A','e':'A','t^ʃ':'ʧ','ɔ^ɪ':'Y','ə^l':'ᵊl','ʲo':'jo','ʲə':'jə','ʲ':'','ɚ':'əɹ','r':'ɹ','x':'k','ç':'k','ɐ':'ə','ɬ':'l','\u0303':''}.items(),key=lambda k:-len(k[0]))
def ph(t):
    m=re.match(r'A (?=(is too|says|demands|rewards|goes|needs|answers|uses) )',t)
    if m: return 'ˈA '+ph(t[2:])
    out=''
    for part in re.split(r'([;:,.!?—…"“”()]+)',t):
        if not part: continue
        if re.fullmatch(r'[;:,.!?—…"“”()]+',part): out+=part; continue
        if not part.strip(): out+=' '; continue
        p=subprocess.run(['espeak-ng','-q','--ipa','--tie=^','-v','en-us',part],capture_output=True,text=True).stdout
        p=' '.join(p.split())
        for a,b in E2M: p=p.replace(a,b)
        p=re.sub(r'(\S)\u0329',r'ᵊ\1',p).replace('\u0329','')
        p=p.replace('o^ʊ','O').replace('ɜːɹ','ɜɹ').replace('ɜː','ɜɹ').replace('ɪə','iə').replace('ː','').replace('^','')
        out+=(' ' if part[0]==' ' and out else '')+p+(' ' if part[-1]==' ' else '')
    out=re.sub(r' +',' ',out).strip().replace('ɹɹ','ɹ')
    for a,b in FIX: out=out.replace(a,b)
    return out
FIX=[("jˈusᵻz mˈʌni","jˈuzᵻz mˈʌni"),('ðɪs ɪz lˈid','ðɪs ɪz lˈɛd'),('lˈæk ɹˈupiz','lˈɑk ɹupˈiz'),('ɹˈupiz','ɹupˈiz'),('sˈɛpɹət ðə','sˈɛpəɹˌAt ðə'),('stˈɪl lˈɪv','stˈɪl lˈIv'),('dˈi jˈusᵻz','dˈi jˈuzᵻz'),('ɪz klˈOz','ɪz klˈOs')]
_s={}
def sess(th=1):
    if 's' not in _s:
        o=ort.SessionOptions(); o.intra_op_num_threads=th; o.inter_op_num_threads=1
        _s['s']=ort.InferenceSession(R+'model.onnx',o,providers=['CPUExecutionProvider'])
    return _s['s']
def say(t,voice='af_heart',speed=1.0,th=1):
    v=np.fromfile(glob.glob(R+f'kokoro-js*/package/voices/{voice}.bin')[0],dtype=np.float32).reshape(-1,1,256)
    ids=[V[c] for c in ph(t) if c in V][:508]
    a=sess(th).run(None,{'input_ids':np.array([[0]+ids+[0]],dtype=np.int64),'style':v[min(len(ids),509)],'speed':np.array([speed],dtype=np.float32)})[0]
    return np.asarray(a).reshape(-1)
def save(a,f):
    w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__':
    import time
    s="An option can be true, well written, and still be wrong. The question asks what the author would agree with, not what you agree with."
    print(ph(s)); print([i.name for i in sess(1).get_inputs()])
    t=time.time(); a=say(s); d=len(a)/24000; print('audio',round(d,2),'took',round(time.time()-t,2),'peak',float(np.abs(a).max()),'rms',float(np.sqrt((a**2).mean()))); save(a,'test.wav')

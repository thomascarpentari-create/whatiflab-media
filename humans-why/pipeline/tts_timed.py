# Wie tts.py, legt aber Untertitel (cap_at) und Bildwechsel (img_at) auf die echte Sprechzeit.
# cap_at / img_at: Textanker, wörtlich aus "say", in Reihenfolge. Ergebnis: cap_t und _cuts in der JSON.
import json,re,sys,numpy as np
from tts import speak,wr
f=sys.argv[1]; C=json.load(open(f)); D=[]; PAD=0.45
for i,s in enumerate(C['sc']):
    say=s['say']; pos=0; t=0; seg=[]; xs=[]
    for part in re.split(r'(\|+|/+)',say):
        a=pos; pos+=len(part)
        if not part.strip(): continue
        x,sr=speak(part,C.get('sid',6),C.get('speed',1.04),C.get('pitch',1.07))
        xs.append(x); d=len(x)/sr
        if part[0] not in '|/': seg.append((a,pos,t,t+d))
        t+=d
    x=np.concatenate(xs); wr(f"{C['name']}_{i}.wav",x,sr); dur=len(x)/sr; D.append(dur)
    def when(anc,frm):
        k=say.index(anc,frm)
        for a,b,t0,t1 in seg:
            if k<b:
                lead=len(say[a:b])-len(say[a:b].lstrip(' ^~'))
                return max(t0,t0+(t1-t0)*max(0,k-a-lead)/max(1,b-a-lead)),k
    def times(L):
        r=[];p=0
        for anc in L:
            v,p=when(anc,p); r.append(round(v,3))
        r[0]=0.0; return r
    s['cap_t']=times(s['cap_at']); assert len(s['cap_t'])==len(s['cap']),i
    s['_cuts']=[round(v/(dur+PAD),4) for v in times(s['img_at'])]; assert len(s['_cuts'])==len(s['imgs']),i
json.dump(D,open(f.replace('.json','.dur.json'),'w')); json.dump(C,open(f,'w'),ensure_ascii=False,indent=1); print(D,sum(D)+PAD*len(D))

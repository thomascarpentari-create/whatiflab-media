# Stimme fuer lange Folgen: erzeugt je Szene eine WAV und eine Zeitleiste (Wortzeiten, Bildzeiten).
import json,re,sys,os,numpy as np
from tts import speak,wr
C=json.load(open(sys.argv[1])); out=sys.argv[2]; TL=[]; total=0
TOK=re.compile(r'\[\[(.+?)\|(.+?)\]\]')
def shown(s): return TOK.sub(lambda m:m[2],s)
def spoken(s): return TOK.sub(lambda m:m[1],s).replace('*','')
def split(s):  # nicht in [[a|b]] trennen
    hold=[]
    s=TOK.sub(lambda m:(hold.append(m[0]),f'\x00{len(hold)-1}\x00')[1],s)
    for p in re.split(r'(\|+|/+)',s):
        yield re.sub('\x00(\\d+)\x00',lambda m:hold[int(m[1])],p)
for si,s in enumerate(C['sc']):
    xs=[];t=0;sr=24000;beats=[]
    if s['day']:
        d=s['day']; ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); tens='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
        def w(n): return ones[n] if n<20 else tens[n//10]+('-'+ones[n%10] if n%10 else '')
        txt='Day '+(ones[d//100]+' ' if d>99 else '')+(w(d%100) if d<100 or d%100>9 else 'oh '+ones[d%100])+'.'
        pre=np.zeros(int(sr*0.30)); x,sr=speak(txt,C['sid'],C['speed'],C['pitch']); xs+=[pre,x,np.zeros(int(sr*0.16))]; t=sum(map(len,xs))/sr
        card=t
    else: card=0
    for b in s['b']:
        B={'i':b['i'],'p':b.get('p',0),'t':t,'segs':[]}
        for part in split(b['s']):
            if not part.strip(): continue
            if part[0] in '|/' and set(part.strip())<=set('|/'): x=np.zeros(int(24000*sum(.19 if c=='|' else .56 for c in part.strip())))
            else:
                x,sr=speak(spoken(part).strip(),C['sid'],C['speed'],C['pitch'])
                sh=re.sub(r'^[\s^~]+','',shown(part)).strip(); B['segs'].append([t,t+len(x)/sr,sh])
            xs.append(x); t+=len(x)/sr
        B['e']=t; beats.append(B)
    xs.append(np.zeros(int(sr*0.18))); x=np.concatenate(xs); wr(f'{out}/s{si:02d}.wav',x,sr); dur=len(x)/sr
    TL.append({'day':s['day'],'src':s['src'],'dur':dur,'card':card,'b':beats}); total+=dur; print(si,s['day'],round(dur,1),flush=True)
json.dump(TL,open(f'{out}/tl.json','w'),ensure_ascii=False); print('TOTAL',total)

import json,re,shutil,os
H='/home/claude/whatiflab-media/humans-why/'
V={0:"p:anchor p:g6/b05 p:anchor p:n6/b06 p:s26/b11 p:s26/b14",7:"g:note g:noteno g:bank",28:"g:bots g:sneak g:captcha",34:"g:burger g:bmag",39:"g:gold g:brk g:brk g:ribbon",54:"p:s26/b05 p:s26/b07 p:s26/b06",58:"p:s26/b15 p:s26/b16 g:ware",68:"g:beef g:beef g:cookie g:cookie",91:"p:flow/b07 p:g6/b02 g:mail p:n7/b21 g:space",109:"g:race g:kevin g:kevin",162:"g:ranch g:tray g:sauce",190:"p:s26/b11 p:s26/b11",232:"g:croc g:search g:croc",246:"p:s26/b02 g:candy g:candy",249:"p:s26/b11 p:s26/b12 p:s26/b13 p:s26/b12 p:s26/b14 p:s26/b01 g:lunch",299:"g:nonna g:nonna g:nonna g:spoon",323:"p:x47/b07 p:g6/b06 p:g6/b04",337:"p:s26/b08 p:flow/b07 p:s26/b10",340:"g:shop g:shop g:noodle",365:"g:cal g:list g:list2 g:recap p:flow/b05 p:flow/b05 p:flow/b05 p:s26/b19 g:hi"}
f=H+'folgen/jahr-2026-lang.json'; C=json.load(open(f)); tl=json.load(open('tl.json'))
for s,t in zip(C['sc'],tl):
    v=V[s['day']].split(); assert len(v)==len(s['b'])==len(t['b']),(s['day'],len(v),len(s['b']))
    for b,tb,x in zip(s['b'],t['b'],v):
        b.pop('i',None); b['v']=x; tb['v']=x
        if x[0]=='p' and x!='p:anchor': shutil.copy(H+'bilder/'+x[2:]+'.jpg','web/img/'+x[2:].replace('/','_')+'.jpg')
json.dump(C,open(f,'w'),ensure_ascii=False,indent=1); json.dump(tl,open('web/tl.json','w'),ensure_ascii=False)
js=open('web/main.js').read(); D=json.load(open('noto/package/icons.json')); I=D['icons']
names={n for n in re.findall(r"'([a-z0-9][a-z0-9-]+)'",js) if n in I}|{'hamburger'}
for n in names: open(f'web/ico/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 {I[n].get("width",D.get("width",16))} {I[n].get("height",D.get("height",16))}">{I[n]["body"]}</svg>')
json.dump(sorted(names),open('web/icons.json','w')); print(len(names),sorted(names))
used=set(re.findall(r"ic\('([a-z0-9-]+)'",js)); print('missing icons',[u for u in used if u not in I])

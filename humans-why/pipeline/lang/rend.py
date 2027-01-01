import sys,base64,subprocess,time
from playwright.sync_api import sync_playwright
k,N=int(sys.argv[1]),int(sys.argv[2]); FPS=30
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e,flush=True))
    g.goto('http://127.0.0.1:8124/'); T=g.evaluate('window.ready'); F=int(T*FPS); a=F*k//N; e=F*(k+1)//N
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-pix_fmt','yuv420p','-r',str(FPS),f'part{k}.mp4'],stdin=subprocess.PIPE)
    t0=time.time()
    for i in range(a,e,10):
        for s in g.evaluate(f'window.grab({i},{min(10,e-i)},{FPS})'): f.stdin.write(base64.b64decode(s))
        if (i-a)%300==0: print(k,i-a,e-a,round(time.time()-t0),flush=True)
    f.stdin.close(); f.wait(); print('DONE',k,flush=True); b.close()

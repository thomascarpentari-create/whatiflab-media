from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
A='/home/claude/lang/web/'
im=Image.open(A+'img/anchor.jpg').convert('RGB'); print(im.size)
W,H=1280,720
s=1.32*H/im.height; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im.save('/home/claude/up/full.jpg')
cx=int(im.width*0.50); x=max(0,min(im.width-W,cx-900)); y=int((im.height-H)*.25)
b=im.crop((x,y,x+W,y+H)); b=ImageEnhance.Brightness(ImageEnhance.Contrast(b).enhance(1.12)).enhance(1.18)
g=Image.new('L',(W,1)); [g.putpixel((i,0),int(225*max(0,1-i/820))) for i in range(W)]
b.paste(Image.new('RGB',(W,H),(8,8,14)),(0,0),g.resize((W,H)))
d=ImageDraw.Draw(b); F=lambda n:ImageFont.truetype(A+'Anton-Regular.ttf',n)
def t(x,y,s,n,c):
    f=F(n); d.text((x,y),s,font=f,fill=c,stroke_width=8,stroke_fill=(10,10,14),anchor='ls')
t(48,262,'365 DAYS.',210,(255,255,255)); 
f=F(210); d.rectangle((40,318,40+d.textlength('18',font=f)+44,548),fill=(255,212,0)); d.text((62,528),'18',font=f,fill=(14,14,17),anchor='ls')
t(40+d.textlength('18',font=f)+70,520,'INCIDENTS.',138,(255,212,0))
t(48,668,'ONE SPECIES.',100,(255,255,255))
b.save('/home/claude/up/thumb.jpg',quality=92); print(b.size)
b.resize((320,180)).save('/home/claude/up/small.png')

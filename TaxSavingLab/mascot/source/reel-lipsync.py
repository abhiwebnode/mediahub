import cv2,numpy as np,subprocess,os,sys,io,cairosvg
from PIL import Image,ImageDraw,ImageFont
import chibi
W,H,FPS=1080,1920,30; WHO=sys.argv[2] if len(sys.argv)>2 else 'boy'
audio=sys.argv[1]
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',audio,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(np.float32)/32768; n=int(len(x)/16000*FPS); hop=16000//FPS
env=np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)+1e-9) for i in range(n)]); env/=np.percentile(env,95)
state=[0 if e<0.18 else 1 if e<0.6 else 2 for e in env]
for i in range(1,n-1):
    if state[i-1]==state[i+1]!=state[i]: state[i]=state[i-1]
rng=np.random.default_rng(3); blink=np.zeros(n,bool); t=25
while t<n: blink[t:t+4]=True; t+=int(rng.integers(70,130))
WQ=9; SC=1.0
cache={}
def sprite(m,b,wq):
    k=(m,b,wq)
    if k not in cache:
        w=(wq/(WQ-1))*2-1
        svg=getattr(chibi,WHO)(mouth=m,blink=bool(b),wave=w)
        png=cairosvg.svg2png(bytestring=svg.encode(),output_width=int(900*SC))
        cache[k]=cv2.imdecode(np.frombuffer(png,np.uint8),cv2.IMREAD_UNCHANGED)
    return cache[k]
A='/home/claude/assets/'
def F(sz,w):
    f=ImageFont.truetype(A+'Baloo2.ttf',sz); f.set_variation_by_name(w); return f
f84,fp,fb=F(80,'ExtraBold'),F(44,'Bold'),F(60,'Bold')
bg=Image.new('RGB',(W,H),(243,245,251)); d=ImageDraw.Draw(bg)
logo=Image.open(A+'logo.png').convert('RGBA'); logo=logo.resize((380,int(logo.height*380/logo.width)))
d.rounded_rectangle([W/2-230,70,W/2+230,70+logo.height+44],radius=26,fill='white'); bg.paste(logo,(int(W/2-190),92),logo)
BG=cv2.cvtColor(np.array(bg),cv2.COLOR_RGB2BGR)
def wrap(d,t,f,mw):
    o=[];c=''
    for w in t.split():
        s=(c+' '+w).strip()
        if d.textlength(s,font=f)<=mw: c=s
        else: o.append(c); c=w
    o.append(c); return o
def layer(pill,pc,head,foot=None):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); y=285
    if pill:
        tw=d.textlength(pill,font=fp); x0=(W-tw)/2-32
        d.rounded_rectangle([x0,y,x0+tw+64,y+74],radius=37,fill=pc); d.text((W/2,y+38),pill,font=fp,fill='white',anchor='mm'); y+=105
    for ln in wrap(d,head,f84,960): d.text((W/2,y),ln,font=f84,fill=(28,32,60),anchor='ma'); y+=94
    if foot:
        tw=d.textlength(foot,font=fb); y+=20
        d.rounded_rectangle([(W-tw)/2-38,y,(W+tw)/2+38,y+92],radius=46,fill=(49,60,160)); d.text((W/2,y+48),foot,font=fb,fill='white',anchor='mm')
    a=np.array(L); return cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR).astype(np.float32),a[...,3:4].astype(np.float32)/255
TEXT=[(0.0,layer('REJECTED',(214,48,49),'Form photo reject ho gaya?')),
      (1.62,layer('REJECTED',(214,48,49),"'File size too large'?")),
      (2.66,layer(None,None,'Tension mat lo!')),
      (3.66,layer('ACCEPTED',(30,150,80),'uploadsure.in pe exact KB mein compress karo')),
      (9.2,layer(None,None,'Helpful laga? Like, Share aur Follow karo!','uploadsure.in'))]
out=f'UploadSure-{WHO}-mascot-reel.mp4'; tmp='r.tmp.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',audio,
   '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
for i in range(n):
    tt=i/FPS
    fast=tt<1.6 or tt>9.2
    w=np.sin(tt*9) if fast else 0.35*np.sin(tt*1.6)
    wq=int(round((w+1)/2*(WQ-1)))
    sp=sprite(state[i],int(blink[i]),wq)
    talk=min(1,env[max(0,i-3):i+1].mean())
    ang=1.0*np.sin(tt*2.0)+0.8*np.sin(tt*5.1)*talk
    hh,ww=sp.shape[:2]; pad=40
    big=cv2.copyMakeBorder(sp,pad,0,pad,pad,cv2.BORDER_CONSTANT,value=(0,0,0,0)); hh,ww=big.shape[:2]
    M=cv2.getRotationMatrix2D((ww/2,hh-40),ang,1+0.01*np.sin(tt*1.3))
    M[1,2]+=-abs(np.sin(tt*6))*10*talk
    big=cv2.warpAffine(big,M,(ww,hh),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    fr=BG.copy()
    idx=max(j for j,(t0,_) in enumerate(TEXT) if t0<=tt); k=min(1,(tt-TEXT[idx][0])*FPS/6)
    c,a=TEXT[idx][1]; a=a*k; fr=(c*a+fr*(1-a)).astype(np.uint8)
    if k<1 and idx>0:
        c,a=TEXT[idx-1][1]; a=a*(1-k); fr=(c*a+fr*(1-a)).astype(np.uint8)
    x0=(W-ww)//2; y0=H-hh+45
    ys0=max(0,y0); crop=big[ys0-y0:H-y0]
    al=crop[...,3:4].astype(np.float32)/255; roi=fr[ys0:ys0+crop.shape[0],x0:x0+ww]
    fr[ys0:ys0+crop.shape[0],x0:x0+ww]=(crop[...,:3]*al+roi*(1-al)).astype(np.uint8)
    if i in (20,150,330): cv2.imwrite(f'{WHO}_f{i}.jpg',fr)
    p.stdin.write(fr.tobytes())
p.stdin.close(); assert p.wait()==0; os.rename(tmp,out); print(out,len(cache))

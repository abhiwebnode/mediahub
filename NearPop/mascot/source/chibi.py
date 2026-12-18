import base64, cairosvg
ICON=base64.b64encode(open('icon.png','rb').read()).decode(); ICON_AR=297/234
def set_icon(path):
    global ICON, ICON_AR
    from PIL import Image
    im=Image.open(path); ICON_AR=im.height/im.width
    ICON=base64.b64encode(open(path,'rb').read()).decode()
# brand colours: boy(main, main2, trim, pants) / girl(main, sleeve, tee, trim, pants)
BRANDS={
 'UploadSure':  dict(boy=dict(main='#313CA0',main2='#4C59C9',trim='#5EC2EE'), girl=dict(main='#313CA0',sleeve='#F3EFE6',tee='#8FD8F0',trim='#F2B636')),
 'NearPop':     dict(boy=dict(main='#F27A1A',main2='#F79A4A',trim='#1C86E0'), girl=dict(main='#F27A1A',sleeve='#F3EFE6',tee='#9FD0F5',trim='#1C86E0')),
 'TaxSavingLab':dict(boy=dict(main='#14275A',main2='#24397A',trim='#1DAE3A'), girl=dict(main='#14275A',sleeve='#F3EFE6',tee='#A6E8B4',trim='#F2B636')),
 'CouponBoyz':  dict(boy=dict(main='#5A4FD0',main2='#7C72E6',trim='#B3A8FA'), girl=dict(main='#5A4FD0',sleeve='#F3EFE6',tee='#D3CCFF',trim='#F2B636')),
}
OL='#2A2233'
def limb(d,w,fill):  # outlined thick stroke
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+14}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def badge(cx,cy,r=44):
    w=r*1.3; h=w*ICON_AR
    if h>r*1.45: h=r*1.45; w=h/ICON_AR
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{OL}" stroke-width="5"/>'
            f'<image href="data:image/png;base64,{ICON}" x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}"/>')
def eyes(lash=False, blink=False):
    s=''
    for cx in (372,528):
        cy=415
        if blink:
            s+=f'<path d="M{cx-40},{cy+5} Q{cx},{cy+30} {cx+40},{cy+5}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            continue
        s+=(f'<ellipse cx="{cx}" cy="{cy}" rx="44" ry="54" fill="#fff" stroke="{OL}" stroke-width="7"/>'
            f'<ellipse cx="{cx+4}" cy="{cy+8}" rx="32" ry="38" fill="#6B3E22"/>'
            f'<ellipse cx="{cx+4}" cy="{cy+18}" rx="24" ry="22" fill="#8A5530"/>'
            f'<ellipse cx="{cx+4}" cy="{cy+8}" rx="17" ry="20" fill="#1A0F0A"/>'
            f'<circle cx="{cx+16}" cy="{cy-8}" r="10" fill="#fff"/><circle cx="{cx-6}" cy="{cy+24}" r="5" fill="#fff"/>'
            f'<path d="M{cx-46},{cy-8} Q{cx},{cy-66} {cx+46},{cy-8}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>')
        if lash:
            d=1 if cx>450 else -1
            s+=f'<path d="M{cx+40*d},{cy-24} l{18*d},-14 M{cx+44*d},{cy-10} l{20*d},-6" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    return s
MOUTH={
 0:'<path d="M410,505 Q450,530 490,505" fill="none" stroke="#5A1E1B" stroke-width="9" stroke-linecap="round"/>',
 1:f'<path d="M408,500 Q450,508 492,500 Q484,540 450,543 Q416,540 408,500 Z" fill="#5A1E1B" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M416,503 Q450,509 484,503 L481,513 Q450,517 419,513 Z" fill="#fff"/>',
 2:f'<path d="M396,494 Q450,504 504,494 Q498,572 450,576 Q402,572 396,494 Z" fill="#5A1E1B" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M404,497 Q450,505 496,497 L492,510 Q450,516 408,510 Z" fill="#fff"/><path d="M418,560 Q450,535 482,560 Q450,574 418,560 Z" fill="#E06A72"/>',
}
def head(skin,shade,hairsvg_back,hairsvg_front,lash,mouth,blink,extra=''):
    return f'''{hairsvg_back}
<ellipse cx="258" cy="430" rx="34" ry="44" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<ellipse cx="642" cy="430" rx="34" ry="44" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<path d="M262,400 C262,255 345,205 450,205 C555,205 638,255 638,400 C638,525 560,600 450,600 C340,600 262,525 262,400 Z" fill="{skin}" stroke="{OL}" stroke-width="8"/>
<path d="M300,470 C320,550 380,585 450,588 C390,575 335,535 300,470 Z" fill="{shade}" opacity=".45"/>
<ellipse cx="335" cy="480" rx="30" ry="18" fill="#F07C6C" opacity=".35"/><ellipse cx="565" cy="480" rx="30" ry="18" fill="#F07C6C" opacity=".35"/>
{hairsvg_front}
<path d="M326,328 Q370,306 412,322" fill="none" stroke="#2A1A12" stroke-width="{11 if lash else 15}" stroke-linecap="round"/>
<path d="M488,322 Q530,306 574,328" fill="none" stroke="#2A1A12" stroke-width="{11 if lash else 15}" stroke-linecap="round"/>
{eyes(lash,blink)}
<path d="M444,462 Q452,474 462,466" fill="none" stroke="{shade}" stroke-width="7" stroke-linecap="round"/>
{MOUTH[mouth]}{extra}'''

def boy(main='#313CA0', main2='#4C59C9', trim='#5EC2EE', pants='#2B3150', mouth=2, blink=False, wave=0.0):
    skin='#D9A07A'; shade='#B97E58'; hair='#231915'; hl='#3E2E26'
    hb=''
    hf=(f'<path d="M252,420 C226,330 248,230 320,186 L306,140 L370,160 C392,112 450,96 500,112 L532,76 L548,128 C612,130 662,180 676,250 L716,244 L684,300 C700,350 680,392 650,420 '
        f'C640,365 618,330 590,310 C560,330 515,334 470,316 C450,342 400,352 352,336 C320,355 290,382 252,420 Z" fill="{hair}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M380,200 C420,170 470,165 510,180 M540,190 C580,195 615,220 632,250 M340,250 C370,225 400,215 430,215" fill="none" stroke="{hl}" stroke-width="9" stroke-linecap="round"/>')
    import math
    # waving arm: shoulder (612,700) -> elbow (720,720) -> hand
    a=math.radians(-60+wave*14); hx=720+150*math.cos(a); hy=720+150*math.sin(a)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1400" width="900" height="1400">
<ellipse cx="450" cy="1345" rx="260" ry="28" fill="#000" opacity=".08"/>
{limb("M400,1000 L392,1255",112,pants)}{limb("M502,1000 L516,1255",112,pants)}
<path d="M318,1262 C318,1222 350,1212 395,1214 C430,1216 445,1238 445,1262 L445,1290 L318,1290 Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M326,1262 L440,1262" stroke="{trim}" stroke-width="12"/><path d="M314,1290 L450,1290 L450,1306 C450,1316 314,1316 314,1306 Z" fill="{main}" stroke="{OL}" stroke-width="6"/>
<path d="M465,1262 C465,1222 497,1212 542,1214 C577,1216 592,1238 592,1262 L592,1290 L465,1290 Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M470,1262 L586,1262" stroke="{trim}" stroke-width="12"/><path d="M460,1290 L598,1290 L598,1306 C598,1316 460,1316 460,1306 Z" fill="{main}" stroke="{OL}" stroke-width="6"/>
<!-- left arm down -->
{limb("M300,700 C268,780 258,860 262,930",92,main)}
<rect x="226" y="920" width="72" height="34" rx="14" fill="{trim}" stroke="{OL}" stroke-width="6"/>
<ellipse cx="262" cy="985" rx="38" ry="42" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<!-- torso -->
<path d="M300,660 C330,630 570,630 600,660 L630,1010 C560,1035 340,1035 270,1010 Z" fill="{main}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>
<path d="M395,640 L505,640 L520,1022 L380,1022 Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
{badge(450,760)}
<path d="M276,975 C340,1000 560,1000 624,975 L630,1010 C560,1035 340,1035 270,1010 Z" fill="{trim}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M350,635 L395,640 L380,760 L330,700 Z" fill="{main2}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M550,635 L505,640 L520,760 L570,700 Z" fill="{main2}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<rect x="300" y="870" width="60" height="14" rx="7" fill="{trim}" stroke="{OL}" stroke-width="5"/>
<!-- neck -->
<path d="M412,585 L412,640 Q450,662 488,640 L488,585 Z" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<!-- waving arm -->
{limb(f"M600,700 L720,720 L{hx:.0f},{hy:.0f}",92,main)}
<g transform="translate({hx:.0f},{hy:.0f}) rotate({wave*14-30})">
<rect x="-36" y="10" width="72" height="34" rx="14" fill="{trim}" stroke="{OL}" stroke-width="6"/>
<path d="M-38,0 C-44,-40 -40,-70 -28,-74 C-16,-78 -14,-58 -14,-46 L-12,-92 C-12,-108 8,-108 8,-92 L10,-50 L14,-96 C14,-112 34,-110 34,-94 L32,-48 L40,-84 C42,-98 60,-94 58,-80 L50,-30 C66,-48 82,-40 74,-24 C62,0 46,20 20,22 C-10,24 -34,20 -38,0 Z" fill="{skin}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
</g>
{head(skin,shade,hb,hf,False,mouth,blink)}
</svg>'''

def girl(main='#313CA0', sleeve='#F3EFE6', tee='#8FD8F0', trim='#F2B636', pants='#2B3150', mouth=2, blink=False, wave=0.0):
    skin='#E0AA82'; shade='#C48B62'; hair='#2A1A14'; hl='#4A3128'
    hb=(f'<path d="M560,190 C640,150 720,170 735,240 C748,300 712,330 726,380 C740,430 700,470 690,500 C700,440 670,400 680,350 C690,300 650,250 600,240 Z" fill="{hair}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
        f'<ellipse cx="575" cy="212" rx="26" ry="18" fill="{trim}" stroke="{OL}" stroke-width="6"/>'
        f'<path d="M268,420 C250,470 262,520 290,545 C280,500 282,460 300,430 Z" fill="{hair}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    hf=(f'<path d="M256,430 C230,300 300,190 450,186 C590,184 668,280 646,430 C632,370 610,320 570,295 C520,330 440,335 380,300 C350,330 300,360 290,440 C280,435 268,432 256,430 Z" fill="{hair}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M330,250 C380,215 440,205 500,212 M540,225 C580,240 610,265 628,300" fill="none" stroke="{hl}" stroke-width="9" stroke-linecap="round"/>'
        f'<circle cx="258" cy="478" r="11" fill="{trim}" stroke="{OL}" stroke-width="5"/><circle cx="642" cy="478" r="11" fill="{trim}" stroke="{OL}" stroke-width="5"/>')
    import math
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1400" width="900" height="1400">
<ellipse cx="450" cy="1345" rx="250" ry="28" fill="#000" opacity=".08"/>
{limb("M405,1000 L398,1250",100,pants)}{limb("M497,1000 L506,1250",100,pants)}
<rect x="346" y="1225" width="104" height="26" rx="8" fill="{pants}" stroke="{OL}" stroke-width="6"/>
<rect x="452" y="1225" width="104" height="26" rx="8" fill="{pants}" stroke="{OL}" stroke-width="6"/>
<path d="M330,1268 C330,1240 360,1236 400,1238 C432,1240 446,1256 446,1276 L446,1296 L330,1296 Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M326,1296 L452,1296 L452,1310 C452,1318 326,1318 326,1310 Z" fill="{main}" stroke="{OL}" stroke-width="6"/><path d="M345,1266 L430,1266" stroke="{trim}" stroke-width="10"/>
<path d="M460,1268 C460,1240 490,1236 530,1238 C562,1240 576,1256 576,1276 L576,1296 L460,1296 Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M456,1296 L582,1296 L582,1310 C582,1318 456,1318 456,1310 Z" fill="{main}" stroke="{OL}" stroke-width="6"/><path d="M475,1266 L560,1266" stroke="{trim}" stroke-width="10"/>
<!-- right arm down (viewer right) -->
{limb("M600,700 C632,780 645,860 640,930",86,sleeve)}
<rect x="604" y="920" width="72" height="30" rx="12" fill="{main}" stroke="{OL}" stroke-width="6"/>
<ellipse cx="640" cy="980" rx="34" ry="40" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<!-- torso -->
<path d="M305,660 C335,632 565,632 595,660 L622,1005 C555,1030 345,1030 278,1005 Z" fill="{main}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>
<path d="M400,640 L500,640 L512,1015 L388,1015 Z" fill="{tee}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M284,970 C345,995 555,995 616,970 L622,1005 C555,1030 345,1030 278,1005 Z" fill="{sleeve}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M290,985 C345,1008 555,1008 610,985" fill="none" stroke="{trim}" stroke-width="7"/>
{badge(565,790,40)}
<circle cx="380" cy="780" r="8" fill="{sleeve}" stroke="{OL}" stroke-width="4"/><circle cx="378" cy="850" r="8" fill="{sleeve}" stroke="{OL}" stroke-width="4"/><circle cx="376" cy="920" r="8" fill="{sleeve}" stroke="{OL}" stroke-width="4"/>
<path d="M358,636 L400,640 L392,720 Z" fill="{sleeve}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>
<path d="M542,636 L500,640 L508,720 Z" fill="{sleeve}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>
<!-- neck -->
<path d="M415,585 L415,642 Q450,660 485,642 L485,585 Z" fill="{skin}" stroke="{OL}" stroke-width="7"/>
<!-- presenting arm (viewer left), palm up -->
{limb(f"M300,700 L225,800 L{150-wave*6:.0f},{765-wave*8:.0f}",86,sleeve)}
{limb(f"M{165-wave*5:.0f},{772-wave*7:.0f} L{146-wave*6:.0f},{763-wave*8:.0f}",88,main)}
<g transform="translate({128-wave*6:.0f},{752-wave*8:.0f}) rotate(-12)">
<path d="M10,-6 C-20,-30 -70,-34 -100,-22 C-116,-14 -110,0 -94,0 C-110,8 -108,22 -90,22 C-100,32 -88,42 -72,38 C-74,48 -60,52 -48,44 C-20,36 4,26 12,10 Z" fill="{skin}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
<path d="M-30,-22 C-40,-50 -12,-58 -4,-34" fill="{skin}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>
</g>
{head(skin,shade,hb,hf,True,mouth,blink)}
</svg>'''
if __name__=='__main__':
    from PIL import Image
    for n,f in (('boy',boy),('girl',girl)):
        cairosvg.svg2png(bytestring=f().encode(),write_to=f'{n}.png',output_width=900)
    c=Image.new('RGB',(1800,1400),(243,245,251))
    for i,n in enumerate(('boy','girl')):
        im=Image.open(f'{n}.png'); c.paste(im,(i*900,0),im)
    c.save('pair.png'); c.resize((900,700)).save('pair_s.jpg')

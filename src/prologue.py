"""Four seconds and a pickup. All positions and lens parameters meet the locked frame at n=288."""
import sys, os, subprocess as sp, hashlib,json
from pathlib import Path
here=Path(__file__).resolve().parents[1]
from cast import *
from PySide6.QtGui import QFontDatabase,QFontInfo
import desktop, cast, draw as renderer
os.chdir(here)
desktop.sheet=sheet
desktop.pointerAt=pointerAt
N=288
def mask_to_image(gray,colour):
    return np.dstack([np.broadcast_to(colour,gray.shape+(3,)),gray]).clip(0,255).astype('uint8')
def glyph(index,letter):
    q=Art(352,352,3)
    f=QFont('Source Han Serif SC')
    f.setWeight(QFont.Weight.Black);f.setPixelSize(276)
    if index==0:print(QFontInfo(f).family(),QFontInfo(f).styleName())
    path=QPainterPath()
    path.addText(QPointF(0,0),f,letter)
    b=path.boundingRect()
    q.p.translate(176,176)
    q.p.scale(245/b.width(),255/b.height())
    q.p.translate(-b.center().x(),-b.center().y())
    q.p.fillPath(path,QBrush(QColor('#ffffff')))
    a=q.finish()[:,:,3].copy()
    g=np.linspace(0,1,len(a),dtype=np.float32)
    x,y=g[None,:],g[:,None]
    n=np.random.default_rng(388+index).standard_normal(a.shape,dtype=np.float32)
    r=cv2.GaussianBlur(n,(0,0),4,.54)
    m=cv2.GaussianBlur(a.astype('f')/255,(0,0),2.5)
    bevel=cv2.Sobel(m,-1,1,0)+cv2.Sobel(m,-1,0,1)
    light=(.52-y)*24+(x-.5)*6+np.sin(8*x-7*y)*3+bevel*19+3.7*n+14*r+cv2.GaussianBlur(n,(0,0),.68,5)*9
    face=mask_to_image(a,light[...,None]+np.float32([251,242,215]))
    image('g%d'%index,face)
    image('d%d'%index,mask_to_image(cv2.GaussianBlur(a,(0,0),7),[255,255,255]))
    image('h%d'%index,mask_to_image(cv2.resize(cv2.GaussianBlur(cv2.resize(a,(264,264)),(0,0),8),(528,528)),[255,255,255]))
def paint():
    # A vermilion copy-editing stroke, drawn with varying nib pressure and dry edges.
    q=Art(550,116,4)
    q.path([(13,91),(57,67,265,22,446,25),(477,27,487,32,463,39),(382,46,312,61,238,76),
            (298,64,376,53,442,53),(475,53,496,58,526,74),(489,63,473,59,421,62),
            (349,65,253,82,219,91),(205,92,194,84,213,78),(263,60,328,47,387,38),(248,50,66,84,13,91)],
            '#f35f38',None)
    q.path([(92,75),(215,44,363,28,432,28)],None,'#fed7a4',.75)
    q.path([(176,46),(309,20,409,16,439,20)],None,'#ee5429',1.4)
    q.path([(266,85),(364,60,438,57,474,65)],None,'#de4925',1.5)
    for x,y,d in [(512,81,1.5),(533,76,3.8),(543,82,1.2),(33,79,1.7),(81,67,1.35)]:
        q.oval(x,y,d,d*.8,'#f96238')
    a=q.finish();u=np.random.default_rng(405).normal(0,1,a.shape[:2]).astype('f')
    a[:,:,:3]=np.clip(a[:,:,:3]+(5*u+cv2.GaussianBlur(u,(0,0),12,.6)*29)[:,:,None],0,255)
    image('stroke',a)
    image('strokeShade',mask_to_image(cv2.GaussianBlur(a[:,:,3],(0,0),9),[255,255,255]))
def background():
    # Grazing light from the upper right, falling across a lightly fibred work surface.
    w,h=2240,1400
    y,x=np.mgrid[:h,:w].astype('f')
    x=x/w;y=y/h
    q=.94*x+.44*y
    def spot(cx,cy,wx,wy):return np.exp(-(((x-cx)/wx)**2+((y-cy)/wy)**2))
    light=spot(.68,.27,.32,.47)
    caustic=spot(.85,-.05,.38,.52)
    wash=(.10*np.cos(31*q)+.06*np.cos(69*q)+.035*np.sin(77*q-.3))*(.25+caustic)
    v=light+wash+.17*spot(.15,.1,.62,.42)+.12*spot(.48,.83,.5,.42)
    b=np.float32([3,26,36])+np.float32([22,100,90])*v[...,None]+np.float32([60,92,68])*caustic[...,None]
    rng=np.random.default_rng(47)
    n=rng.standard_normal((h,w),np.float32)
    b+=(n*2.2+cv2.GaussianBlur(n,(0,0),.63,3)*6)[:,:,None]
    image('deskLight',np.dstack([b,np.full((h,w),255)]).clip(0,255).astype('uint8'))
def prepare():
    load_common();desktop.make_desktop()
    for i,c in enumerate('别删我'):glyph(i,c)
    paint();background()
    q=Art(321,34,6);q.mid(160.5,16,'毕业论文_终版_真终版.txt',19,'#f2f1de',False,UI,312)
    q.finish('sub')
    q=Art(91,34,5);q.mid(45.5,16,'的越狱',20,'#fcdfbf',True,SER,89,2)
    q.finish('tail')
    # Small tell-tale flecks of paper fibre
    q=Art(42,18,4);q.path([(0,13),(14,8,24,13,37,1),(40,5),(31,17,19,15,3,17)],'#fff4d9',None);q.finish('chip')
    q=Art(336,435,3)
    q.box(0,0,336,435,LG(0,0,299,422,'#fffceb','#eee2c7','#adb7aa'))
    q.box(34,0,1,435,'#d29371')
    q.box(37,0,.5,435,'#dfaa93')
    q.box(56,38,225,2,'#344754')
    q.box(56,43,225,.6,'#344754')
    for j in range(19):
        q.box(56,67+16*j,206 if j%6!=5 else 133,4,'#758386')
    q.oval(116,217,52,17,None,'#cc4d35',3)
    q.finish('oldPage')
def title(t):
    # The masthead behaves like a letterpress impression on three separate layers.
    a=smooth(t,0,2.4)
    u=smooth(t,2.22,3.56)
    camera(800,500,1,0,0,0,0,.005,.74)
    for i in range(3):
        f=smooth(t,2.30+i*.093,3.51+i*.093)
        x=234+249*i-15*a-965*f
        y=438-(i-1)*15-12*a-754*f+.5*sin(t*3+i)
        ang=-.067+.012*(i-1)-.48*f
        w=329+6*a
        z=-151*f
        draw('h%d'%i,x+14,y+25,z,w,w,ang,ry=f*.92,alpha=.68,tint='020c18')
        draw('d%d'%i,x+6,y+10,z,w,w,ang,ry=f*.92,alpha=.65,tint='031823')
        for j in range(6,0,-1):
            draw('g%d'%i,x+.63*j,y+1.22*j,z,w,w,ang,ry=f*.92,tint=[(.55,.51,.42),(.79,.78,.73)][j%2])
        draw('g%d'%i,x,y,z,w,w,ang,ry=f*.92)
    a1=smooth(t,2.47,3.66)
    x=609-17*a-1048*a1;y=571-11*a-677*a1
    draw('strokeShade',x+5,y+9,-122*a1,515,109,-.062-.41*a1,alpha=.62,tint='05151b')
    draw('stroke',x,y,-122*a1,515,109,-.062-.41*a1)
    draw('tail',646-13*a-80*a1,663-11*a+200*a1,-122*a1,148,55,-.035-.38*a1,alpha=1-smooth(t,2.198,2.345))
def main(f):
    cast.continuity(0)
    begin();t=f/60
    match=t-4.8

    light=1-smooth(t,2.2,4.27)
    drift=smooth(t,-.5,2.5)
    cx,cy,k,rx,ry,r,foc,ap=key(t,[(0,800,210,3.12,.035,-.022,-.005,72,.0032),
        (2.27,802,204,3.21,.03,-.018,-.018,86,.004),
        (2.45,804,207,3.23,.035,-.03,-.022,80,.0038),
        (3.34,885,275,2.51,.161,.019,.044,102,.007),
        (4.34,888,423,1.755,.123,-.083,-.022,105,.0085),
        (4.8,892,419,1.79,.118,-.088,-.031,99,.009)])
    def lens():camera(cx,cy,k,rx,ry,r,foc,ap,.68,0)
    lens()
    draw('desktop',800,500,-12,2320,1480)
    panel('explorer',177,588,5,610,428,shadow=24)
    panel('bill',1330,453,23,151,115,0,.03,.08,11)
    if light>0:
        camera();draw('deskLight',800,500,0,1600,1000,alpha=light)
        lens()
    X,Y=963,548
    lid=-1.51*smooth(t,3.46,4.19)-.136*spring(t,4.19,20,6)*(1-smooth(t,4.47,4.77))
    shade(X+23,Y+198,1,410,111,.56)
    draw('binBack',X,Y+80,14,322,277);draw('trash',X,Y+260,4,85,34)
    if light>0:
        camera(800,500,1,0,0,0,0,.011,.68)
        for j,(px,py,w) in enumerate(((142,224,17),(870,180,8),(1336,106,12),(801,825,12),(971,877,9),(1540,464,10),(245,769,7),(130,736,17),(1240,907,8),(574,213,10),(722,234,4),(329,217,4))):
            dx=sin(j*.99+t*.83)
            f=smooth(t,2.34,3.85)
            draw('chip',px+dx*17-381*f,py+7*cos(t*2+j)-541*f,112*sin(j*19.7+1.)-175,w,w*.48,.41*j+dx+.272*t+2*f,rx=.78*cos(t*1.9+j*.8),alpha=(.28+.19*dx)*light)
        lens()
    p=key(t,[(0,901,200,79,-.22,.05,.04,.73),(.94,902,197,83,-.186,.02,-.02,.61),
       (1.48,901,200,81,-.19,.07,.02,.68),(1.92,896,187,89,-.275,.115,.08,1.03),
       (2.23,902,197,87,-.153,-.073,-.11,.19),(2.36,902,202,73,-.174,.26,-.05,.035),
       (2.59,904,197,89,-.137,-.08,.12,.55),(2.85,906,204,101,.023,-.19,-.17,.83),
       (3.47,893,270,106,.187,-.28,.17,.88),(4.24,912,365,99,.207,.094,-.07,.22),
       (4.52,914,349,107,.102,.019,-.19,.33),(4.8,914,352,106,.13,0,0,.51)])
    x,y,z,ang,bow,twist,flick=p
    # Lower layer: the marquee springs out only once the pointer makes contact.
    caught=smooth(t,2.35,2.54)
    if caught>0:
        relax=smooth(t,3.38,4.67)
        draw('select',mix(x,918,relax),mix(y,358,relax),31,(158+27*relax)*caught,(206+28*relax)*caught,mix(ang,-.05,relax),alpha=caught)

    if t<3.91:
        title(t)
        lens()
    # The filename travels from the subtitle to the nameplate of the captured file.
    if t<4.405:
        # Rotate the label's pivot to lens space, then put a cubic motion path
        # through it in projected screen coordinates. No stacked labels.
        def rot(a,b,c):
            return np.array([[cos(c),-sin(c),0],[sin(c),cos(c),0],[0,0,1.]])@np.array([[1.,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])@np.array([[cos(b),0,-sin(b)],[0,1.,0],[sin(b),0,cos(b)]])
        v=rot(rx,ry,r)@np.array([886-cx,209-cy,48.])*k
        hub=np.array([800.,500.])
        target=hub+v[:2]/(1-v[2]/2050)
        a=smooth(t,2.69,4.21)
        b=smooth(t,3.82,4.395)
        u=smooth(t,2.57,4.07)
        # The name travels outside the silhouette until it is clear of the fold.
        start=np.array([374-13*drift,673-11*drift])
        pos=np.array([start[0]-50*smooth(t,2.6,3.13)+435*smooth(t,3.205,4.035),
                      mix(start[1],74,smooth(t,2.79,3.49))+9*smooth(t,3.48,3.91)])
        pos=(1-b)*pos+b*target
        az=v[2]*a
        xx,yy=(pos-hub)*(1-az/2050)
        origin=rot(rx*a,ry*a,r*a).T@np.array([xx,yy,az])
        mag=mix(1.71-.39*smooth(t,2.65,3.17),k,smooth(t,3.28,4.21))
        camera(800,500,1,rx*a,ry*a,r*a,foc*k*a,ap/k,.68)
        args=[800+origin[0],500+origin[1],origin[2],321*mag,34*mag,(-.035-.147*sin(u*pi))*(1-a)]
        click=smooth(t,2.35,2.45)
        if click<1:draw('sub',*args,alpha=1-smooth(t,2.416,2.45))
        draw('title',*args,alpha=click)
        lens()
    else:draw('title',886,209,48,321,34)
    if t<4.24:draw('lid',X+144-144*cos(-lid),Y+144*sin(lid),121,316,123,-lid,rx=.08)
    # Loose pencil drafts behind the hero
    leave=smooth(t,2.32,3.52)
    if leave<1:
        for i in (2,1):
            xx=x-3*i+149*leave*(.53+i*.25)
            yy=y+5*i-264*leave*(.83+.24*i)
            draw('oldPage',xx,yy,72-10*i,118,153,ang+.17*i+leave*.56*i,.02,.04,17,tint=(.87,.9,.88),bend=(4,.31,6,6))
            shade(xx+1,yy,76-10*i,218,202,.59,ang+.15*i)
    flutter=spring(t,2.35,29,6)+.58*spring(t,4.18,24,5)
    end=smooth(t,4.34,4.78)
    sheet(x,y,z,ang+.079*flutter*(1-end),bow, mix(twist+.26*flutter,.22*sin(7*match),end),
          mix(flick+.21*flutter+.18*spring(t,1.26,17,4),.51+.24*sin(6*match),end),
          1,-.1,mix(-.09+.1*sin(3*t),.2*sin(5*match),end),0)
    draw('binFront',X,Y+80,116,322,277)
    if t>=4.24:draw('lid',X+144-144*cos(-lid),Y+144*sin(lid),121,316,123,-lid,rx=.08)
    ax,ay,az,a,s=key(t,[(0,926,239,114,-.09,.662),(1.33,924,235,119,-.141,.673),
       (1.75,933,245,125,-.15,.656),(1.99,934,246,127,-.152,.647),
       (2.35,935,150,108,-.055,.664),(2.57,934,151,111,-.051,.692),(2.85,948,156,121,.019,.705),
       (3.47,948,219,132,.114,.896),(4.24,966,311,137,.106,.98),
       (4.52,962,289,138,.043,.98),(4.8,961,293,138,.047,.98)])
    pointerAt(match,ax,ay,az,a,s,pulse(t,2.35,.19))
    return finish()

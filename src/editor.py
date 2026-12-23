from style import *
import re
navy='#141b27';under='#101620';silver='#becde2';red='#ff7167';green='#94e2cb'
def setup():
    global spot
    q=Art(1600,1000,2.25,navy)
    chrome(q,'pursuit.cpp   —   desk-cleaner',('文件','编辑','选择','查看','转到','运行','终端','帮助'))
    q.box(0,40,54,933,'#1d2533');q.box(54,40,244,933,under)
    for i in range(5):
        x=26;y=74+i*61;c=ICE if i==0 else DIM
        if i==0:
            for j in [0,6]:q.box(x-10+j,y-14+j,16,21,'#1d2533',2,c,1.4)
        if i==1:q.oval(x-2,y-2,9,9,None,c,2);q.line(x+5,y+5,x+12,y+13,c,2.1)
        if i==2:
            q.path([(x-6,y-9),(x-6,y+10),(x-6,y-3,x+7,y+3,x+7,y-8)],None,c,1.7)
            for dx,dy in [(-6,-11),(-6,11),(7,-9)]:q.oval(x+dx,y+dy,3,3,'#242834',c,1.5)
        if i==3:q.poly([(18,y-12),(18,y+12),(38,y)],None,c,2)
        if i==4:
            for j in range(4):q.box(15+12*(j%2),y-11+12*(j//2),9,9,None,1,c,1.4)
    q.box(0,50,3,49,BLUE);q.text(72,65,'资源管理器',14,ICE);q.text(246,62,'···',18,ICE)
    for i,s in enumerate(['⌄  DESK-CLEANER','  ›   .cache','  ›   assets','  ⌄   include','       H   cursor.h','       H   trash.h','  ⌄   src','       C   cleanup.cpp','       C   main.cpp','       C   pursuit.cpp','       C   render.cpp','  ›   test','  #   .gitignore','  ◇   CMakeLists.txt','  M   README.md']):
        y=107+i*30
        if i==9:q.box(55,y-15,243,30,'#204970')
        q.text(68,y,s,15 if not i else 16,ICE if i in (0,9) else silver,not i)
    for y,s in [(898,'大纲'),(935,'时间线')]:rule(q,56,y-16,240);q.text(76,y,'›    '+s,15,ICE,True)
    q.box(298,40,1302,44,under)
    for j,s in enumerate(['pursuit.cpp','cursor.h','main.cpp','CMakeLists.txt']):
        x=300+186*j;q.box(x,40,185,44,navy if not j else '#1c2635')
        q.text(x+13,61,'C⁺⁺' if j!=1 else 'H',16,BLUE,True,MON);q.text(x+46,61,s,15,ICE if not j else DIM);q.mid(x+167,60,'×',15,DIM)
    rule(q,300,40,185,BLUE);q.text(319,101,'src   >   pursuit.cpp   >   Pursuit   >   tick ( Frame& )',15,DIM)
    q.poly([(1504,52),(1504,68),(1518,60)],None,green,1.6);q.text(1542,60,'···',22,DIM)
    rule(q,298,122,1302,under)
    code=['#include "cursor.h"','#include "trash.h"','','namespace desktop {','void Pursuit::tick(Frame& frame) {','    const auto dt = frame.elapsed();','    auto& target = frame.focus();','    if (!target.visible()) return;','','    // 跟踪最后一次选中的文件','    pointer.follow(target, dt);','    if (pointer.touches(target)) {','        trash.enqueue(target);','        pointer.release();','        frame.commit();','    }','}  // tick','}  // namespace desktop']
    words={'pointer':BLUE,'frame':BLUE,'trash':BLUE,'target':'#efc18a','Pursuit':green,'elapsed':'#f6dfa8','touches':'#f5e2af','follow':'#fae2a6','release':'#f4e2b0','enqueue':'#f9e5ac','Frame':green,'visible':'#e9db9f','focus':'#f1e5b4','commit':'#f1dc9b','tick':'#f8dea5','const':'#cc9cfa','auto':'#c4a5ff','return':'#ff978e','if':'#e5a3fa','void':'#dc9ff4','namespace':'#dc94f1'}
    for j,s in enumerate(code):
        y=146+j*35
        if j==12:q.box(298,y-16,1194,34,'#243344')
        q.text(360,y,str(19+j),18,ICE if j==12 else '#72859d',False,MON,'r')
        if j in (3,4,11):q.path([(368,y-2),(373,y+3),(378,y-2)],None,DIM,1)
        if j in (7,11):q.oval(315,y,5,5,'#d96358')
        for n in range((len(s)-len(s.lstrip()))//4):q.box(391+n*53,y-17,1,35,'#2d394a')
        x=391
        for w in re.findall(r'//.*|".*?"|#include|\w+|\s+|.',s):
            c=words.get(w,'#849dbc' if w.startswith('//') else '#e6b185' if w.startswith('"') else '#b49cdd' if w.startswith('#') else silver)
            if j==12 and w==';':spot=(x+6.6,y)
            else:x+=q.text(x,y,w,24,c,False,MON)
    q.box(1496,125,103,637,under)
    for j in range(107):
        x=1505+(j%8)*1.43;y=137+j*4.6
        for i in range(3):
            w=4+rand(j+i*84)*17
            if j%6:q.box(x,y,w,2.3,[BLUE,'#619478','#aa8966','#906d9b'][(i+j)%4]);x+=w+1.9
    q.box(1497,179,87,82,'#305781b6');q.box(1587,195,9,145,'#555e6a')
    q.box(297,769,1303,201,under);rule(q,297,769,1303)
    q.text(320,795,'问题           输出           调试控制台          终端',15,silver)
    q.text(1451,794,'×       ⌃       +',17,ICE);q.box(321,814,35,2,BLUE)
    q.text(328,839,'未在工作区检测到问题。',16,DIM)
    q.box(0,970,1600,30,'#174675')
    q.text(20,984,'⑂   main     ↑ 1       ◯  0       △  0',15,WH)
    q.text(1059,984,'行 31，列 31       空格: 4       UTF-8       LF       C++      Debug',15,WH)
    q.finish('code')
    block('semi',';',26,42,24,'#f6e4c8',False,MON,res=6)
    q=Art(1060,128,2)
    q.text(4,17,'⌄   pursuit.cpp    src',17,ICE)
    for j,s in enumerate(["expected ';' after expression","use of undeclared identifier 'pointer'","expected '}' at end of input"]):
        y=51+j*31;q.oval(29,y,7,7,None,red,1.7);q.mid(29,y-1,'×',13,red,True)
        q.text(49,y,s,18,'#e5ebf2',False,MON);q.text(622,y,'clang     [Ln %d, Col %d]'%(31+j,[30,9,1][j]),16,DIM,False,MON)
    q.finish('errors')
    q=Art(401,102,3);q.box(1,1,399,99,'#1f2937',5,'#61728b',1)
    q.text(20,28,"缺少分号  ‘;’",21,'#ff9882',True);q.text(258,28,'C++ (65)',16,DIM,False,MON)
    rule(q,3,55,396);q.text(20,76,'快速修复…      Ctrl + .',16,BLUE);q.finish('hint')
    # Underlines follow the advance of each line, retaining a constant pitch.
    for i,width in enumerate([249,421,425,366,387,0,0,347,395,291,225,189,0]):
        if not width:continue
        q=Art(width,12,4)
        points=[(j*.5,5.7+1.68*sin(.28*j)) for j in range(1,2*width)]
        q.path(points,None,'#cc491626',2.75);q.path(points,None,'#ff8273',1.57)
        q.finish('underline'+str(i))
    for i in range(2):
        q=Art(360,152,4)
        arc=np.linspace(i*pi,(i+1)*pi,751)
        # Silk insulation over a copper core with varying specular bands.
        pts=[(180+(161+2.2*sin(32*a))*cos(a),76+(60+2.9*sin(32*a))*sin(a)) for a in arc]
        copper=LG(10,40,346,127,'#ce3446','#ffc295','#fe5153','#d92d48','#ff9764','#ffedc6','#e54c3d')
        for dy,w,c in [(4,13,'#4b170c16'),(3,10,'#6b201022'),(1,8.8,'#611428'),(0,7.1,'#c42e3c'),(-1,5,copper),(-2.2,1.55,'#b6fff6df')]:
            q.path([(x,y+dy)for x,y in pts],None,c,w)
        q.finish('loop'+str(i))
    q=Art(400,23,4)
    pts=[(j,11+3.1*sin(.463*j))for j in range(400)]
    for dy,w,c in [(3,6,'#6409122a'),(0,5,'#ad1f32'),(0,3.15,'#f05b54'),(-1,1.4,'#ffc49c')]:
        q.path([(x,y+dy)for x,y in pts],None,c,w)
    q.finish('lead')
    q=Art(36,52,6)
    for off,c in [(1.7,'#a14a18'),(.4,'#fbbb4e'),(-.57,'#ffdb81')]:
        q.mid(18,25+off,';',37,c,True,MON)
    q.finish('brassSemi')
def base(t):
    draw('code',800,500,0,1600,1000)
    if t<2.68:draw('semi',*spot,2,26,42)
def play(t,nxt):
    X,Y=spot
    params=key(t,[(0,800,500,1,0,0,0,29,.001),(.82,800,500,1,0,0,0,22,.001),
     (1.87,765,519,1.39,.06,.05,.024,52,.004),(2.42,804,531,1.71,.11,.042,.018,39,.003),
     (3.27,822,487,1.747,.082,.021,-.021,41,.003),(4.19,921,484,1.41,.088,.018,-.038,63,.005),
     (5.22,941,548,1.34,.115,.101,.016,81,.004),(6.08,837,493,1.204,.11,.079,.039,69,.004),
     (6.77,866,452,1.198,.044,-.042,-.027,115,.005),(8,800,500,1,0,0,0,38,.0015)])
    camera(*params,.46+.11*smooth(t,0,.79)-.10*smooth(t,7.02,8))
    rect(800,500,-12,2300,1500,under)
    if t>6.53 and nxt:nxt.base(0)
    u=smooth(t,6.53,7.95)
    if u:plate('code',800,500,1600,1000,1670,-1030,u,5,-.33)
    else:base(t)
    k=1-smooth(t,6.35,6.61)
    if 1.65<t<2.68:
        glow=smooth(t,1.65,2.02);rect(X,Y,3,18,30,'ffb54f',.43*glow)
        draw('semi',X,Y,4,26,42,tint='ffffff')
    if t>=2.68:
        v=smooth(t,2.68,3.62)
        h=sin(pi*v)
        width=24+93*h
        draw('brassSemi',X+279*v,Y-127*h+96*v**3,7+106*h,width,width*1.45,.39*h+2.61*v**3,alpha=1-smooth(v,.81,1))
    if t>3.24 and k:
        n=smooth(t,3.24,3.57)
        rect(X-35,Y,1,90,32,'ff7464',.12*n*k)
        rect(920,890,2,1210,140,under,k)
        draw('errors',854,889,4,1060,128,alpha=n*k)
        for i in range(13):
            h=smooth(t,3.24+abs(i-9)*.082,3.58+abs(i-9)*.083)
            if i in (5,6,12):continue
            w=[249,421,425,366,387,0,0,347,395,291,225,189,0][i]
            x=391+53*(i>=2)+53*(i>=9);y=265.5+i*35
            draw('underline'+str(i),x+w*.5,y,1,w,12,mode=8,extra=(h,0,0,0),alpha=k)
            rect(1594,y-49,7,7,5,red,h*k)
        v=smooth(t,3.4,3.61)*(1-smooth(t,4.98,5.41))
        panel('hint',X-159,Y+84,19,368,93,shadow=18,alpha=v)
    P=jumps(t,[(0,676,531,72,-.12,.24,0),(.35,538,635,77,-.3,.07,0),(.48,524,644,66,-.1,.84,0),
      (1.22,652,473,77,.36,-.21,86),(1.38,667,486,70,.22,.89,0),
      (1.99,X-38,428,63,.36,.04,58),(2.21,X-17,460,56,-.17,.58,0),
      (2.55,X+31,521,62,.47,.84,0),(2.72,X+35,495,72,.32,.17,0),
      (3.29,913,387,93,.13,.04,33),(3.5,937,419,86,-.25,.82,0),
      (4.19,1158,378,101,.13,.12,68),(4.4,1197,424,77,-.27,1.1,0),
      (4.99,1229,400,82,-.22,.12,15),(5.51,1156,394,94,-.31,.28,39),
      (6.1,944,333,91,-.09,.16,107),(6.29,934,343,85,-.19,.97,0),
      (6.94,608,370,126,-.4,-.09,85),(7.5,419,467,166,-.16,-.24,43),(8,474,466,78,.1,.28,0)])
    actor(t,P,.79-.01*smooth(t,7.2,8),[.431,1.34,2.55,2.75,3.45,4.38,5.65,6.27,7.46],.25*pulse(t,2.77,.53))
    A=key(t,[(0,932,474,95,.043),(.66,640,543,97,.2),(1.45,539,480,84,-.23),
        (2.26,569,374,95,.22),(2.69,648,352,91,.16),(3.34,807,450,89,-.08),
        (3.84,975,441,90,.06),(4.33,1086,474,89,.39),(4.62,991,477,94,-.14),
        (5.04,937,465,81,.15),(5.36,963,457,94,-.29),(5.94,896,476,111,.47),
        (6.23,876,478,93,.12),(6.52,871,481,91,.07),(7.15,863,534,148,.53),(8,663,592,92,-.03)])
    x,y,z,r=A
    ox=x+42*cos(r)-55*sin(r);oy=y+55*cos(r)+42*sin(r)
    # The first winding grows out of the actual broken line and recoils with the editor.
    energy=smooth(t,3.78,4.26)*(1-smooth(t,5.95,6.53))
    if energy:
        x0=X+7;y0=Y+14;x1=max(ox,933)+4;y1=oy+5
        dx=x1-x0;dy=y1-y0
        draw('lead',(x0+x1)/2,(y0+y1)/2,z-9,math.hypot(dx,dy),21,math.atan2(dy,dx),mode=15,alpha=energy,
              bend=(.5,0,2*sin(17*t),12*sin(t*9)),extra=(0,0,0,0))
    for front in [False,True]:
        if front:arrow(t,A,[.57,1.47,3.82,4.57,6.11],.94+.08*smooth(t,7.07,8))
        for i in range(3):
            d=smooth(t,4.14+.23*i,4.68+.23*i)
            if not d:continue
            g=smooth(t,6.33+.13*i,6.88+.138*i)
            a=-.235+i*.265+.108*sin(t*6.5+i)
            # The straight sections stay below the glyphs; loops unspool in the margin.
            draw('loop'+str(0 if front else 1),mix(max(ox,933),ox,smooth(t,5.53,6.18))+83*g,oy-21+22*i-59*g,z+(6 if front else -6),(204+8*i)*d*(1-.77*g),84*d*(1-.73*g),a+g*.8,alpha=1-g)

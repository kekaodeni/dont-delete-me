from style import *
import other
def setup():
    # Floating Paint toolbox. The same object is drawn in its berth, handoff, test and chase.
    q=Art(254,326,3)
    q.bevel(0,0,254,326,'#d3d1c9',False,2)
    q.box(5,5,244,36,vx(0,244,'#152d6c','#426798'))
    q.text(16,22,'工具箱',18,WH,True)
    q.bevel(214,10,28,25)
    for c in [-1,1]:q.line(228-c*6,16,228+c*6,28,K,2)
    q.bevel(12,48,229,107,'#a7a9a3',True,2)
    q.box(19,55,215,93,vy(52,98,'#77807e','#c2c7c3'))
    q.box(12,162,230,2,'#94978e');q.box(12,164,230,1,WH)
    for j in range(6):
        x=13+j%3*77;y=171+j//3*72
        q.bevel(x,y,74,69)
        if j==0:q.dash(x+16,y+21,40,26,K,2,4)
        if j==1:
            for n,c in [(14,'#213138'),(10,'#b39e5b'),(4,'#efd688')]:q.line(x+23,y+49,x+52,y+17,c,n)
            q.poly([(x+13,y+57),(x+26,y+52),(x+18,y+43)],K)
        if j==2:q.oval(x+32,y+27,16,16,'#bce7e8',K,3);q.line(x+44,y+40,x+59,y+54,K,6)
        if j==3:q.path([(x+13,y+46),(x+24,y+5,x+48,y+68,x+59,y+21)],None,'#183e4b',3)
        if j==4:q.mid(x+36,y+35,'A',46,'#192544',True,'Georgia')
        if j==5:q.oval(x+37,y+35,23,17,None,K,2)
    q.finish('palette32')
    q=Art(231,87,3)
    for i in range(18):
        q.path([(6,23+i*2),(37,9+i*2,116,47+i*2,222-rand(i)*23,36+i*2)],None,'#b04536'if i%3 else '#ce6042',3)
    q.finish('practice')
    q=Art(203,68,3);mesh(q,0,0,203,68,12,'#bac0bf');q.finish('check32')
    # Rolled steel dish, shallow enough to reveal the paint surface.
    q=Art(253,139,3)
    for dy,w,h,c in [(7,119,57,brushed(5,242)),(1,120,58,brushed(5,242)),(0,113,50,vy(14,90,'#273a47','#c6d5da','#fff9ed'))]:
        q.oval(126,63+dy,w,h,c,'#44545c',1.3)
    q.oval(126,68,111,44,vy(21,90,'#b7c8cd','#efefe8','#fffef5','#d9deda'),'#fefeff',1.4)
    q.path([(47,44),(81,18,182,28,197,44)],None,WH,4)
    q.path([(20,64),(16,90,86,115,139,112)],None,'#fffde4',1.8)
    q.oval(188,64,9,3,WH);q.oval(198,55,3,2,WH)
    q.finish('pan32')
    q=Art(220,98,3)
    for k in (0,1):
        q.path([(7,47+k*2),(10,92+k*2,203,103+k*2,213,47+k*2)],None,'#9186a4ab' if not k else '#e8fffef6',3.3 if not k else 2)
        q.path([(21,39+k*2),(55,10+k*2,142,7+k*2,188,33+k*2)],None,'#acb6c4cc' if not k else '#d9fffffc',2)
    q.finish('meniscus')
    q=Art(72,168,4)
    for x,w in [(36,11)]:
        q.path([(x-2*w,2),(x+w,42,x-2,138,x-w*2,157),(x-w,168,x+w*2,168,x+w*2,158),(x+2,142,x,53,x+w*2,2)],vy(0,167,'#a6bcd0','#fffefa','#ecf6ff'),None)
        q.path([(x-3,2),(x,58,x-2,134,x-w,159)],None,'#ccffffff',1.75)
    q.finish('strand')
    q=Art(480,620,2)
    q.box(0,0,480,620,LG(79,0,404,599,'#e1ddcf','#fffced','#eeeade'))
    q.box(422,4,2,612,'#cfb5a1')
    q.box(290,509,188,77,'#b36654')
    q.finish('reverse32')
    q=Art(480,620,2)
    q.box(0,0,480,620,LG(0,0,436,625,'#96b7c5','#f6ffff','#dce5e4','#ffffff','#e1e9eb'))
    for i in range(19):
        x=11+i*24
        q.path([(x,5),(x-27,188,x+42,314,x-6,582)],None,'#53ffffff',rand(i)*15+.5)
    for i in range(4):q.path([(20,37+i*61),(79,75+i*61,301,233+i*52,436,213+i*48)],None,'#b9ffffff',6)
    q.box(0,0,480,620,None,11,'#f3faff',18)
    q.finish('wet32')
    q=Art(156,201,4)
    rng=np.random.default_rng(89)
    pts=[(15,15),(102,15),(141,54),(141,184),(15,184),(15,15)]
    cloud=[]
    for (x,y),(xx,yy)in zip(pts,pts[1:]):
        for k in range(100):cloud.append((mix(x,xx,k/100)+rng.normal(0,.58),mix(y,yy,k/100)+rng.normal(0,.58)))
    q.poly(cloud,vy(15,170,'#e3edee','#fffef4','#f6fbf1','#e2e8e1'))
    q.path([(22,24),(97,24),(132,58)],None,WH,3)
    q.path([(103,18),(103,53),(139,55)],'#c1d1d6','#acbec3',1.2)
    for i in range(129):
        x=rng.uniform(18,136);y=rng.uniform(57,181)
        q.oval(x,y,rng.uniform(.35,1),1,'#5689a4ac')
    for i in range(14):
        y=66+i*8.13
        q.path([(20,y),(29,y+7,71,y-4,136,y+2)],None,'#45ffffff',2.3)
    for x in [27,42,111,123]:
        drop=rng.uniform(2,9)
        q.path([(x-5,182),(x,182,x-4,184+drop,x,184+drop),(x+6,184+drop,x,182,x+6,182)],'#e1ebea',None)
        q.oval(x,182+drop,1.2,1.8,'#ffffff')
    q.path([(18,181),(46,184,106,180,139,181)],None,'#e7f9ffff',1.6)
    q.finish('print32')
def tin(angle=0):
    x=1311;y=504
    w,h=212,235
    shade(x+16,y+87,20,283,115,.62)
    draw('tinShadow',x+15,y+24,51,w*1.61,h*1.51,angle,alpha=.51,tint='061523')
    draw('tin',x,y,56,w,h,angle)
def eraser(t,x,y,z,s,r=0,held=True):
    draw('rubberShadow',x+7,y+10,z-4,268*s,187*s,r,.02,.11,alpha=.43,tint='16262c')
    draw('rubber',x,y,z,172*s,91*s,r,.02,.11)
    if held:arrow(t,(x+39*s*cos(r)+13*s*sin(r),y+39*s*sin(r)-13*s*cos(r),z+10,r+.11),[.904,1.63,5.63],.93)
def room(t,active):
    rect(800,500,-32,3000,1800,'174f54')
    other.board(t)
    panel('palette32',335,416,10,254,326,shadow=14)
    if not active or t<.908:eraser(t,335,355,14,.776,-.092,False)
    draw('practice',382,687,8,214,87,.012)
    if t>1.52:
        v=smooth(t,1.52,2.04)
        draw('check32',382,688,10,214,79,mode=8,extra=(v,0,0,0))
    shade(844,703,7,302,122,.47)
    draw('pan32',836,678,10,238,131,-.06)
    if 2.288<t<4.036:
        for b in (2.288,2.421,3.394,3.507):
            d=ramp(t,b,b+.439);wave=sin(pi*d)
            if wave>.01:
                r=.46+.54*d if b<3 else .13+.51*d
                draw('meniscus',836+(14 if b>3.45 else -3),676,12,217*r,96*r,-.06,alpha=wave**.72)
    if not active:tin()
def play(t):
    H=995;V=520
    c=key(t,[(0,800,500,1,0,0,0,29,.001),(.83,495,437,1.89,.063,-.064,.018,44,.0037),
        (1.16,458,453,1.942,.086,-.07,.012,55,.0038),(1.6,456,568,1.81,.09,-.09,-.014,42,.0033),
        (2.05,615,599,1.736,.092,-.04,-.042,52,.0028),(2.47,810,601,1.746,.045,.043,-.01,39,.0028),
        (3.16,903,521,1.835,.087,.038,.021,83,.003),(3.88,958,503,1.89,.066,.025,-.01,24,.003),
        (4.29,988,458,1.743,.034,.031,-.02,47,.003),(4.97,997,468,1.578,.016,-.015,.014,37,.0028),
        (5.49,993,493,1.59,.055,.012,.009,35,.0027),(6.46,1034,499,1.787,.026,.015,-.024,37,.002),
        (6.91,1050,462,1.708,.058,.05,-.016,59,.0025),(7.44,1050,396,1.569,.077,.066,-.012,78,.0024),(7.98,1031,442,1.829,.117,.076,.016,69,.0027),
        (8.41,1023,467,2.005,.128,.06,.011,49,.004),(8.95,1039,517,2.48,.185,-.012,-.014,42,.004),
        (9.28,1019,525,2.89,.193,-.06,.014,0,.004),(9.59,995,520,5.47,.26,-.11,.043,-30,.006),
        (9.71,995,520,8.995,.26,-.11,.043,-35,.006)])
    camera(*c,.49+.03*smooth(t,0,.39))
    room(t,True)
    u=smooth(t,5.58,6.72)
    if t>=3.965 and u<1:draw('print32',H,V,3,158,197,-.08,mode=22,extra=(u,0,0,0))
    if u:
        for n in ['abyss','cells','rim']:draw(n,H,V,4,484,280,mode=19,extra=(u,0,0,0))
        for i in range(44):
            j=rand(i+2);d=smooth(t,5.74+.82*j,6.14+.82*j)
            if d:
                xp=H-206+414*j;yp=V+(73+49*d)*(-1 if i%2 else 1)-.1*(xp-H)
                xx=xp+(rand(i+11)-.47)*87*d;yy=yp-25*sin(pi*d)
                w=3+10*rand(i+89);shade(xx+2,yy+3,5,w*2,w,.4)
                draw('crumb',xx,yy,6,w,.4*w,rand(i+19)*pi+4*d)
    # Turn the printed face away from the audience to show the puddle on the reverse.
    P=jumps(t,[(0,820,543,78,-.18,.44,0),(.37,746,468,95,.17,.21,35),
        (.86,743,473,101,.13,.11,0),(1.21,705,493,89,.24,.32,12),(1.76,762,529,87,-.18,.24,2),
        (2.12,825,550,98,.08,.25,25),(2.35,835,653,24,-.012,1.4,0),(2.52,838,654,23,-.045,.49,0),
        (2.985,864,475,124,.21,.11,34),(3.27,888,456,99,.12,.13,0),
        (3.62,962,450,92,-.11,-.15,28),(3.82,H,V,16,-.08,.95,0),(3.989,H,V,14,-.08,.02,0),
        (4.19,H,V,14,-.08,.098,0),(4.53,1102,398,114,.23,.31,41),
        (4.78,1238,330,81,.22,.082,23),(5.08,1222,454,26,-.24,.24,0),
        (5.41,1222,435,26,-.22,.28,0),(5.87,1226,445,29,-.084,.11,0),
        (6.46,1235,377,30,-.14,.12,0),(6.86,1231,380,29,.12,.68,0),
        (7.19,1191,320,103,-.12,.18,23),(7.54,1054,316,113,-.32,.086,22),
        (7.88,994,358,74,.16,1.1,0),(8.17,983,343,98,.06,.21,0),
        (8.54,992,429,61,.21,.31,17),(9.04,996,582,-118,.32,.2,0),(9.24,991,680,-208,.31,.13,0)])
    x,y,z,a,b=P
    flap=sum(spring(t,w)for w in [.37,2.35,3.82,5.08,6.86,7.88])
    hide=4.78<=t<7.19
    if not hide:tin()
    ss=.825+.156*smooth(t,1.81,2.32)
    if t<9.2:
        dive=smooth(t,8.38,9.18)
        # One continuous roll. The shoulder stays down while the back takes the paint.
        turn=-1.165*smooth(t,2.08,2.365)-(pi-1.165)*smooth(t,2.49,2.95)-pi*smooth(t,3.26,3.806)
        settle=smooth(t,2.06,2.29)*(1-smooth(t,2.71,2.99))
        b=mix(b,.082+.16*pulse(t,2.35,.15),settle)
        flap*=1-.84*settle
        if 2.505<t<2.884:
            g=smooth(t,2.505,2.792);neck=smooth(t,2.64,2.84)
            top=min(675,y+3);mid=830+9*g
            draw('strand',mid,(top+678)*.5,17,78*(1-.93*neck),678-top,-.16*g,alpha=.91*(1-neck**4))
            if 2.71<t<2.88:
                q=ramp(t,2.71,2.88)
                draw('bead',831-4*q,580+99*q*q,22,10*sin(pi*q),23*sin(pi*q))
        rx=turn-.08+.18*flap+.73*pulse(t,4.43,.31)
        src=images['page']
        if cos(rx)<0:images['page']=images['wet32']
        sheet(x,y,z,a+.06*flap,b+.16*flap,.13*sin(7*t)+.4*flap,.51+.24*sin(10*t)+flap,ss*(1-.53*dive)*(1-.035*settle),
              rx,.13*sin(5*t),shadow=dive<.26,lip=(75,-85,-V,-H)if dive>.01 else (0,0,0,0))
        images['page']=src
    if hide:tin(.021*spring(t,5.06))
    for i in range(22):
        if i<9:
            q=ramp(t,2.32+.001*i,2.73+.008*i);sx=837+(-1)**i*(69+45*rand(i)*q);sy=670-52*sin(pi*q)*(.38+.62*rand(i+12))
        elif i<15:
            q=ramp(t,2.89+.063*(i-9),3.39+.046*(i-9));sx=844+83*(rand(i+6)-.35)+24*q;sy=537+141*q*q
        else:
            q=ramp(t,3.82,4.2+.15*rand(i));sx=H+(-1)**i*(49+65*q);sy=V+109*(rand(i+5)-.41)-37*sin(pi*q)
        if 0<q<1:
            d=(7+11*rand(i+23))*sin(pi*q)**.48
            draw('bead',sx,sy,76,d,d*(1.61 if 9<=i<15 else 1.07))
    # While the arrow is holding the eraser its tip is constrained to the ferrule.
    if t<.908:
        A=key(t,[(0,907,421,94,-.03),(.29,745,264,121,.48),(.7,397,308,82,.127),(.905,364,342,24,.018)])
        arrow(t,A,[.904],.978-.048*smooth(t,0,.7))
    elif t<8.74:
        E=key(t,[(.908,335,355,14,.776,-.092),(1.02,335,356,14,.78,-.092),(1.26,334,475,97,1.018,.085),
            (1.52,275,680,29,1.031,-.071),(2.04,523,680,31,1.031,-.051),(2.31,602,580,83,1.04,-.13),
            (2.93,640,543,103,1.02,-.21),(3.47,668,574,83,1.02,-.13),(4.04,693,560,78,1.09,-.05),
            (4.64,706,514,84,1.1,-.15),(5.12,688,512,112,1.1,-.26),(5.4,662,513,119,1.118,-.23),
            (5.58,741,543,34,1.134,-.078),(6.72,1176,510,38,1.134,-.111),
            (7.11,1164,614,99,1.04,-.28),(7.58,1184,598,93,1.01,-.22),(8.22,1207,581,97,1.02,-.193),
            (8.74,1195,486,99,1,-.21)])
        eraser(t,*E)
    else:
        d=smooth(t,8.74,9.29)
        if d<1:eraser(t,1195+312*d,486-201*d-77*sin(pi*d),99+211*d,1,-.21+3*d,False)
        A=key(t,[(8.74,1230,465,109,-.1),(9.06,1112,393,128,.12),(9.38,1008,506,54,.08),
                 (9.63,1009,532,-167,.05),(9.75,993,541,-370,.19)])
        ax,ay,az,ar=A;d=smooth(t,9.37,9.73)
        pointerAt(t,ax,ay,az,ar,.93*(1-.97*d),opacity=1-smooth(d,.6,1))
    # At the crossing the torn edge has left the frustum. Use exactly the source
    # crop and matrix from the hole, expanding the physical distance underneath.
    if t>=9.71:
        k=ramp(t,9.71,10);k=k*k*(6-8*k+3*k*k)
        camera(mix(1205/2.25,562,k),mix(961.5/2.25,409,k),mix(8.61,3.03,k),
               mix(.26,-.128,k),mix(-.11,-.117,k),mix(.043,.089,k),mix(-14,71,k),.005,.5)
        fx=mix(484/(1210/2.25)/.957,1,k)
        fy=mix(280/(609/2.25)/.957,1,k)
        draw('grid',800+(fx-1)*(800-1205/2.25),500+(fy-1)*(500-961.5/2.25),0,1600*fx,1000*fy)
        for j in range(4):
            xx=544+j*196
            draw('amt5_'+str(j),xx+(fx-1)*(xx-1205/2.25),557+(fy-1)*(557-961.5/2.25),1,173*fx,46*fy)

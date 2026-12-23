from style import *
import ledger,word
from math import tan
import math
PINE='#104637'
ANCHORS=(365,655,945,1235)
def setup():
    # The row is lifted from the same spreadsheet. Source C8 D8 E8 are individual references.
    low=cv2.resize(ledger.backed,(520,325),interpolation=cv2.INTER_AREA)
    fog=cv2.GaussianBlur(low,(25,25),3.05)
    fog[:,:,:3]=(fog[:,:,:3]*.37+np.array([14,32,27])).astype(np.uint8)
    image('fog',fog)
    for j in range(8):
        col=j if j<4 else [1,1,2,3][j-4]
        sel=j in (4,5);total=col==3
        q=Art(290,396,3)
        cold='#125446' if j!=5 else '#963321'
        letter='CDEFDDDE'[j]
        # Inked rules cut through the continuous ivory plate.
        base=vy(0,396,'#eeeee8','#fffff8','#f7f7ee','#ebece3') if not total else vy(0,396,'#c8e4cf','#f5f9eb','#e0f2e2')
        if sel:base=vy(0,396,'#57c6a2','#a7ecd1','#80d3ab') if j==4 else vy(0,396,'#c66c46','#f1b393','#df9a77')
        q.box(0,0,290,396,base,0,'#889e94',1.8)
        top=vy(0,81,'#f9faf3','#d5d9d1','#b9c0b8') if not sel else vy(0,81,'#1b9065','#00523e')if j==4 else vy(0,81,'#c35332','#923221')
        q.bevel(0,0,290,81,top,sel,2)
        q.line(1,80,288,80,'#748579',1.2)
        q.mid(145,39,letter,43,WH if sel else '#33443e',True,SAN)
        for x in [277,281]:
            q.line(x,27,x,49,'#547267',1.1);q.line(x+1,28,x+1,49,'#83ffffff',.93)
        q.box(0,81,290,78,'#1a715449' if not sel else '#18ffffff')
        q.line(0,158,290,158,'#7b9789',1.15);q.line(0,159,290,159,'#ffffff',.94)
        q.text(145,119,['交通费','住宿费','资料费','小计'][col],29,cold,True,UI,'m',space=3)
        if total:
            q.line(4,81,4,392,'#61967a',2.4)
            q.line(9,81,9,392,'#719780',.85)
        for i in range(18):
            q.box(i*17,387,8,.86,'#748f82')
        if sel:
            q.box(4,4,282,388,None,0,cold,8)
            q.box(9,9,272,378,None,0,'#dffff7',1.7)
            q.box(275,381,15,15,cold,0,WH,1.2)
        ink(q,'field'+str(j),2.36)
    for j in range(2):
        q=Art(1192,95,2.6)
        q.bevel(0,0,1192,95,vy(0,95,'#e7e6dc','#c2c4b9'),False,2)
        q.bevel(16,15,155,65,'#f7f9ef',True,2)
        q.mid(80,46,'F8' if not j else 'E8',36,PINE,True,MON)
        q.poly([(131,42),(151,42),(141,53)],K)
        q.mid(228,46,'ƒx',39,'#215440',True,'Georgia')
        q.bevel(286,15,888,65,'#fffef5',True,2)
        q.text(313,47,'=SUM(C8,',36,'#213b36',True,MON)
        q.text(471,47,'D8' if not j else '#REF!',36,'#08775b' if not j else '#b13c27',True,MON)
        q.text(511+59.4*j,47,',E8)' if not j else ',D8)',36,'#213b36',True,MON)
        q.finish('formula'+str(j))
    q=Art(1192,74,2.7)
    q.bevel(0,0,1192,74,vy(0,74,'#f1f1e7','#caced0'),False,2)
    for i in range(4):
        x=14+44*i
        q.bevel(x,12,42,45)
        q.mid(x+20,33,['|◀','◀','▶','▶|'][i],17,K,True)
    for j,label in reversed(list(enumerate(['差旅明细','经费汇总','发票登记']))):
        x=212+185*j
        q.poly([(x,7),(x+204,7),(x+186,59),(x+17,59)],'#fffef7'if not j else '#c6cbc1','#637269',1.2)
        q.mid(x+102,32,label,22,PINE if not j else '#576560',not j)
        if not j:q.box(x+20,55,165,5,'#287156')
    q.bevel(812,15,359,41,'#eef0e7',True)
    q.bevel(834,15,143,41)
    q.finish('summarybar')
    for i,val in enumerate(['38.00','120.00','24.00','182.00','#REF!']):
        q=Art(264,106,3)
        if i==4:
            q.mid(132,54,val,73,'#941b13',True,MON)
            q.mid(132,52,val,73,'#bd4227',True,MON)
        else:q.mid(132,53,val,56 if i<3 else 58,'#203c36' if i!=3 else PINE,i==3,MON)
        q.finish('number'+str(i))
    for j in range(2):
        q=Art(336,108,3)
        q.bevel(1,1,334,106,'#bbb8ac',j,3)
        q.box(6,6,324,96,vy(6,95,'#fffcf0','#e1ddcf') if not j else vy(6,92,'#9d3720','#d46640'),0,'#605f56',1)
        q.line(103,17,103,91,'#8e8a7c',1)
        q.line(104,17,104,91,'#73ffffff',1)
        q.text(214,53+2*j,'删除整列',42,'#89361f' if not j else WH,True,UI,'m',space=2)
        q.finish('delete'+str(j))
    q=Art(680,26,3)
    q.box(0,0,680,26,vy(0,26,'#073b37','#268477','#b7ffe1','#40ba99','#198877','#0f584c','#173c39'),9,'#254a39',1)
    for x in range(-9,669,14):
        q.path([(x,25),(x+20,17,x+17,4,x+21,0)],None,'#52456851',2.6)
        q.path([(x+3,24),(x+21,16,x+19,4,x+23,0)],None,'#6aa9fcd1',1.83)
    q.box(0,4,680,2,'#aaffffff')
    q.finish('cord')
    q=Art(53,53,3)
    for r,c in [(25,'#143928'),(23,brushed(2,49)),(19,'#264a35'),(16,glow(22,19,26,'#a6ffcf','#064131'))]:
        q.oval(26,26,r,r,c)
    q.finish('socket')
    q=Art(76,52,3)
    for k,dy in enumerate([-19,-14,-7,-3,4,17,9]):
        e=62+rand(k)*11
        pts=[(6,23+1.26*k),(33,20+1.76*k,41,27+dy*.24,e,26+dy)]
        q.path(pts,None,'#3a4636',2.83)
        q.path(pts,None,('#ffc168','#8aedd0','#ecfff3')[k%3],1.41)
        q.oval(e,26+dy,1.7,1.46,'#fff6d7')
    for i,c in enumerate(['#153e30','#4aac83','#67cab1','#bdffe0','#399b78','#156842','#237965','#215748']):
        q.box(4,14+3*i,20,3,c,1.2)
    q.box(10,14,6,24,brushed(10,6),1.3,'#2c5b48',1)
    q.finish('fray')
    q=Art(68,10,4)
    q.path([(1,5),(43,0),(66,4),(58,8),(30,9),(1,5)],vx(0,68,'#5e7e24','#ffd773','#fffad6'),None)
    q.path([(3,5),(51,4),(65,5)],None,'#fffceb',1.32)
    q.finish('chip')
def cable(x,x2,y,z,a,bow,v,alpha=1):
    width=abs(x2-x);length=width/max(.5,cos(a))
    if length<1:return
    for shadow in [1,0]:
        draw('cord',(x+x2)/2,y+shadow*10,z-3*shadow,length,24,a,mode=15,
             bend=(.54,0,v,bow),tint='112620'if shadow else 'ffffff',alpha=alpha*(.27 if shadow else 1))
def flat(t):
    draw('grid',800,500,0,1600,1000)

    show=smooth(t,.82,1.63)
    if show:draw('fog',800,500,2,1600,1000,alpha=show)
    if t<=.996:
        for j in range(4):draw('amt5_'+str(j),544+j*196,557,3,173,46)
def stage(t,P):
    opening=smooth(t,.996,1.85)
    end=smooth(t,8.11,9.23)
    if t<8.11:flat(t)
    else:
        word.static(0)
        for j in range(8):
            d=1 if j>=4 else -1
            u=smooth(t,8.11+abs(j-3.5)*.066,8.94+abs(j-3.5)*.069)
            if u<1:draw('fog',800,62.5+j*125+890*d*u,3+155*sin(pi*u),1600,125.1,-.073*d*u,1.64*d*u,.04*u,mode=13,extra=(0,j/8,1,.125),bend=(53*sin(pi*u),0,2,38*u))
    if not opening or end==1:return
    sel=smooth(t,4.07,4.33)
    drop=ramp(t,5.66,6.24)
    cut=5.97
    err=t>=6.111
    close=smooth(t,6.67,7.245)
    dx=48*(1-opening)
    w=290*opening+196*(1-opening);h=396*opening+268*(1-opening)
    v=500+12.33*(1-opening)
    # Location of the column headers and the elastic share the same coordinate system.
    L=800+dx-1.5*w
    ux=smooth(t,8.17,9.02)
    o=smooth(t,1.36,1.836)
    bell=smooth(t,4.178,4.401)*(1-smooth(t,5.7,5.868))
    if o:
        panel('formula'+str(int(err)),800+ux*125,231-73*bell-780*ux,8+93*sin(pi*ux),
              1192-290*close,95,ux*.11,ux*1.6,.13*ux,shadow=16,alpha=o*(1-smooth(t,4.032,4.16)+smooth(t,5.917,6.06)))
        panel('summarybar',800-ux*131,751+780*ux,8+81*sin(pi*ux),1192-290*close,74,-ux*.13,-ux*1.7,.05*ux,shadow=20,alpha=o)
    if opening:
        for j in [0,2,3,1]:
            if j==1 and drop>=1:continue
            mid=L+w*j+145*close*(1 if not j else -1)
            hdr=j+4 if err and j>1 else j
            if j==1 and t>=4.07:hdr=5 if t>=5.51 else 4
            ux=smooth(t,8.215+.088*j,8.91+.086*j)
            dirn=1 if j==2 else -1
            z=3+12*opening+147*sin(pi*ux);y=v+ux*dirn*822;ang=ux*.244*dirn
            a=ux*dirn*1.64;b=ux*.35
            if j==1:
                y+=-sel*12+drop**2*1012-24*sin(pi*drop)
                z+=sel*36+52*sin(pi*drop)
                ang+=.084*drop-.03*spring(t,4.108)+.047*spring(t,5.594)
                b+=sel*.051+drop*.26;a-=drop*.53
                mid+=4*spring(t,5.64)+11*drop
            if ux<1:
                # The plate unrolls around the actual row 8. Never superimpose two sets of figures.
                if opening<1:
                    bottom=mix(.758,1,opening);top=mix(.575,0,opening)
                    draw('field'+str(hdr),mid,y,z,w+.3,h,mode=10,extra=(1,0,bottom,top))
                else:
                    panel('field'+str(hdr),mid,y,z,w+.3,h,ang,a,b,shadow=7+(sel*20 if j==1 else 0)+23*ux)
                inkOffset=(71.5-(5+j%2)*6.32)*(1-opening)
                iy=66*opening+43.5*(1-opening)
                if j==3:
                    bump=sum(.055*spring(t,u) for u in [2.83,3.17,3.51])+.124*spring(t,6.111)
                    e=t>=6.111;sz=1+bump
                    # Use the column's basis so the error moves with the page through the turn.
                    ax=(11*opening+inkOffset)*cos(b)-iy*sin(a)*sin(b);ay=iy*cos(a)
                    dz=11*sin(b)+66*opening*sin(a)*cos(b)
                    draw('number'+str(3+int(e)),mid+ax*cos(ang)-ay*sin(ang),y+ay*cos(ang)+ax*sin(ang),z+1+dz,
                         264*sz*(.397+.603*opening),106*sz*(.397+.603*opening),ang,a,b)
                    if e and not ux:
                        for k in range(13):
                            rect(mid-w*.5+17-k,y-30+k,z+2,27-2*k,2,'b4442c')
                elif j!=1 or not sel:
                    if j>2:continue
                    p=smooth(t,1.93+.34*(2-j),2.83+.34*(2-j))
                    if p>=1:continue
                    s=(1-.84*p*p)*(.411+.589*opening)
                    wave=sin(pi*p)
                    draw('number'+str(j),mix(mid+inkOffset,1212,p),v+iy-68*wave,z+1+wave*41,264*s,106*s,
                         -.087*wave,alpha=1-smooth(p,.9,1))
    # The green cable is grasped before the column is selected and stays visible across the break.
    if 2.98<=t<6.425:
        x=P[0]+61
        y=P[1]
        dest=1103
        onset=smooth(t,2.98,3.222)
        sx=mix(dest,x,onset)
        radius=48*(.86+.14*onset)*smooth(onset,0,.31)
        if t<cut:
            k=pulse(t,3.52,.28)+1.45*smooth(t,5.767,5.97)
            cable(sx,dest,y,84,0,(5+23*k)*onset,3.8*sin(27*t)*onset,smooth(onset,.06,.48))
            for m in range(4):
                a=((t*1.154+m/4)%1)
                rect(mix(sx,dest,a),y+(5+23*k)*sin(pi*a),87,min(27,(dest-sx)*.07),4,'cbffe7',.85*onset)
        else:
            q=ramp(t,cut,6.34);u=smooth(t,cut,6.34)
            for i,(start,x2,sg) in enumerate([(sx,643,1),(dest,669,-1)]):
                to=mix(x2,start,u);f=sin(pi*q)
                # Shared shear height. The long and short strands have different slopes.
                turn=sg*math.atan2(36,abs(x2-start))*(1-u)-sg*(.387 if i else .583)*f
                yh=y+tan(turn)*(to-start)*.5
                cable(start,to,yh,81,turn,-31*sg*f,16*f,1-u)
                flick=turn+sg*.68*sin(10*q+.04)
                reach=(16+18*smooth(q,.05,.234))*(1-.46*u)
                dir=flick+(pi if i else 0.)
                draw('fray',to+cos(dir)*reach*.6,2*yh-y+sin(dir)*reach*.6,87,
                     2*reach,48*(1-u),dir,alpha=1-u)
            draw('solid',656,595,102,148,94,mode=4,tint='ffeb90',alpha=.69*(1-smooth(q,0,.37)))
            for k in range(9):
                a=(.65+rand(k+3)*1.56)*(1 if k%2 else -1)
                length=6+(56+145*rand(k))*q**.66
                ln=(17+38*rand(k+5))*(1-q)
                xx=656+cos(a)*length; yy=595+sin(a)*length+67*q*q
                draw('chip',xx,yy,103,ln,3+3.57*rand(k),a+.69*q,alpha=(1-q)**1.3,
                     tint='84e1cf'if k%4==0 else 'ffffff')
        for xx in [sx,dest]:
            draw('socket',xx,y,86,radius,radius,alpha=1-smooth(t,cut,6.128))
    if bell:
        down=5.51<=t<5.73;z=97+16*bell-11*down
        x=658;y=221-4*bell+4*down
        panel('delete'+str(int(down)),x,y,z,336,108,shadow=13,alpha=bell)
        for name in ['binBack','binFront']:draw(name,x-112,y+5,z+2,73,65,alpha=bell)
        u=smooth(t,4.92,5.23)*(1-smooth(t,5.512,5.6))
        draw('lid',x-112-4*u,y-18-10*u,z+3,76,30,-.28*u,alpha=bell)
def play(t):
    cam=key(t,[(0,562,409,3.03,-.128,-.117,.089,71,.005),(.82,562,569,1.641,.17,.135,.05,87,.007),
        (1.51,717,516,1.225,.14,.088,.025,63,.004),(2.21,800,497,1.177,.066,-.044,-.017,47,.002),
        (3.56,824,547,1.242,.094,.003,-.011,59,.0025),(4.22,791,451,1.19,.032,.016,.012,58,.0024),
        (5.16,754,447,1.137,.036,.036,.011,65,.0027),(5.61,772,448,1.15,.042,.034,.012,75,.0029),
        (5.99,800,502,1.192,.038,.025,-.004,73,.0023),(6.57,797,510,1.204,.036,.015,-.009,61,.0024),
        (7.27,797,471,1.359,.089,.017,-.027,88,.003),(8.09,800,510,1.292,.063,-.036,-.015,62,.003),
        (8.94,823,518,1.248,.14,.08,.025,91,.006),(10,800,500,1,0,0,0,27,.0015)])
    camera(*cam,.5-.06*smooth(t,9.17,10))
    rect(800,500,-41,2600,1630,'254841')
    P=jumps(t,[(0,554,90,185,-.49,.2,0),(.36,558,397,161,-.31,.04,15),(.68,532,614,99,.24,.12,0),(.77,543,628,71,.18,1.39,0),
       (1.22,644,533,83,.34,.11,82),(1.37,661,542,70,.22,.94,0),
       (1.98,393,462,96,-.27,.23,58),(2.23,372,458,77,-.14,.73,0),(2.68,397,447,85,.21,.13,9),
       (2.97,436,555,82,.73,.44,0),(3.48,787,564,98,1.26,.83,0),(3.93,603,565,94,1.39,-.15,0),
       (4.24,641,562,101,1.43,.17,0),(4.91,650,565,92,1.39,-.18,0),(5.45,659,563,96,1.53,-.11,0),
       (5.55,644,563,93,1.45,1.04,0),(5.88,422,560,97,1.57,.33,12),(6.135,398,563,91,1.6,-.47,0),
       (6.35,297,561,84,1.6,1.31,0),(6.43,315,545,89,1.42,.81,0),(6.65,571,415,136,.55,.02,21),(6.84,717,371,135,.36,1.21,0),
       (7.015,787,397,126,.29,.77,0),(7.25,620,489,97,-.35,.032,19),(7.5,566,584,83,-.12,1.18,0),
       (7.92,598,531,86,.18,.19,22),(8.31,622,583,71,.17,1.13,0),(8.64,965,512,135,.33,.08,80),(9.24,871,524,210,-.16,.3,117),(10,562,438,86,-.22,.12,12)])
    P[1]+=sin(62*t)*2.4*smooth(t,3.03,3.74)*(1-smooth(t,5.81,6.09))
    stage(t,P)
    A=key(t,[(0,302,-108,178,.34),(.55,341,290,101,.18),(.99,341,458,111,.08),
        (1.38,405,474,85,-.32),(1.94,501,319,113,.34),(2.72,583,369,109,.18),
        (3.33,793,358,137,-.04),(3.61,840,337,101,.08),(4.071,651,339,91,.069),
        (4.38,648,331,103,.19),(4.97,544,255,127,.17),(5.29,541,226,141,.06),
        (5.526,548,222,122,.19),(5.67,549,222,126,.181),(6.088,694,306,104,.01),
        (6.526,733,326,113,.062),(6.84,740,320,114,.118),(7.015,811,327,141,.63),
        (7.34,1046,297,179,.74),(7.62,1091,384,92,.41),(7.94,1095,419,93,.1),
        (8.34,1041,425,102,-.03),(8.74,1167,434,167,-.05),(9.48,945,389,129,-.11),(10,932,320,86,0)])
    arrow(t,A,[1.36,4.07,5.52,6.84],.94+.01*smooth(t,9.6,10))
    f=smooth(t,3.05,3.81)*(1-smooth(t,6.115,6.54))
    actor(t,P,.80+.222*f,[.75,1.35,2.21,3.49,4.23,5.55,6.35,6.84,7.5,8.31,9.47],.16*f*sin(19*t),-.16*f,stretch=f)

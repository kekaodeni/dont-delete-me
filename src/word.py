from coast import *
bodyfont='Source Han Serif SC'
bodyink='#142a37';steel='#244d6e'
para=['　　为检验海面在不同环境中的稳定性，本文选取近岸三处观测点，对连续七日内的水位、风速及能见度进行同步记录。图中帆船停泊于外堤以南，船首固定，未发现明显位移。','　　由图可见，潮线与水平基准重合，海面平静。值得注意的是，虽然观测记录的页数在持续增加，但海面本身始终未受影响。','　　每隔十五分钟记录一次水位，保留小数点后两位。将第一份观测记录与最终记录进行比较，校对图像位置后再作分析。','　　当图像与正文的相对位置发生变化时，重复上述实验。全部观测结果均以原始数据为准，图中标尺长度与观测方向保持不变。','　　根据岸边验潮仪的读数，观测区间内并未出现异常变化。将相邻两次观测所得的结果进行比较，差值均在仪器误差范围内。','　　取三处测点的平均值作为最终记录，附录中保留全部手写表格。若因版式修订导致图号改变，应同时核对目录和文内交叉引用。','　　本章所述结论基于无风条件。排除船舶通行造成的短时扰动后，水面反射清晰，灯塔、帆船及浮标的倒影均可辨认。']
def split(s,n):
    a=[]
    while s:
        k=n
        if len(s)>k and s[k] in '，。、。：）；':k-=1
        a.append(s[:k]);s=s[k:]
    return a
def page(q,w,h,offset=0):
    q.box(0,0,w,h,LG(0,0,w,h,'#faf9f3','#fffefa','#f3f0e7'))
    q.box(0,0,9,h,vx(0,9,'#d7d7cf','#fffefb'))
    q.box(0,h-4,w,4,vy(h-4,4,'#c8c7c0','#828a87'))
    q.box(0,0,w,1,WH)
    q.line(76,79,w-76,79,bodyink,1.1)
    q.line(76,83,w-76,83,bodyink,.6)
    q.text(80,58,'毕业论文    /    海岸与海洋观测',16,steel,False,bodyfont)
    q.text(w-80,58,'第 三 章      ·      %02d'%(17+offset),16,steel,False,bodyfont,'r')
    for x,d in [(54,1),(w-54,-1)]:
        q.line(x,103,x+d*16,103,'#a3aaa6',1);q.line(x+d*16,103,x+d*16,119,'#a3aaa6',1)
def setup():
    landscape()
    q=Art(1600,1000,2)
    title(q,'毕业论文_终版_真终版.doc   -   文字排版','#203e72','文件(F) 编辑(E) 视图(V) 插入(I) 格式(O) 工具(T) 表格(A) 窗口(W) 帮助(H)',1)
    q.box(4,104,1592,842,vy(104,834,'#6b8091','#475966'))
    q.bevel(4,106,1568,35,'#cbcec9',True);q.box(308,111,984,24,'#fffbf0')
    q.box(31,145,28,790,'#eeeae1')
    for i in range(125):
        x=228+i*9.25
        q.line(x,134,x,128 if i%5 else 118,K,.9)
        if i%5==0:q.text(x+3,119,str(i//5),11,K,False,MON)
        if i<85:
            y=146+i*9.3;q.box(46 if i%5 else 40,y,11 if i%5 else 17,1,K)
            if i%5==0:q.text(33,y+6,str(i//5),10,K,False,MON)
    for x in [317,1280]:q.poly([(x,124),(x-7,133),(x-7,139),(x+7,139),(x+7,133)],'#cbd6df',NA,1)
    q.bevel(1570,107,25,814,'#dfe3df',True);q.bevel(1570,113,25,25);q.bevel(1570,310,25,172)
    q.bevel(23,917,1544,28,'#ebeee7',True);q.bevel(77,917,550,28)
    for x,w,k in [(9,259,''),(273,353,'第 3 节     第 11 行     第 6 列'),(632,294,'中文（中国）'),(932,379,'修订           改写          扩展'),(1318,272,'页面视图      100%')]:
        q.bevel(x,954,w,36,BG,True);q.text(x+10,971,k,16)
    pixels=q.finish();image('editor',pixels);image('foot',pixels[1832:,:,:])
    q=Art(1132,1100,2.18)
    page(q,1132,1100)
    q.text(84,148,'3.1   海面静稳性观测',41,bodyink,True,bodyfont)
    q.text(1048,150,'近岸样区   /   夏季',17,steel,False,bodyfont,'r')
    q.line(84,189,1046,189,'#b2b7b7',1.1)
    q.finish('folio')
    q=Art(504,361,3)
    q.box(1,1,502,359,'#fffef9',0,'#c1bcae',.9)
    q.mid(252,334,'图 3–1　 无风状态下的海面（浪高 0.00 m）',18,bodyink,False,bodyfont)
    q.finish('mat')
    q=Art(504,315,3);q.dash(8,8,488,299,NA,1.1,2)
    for x in [8,252,496]:
        for y in [8,157,307]:
            if x!=252 or y!=157:q.box(x-5,y-5,10,10,WH,0,NA,1.65)
    q.finish('grips')
    q=Art(257,49,3);q.bevel(0,0,257,49,'#fffde1')
    q.mid(128,23,'水平移动    1.00 mm',21,'#243850',True)
    q.finish('mill')
    for i in range(4):
        q=Art(862,1100,1.73);page(q,862,1100,i+1)
        q.text(82,138,['3.2   测点与潮位','3.3   水位变化分析','3.4   海浪观测记录','3.5   本章小结'][i],28,bodyink,True,bodyfont)
        lines=sum([split(para[(i+j)%7],34) for j in range(10)],[])
        for n,s in enumerate(lines[:24]):
            y=189+n*34
            if 9<=n<=13:
                if n==9:
                    q.line(81,y-7,788,y-7,bodyink,1.8);q.line(81,y+28,788,y+28,bodyink,.8)
                    q.line(81,y+139,788,y+139,bodyink,1.8)
                    for a,text in enumerate(['测点','风速 / m·s⁻¹','水温 / ℃','浪高 / m']):
                        x=171+a*172;q.mid(x,y+11,text,17,bodyink,False,bodyfont)
                        for b in range(3):q.mid(x,y+46+b*33,['0'+str(b+1),'0.00','2%d.%d'%(4+i,7-b),'0.00'][a],18,bodyink,False,MON)
            else:q.text(84,y,s,20,bodyink,False,bodyfont,maxw=699)
        q.line(80,1012,783,1012,bodyink,1.1);q.mid(432,1048,'—   %d   —'%(18+i),19,bodyink,False,bodyfont)
        q.finish('leaf'+str(i))
    for i in range(9):
        block('pg'+str(i),'第 17 页    /    共 %d 页'%[32,33,34,36,41,63,94,167,512][i],232,32,17,bodyink,False,align='l')
    global tail_x
    # Keep line breaking deterministic at the anchored object.
    text=['　　为检验近岸水体在无风环境中的稳定性，','本文选取外堤以南的三个测点，分别记录潮位、','风速及能见度。观测期间，帆船停泊于浮标','西侧，船首固定，航向未见明显改变。','　　由图可见，观测区水面始终保持平静。','倒影轮廓清晰，浪高读数为零。真实的海面','不因图像在页面中的位置变化而发生变化。','　　实验过程中，所有图片均使用原始尺寸，','内容与正文之间的距离以毫米为单位。']+sum([split(para[(i+2)%7],41)for i in range(12)],[])
    for j,s in enumerate(text[:31]):
        w=469 if j<9 else 979;q=Art(w,41,2.75)
        advance=q.text(2,19,s if j!=4 else s[:-2],22,bodyink,False,bodyfont,maxw=w-12 if j!=4 else w-57)
        if j==4:tail_x=317+2+min(advance,w-57)+26
        q.finish('row'+str(j))
    q=Art(52,41,2.75);q.text(0,19,'静。',22,bodyink,False,bodyfont);q.finish('orphan')
    q=Art(990,45,2)
    q.box(0,0,990,45,vy(0,45,'#faf8ed','#fdfbf5','#eff0e7'))
    q.box(0,43,990,2,'#c8c4bc');q.finish('strip')
    q=Art(41,41,4);q.oval(20,20,15,15,'#254972');q.mid(20,18,'⚓',18,WH,False,'Segoe UI Symbol');q.finish('anchor')
    q=Art(65,65,4)
    q.oval(32,32,26,26,None,'#437eaa',2);q.oval(32,32,23,23,None,'#d6fbfbff',1)
    q.finish('contact')
    q=Art(60,42,4)
    q.box(0,2,59,38,vy(0,37,'#ffeaa8','#f8d387'),2,'#c7923d',.65)
    q.box(2,3,55,1,'#fff8da');q.finish('tagWord')
def photo(t):
    u=smooth(t,2.17,2.52);x=1050-5.4*u
    panel('mat',x,542,13,504,361,shadow=6)
    draw('sea',x,519,14,484,295)
    active=smooth(t,1.29,1.43)*(1-smooth(t,4.23,4.44))
    if active:
        draw('grips',x,519,16,504,315,alpha=active)
        draw('anchor',294,396,16,31,31,alpha=active)
        # Contact cue is tied to the actual image handle, above the copy.
        r=smooth(t,1.98,2.57)
        if 0<r<1:
            scale=22+71*r
            draw('contact',x-246,367,18,scale,scale,alpha=sin(pi*r)**.66)
            rect(x-246,367,19,12,12,'2e658e',sin(pi*r))
    p=smooth(t,2.26,2.48)*(1-smooth(t,3.81,4.07))
    if p>0:
        panel('mill',958,311,27,244,46,shadow=6,alpha=p)
def desk(t):
    draw('editor',800,500,0,1600,1000)
    draw('pg'+str(int(8*smooth(t,3.45,8.98))),133,972,2,232,32)
def static(t):
    desk(t)
    # A page with hanging punctuation under a fixed illustration.
    panel('folio',800,706,4,1132,1100,shadow=10)
    for i in range(14):line(i,0)
    photo(t)

    footer(0)

def footer(t):
    draw('foot',800,958,9,1600,84)
    draw('pg'+str(int(8*smooth(t,3.45,8.98))),133,972,12,232,32)
def line(i,t):
    # Reflow propagates down the real source lines rather than replacing them with particles.
    d=3.832+.021*abs(4-i);x=317
    w=469 if i<9 else 979
    yo=392+38*i+(18 if i>=9 else 0)
    step=smooth(t,d,d+.237) if i>4 else 0
    y=yo+step*38
    lift=smooth(t,4.73+.071*abs(i-5),5.69+.063*abs(i-5))
    flight=ramp(t,5.31+.11*i,7.83+.113*i)
    # Below the fold, line boxes gather and lift into the crest.
    exit=smooth(t,10.56,11.61)
    arc=sin(pi*flight)
    if flight==1 or exit==1:return
    k=1+.21*arc
    x=x+w/2-165*arc+460*flight**3
    y=y+lift*(34+7*sin(i))-(396+13*i)*arc-745*flight**3
    z=7+lift*(23+3*i)+arc*134
    rot=-.09*lift+(.61-.013*i)*arc-.37*flight
    bend=(lift*(39+108*arc),2,4*flight+1.1,-lift*(59+187*arc))
    if lift:
        shade(x+14,y+16,z-16,w*k*1.43,87,.44*lift,rot)
        draw('strip',x,y,z-1,(w+18)*k,46*k,rot,rx=.068*lift,ry=-arc*.326,mode=13,extra=(0,0,1,1),bend=bend,alpha=lift*(1-exit))
    draw('row'+str(i),x,y,z,w*k,41*k,rot,rx=.068*lift,ry=-arc*.326,mode=14,extra=(0,0,1,1),bend=bend,alpha=1-exit)
    if i==4:
        u=smooth(t,3.91,4.19)
        if t<5.86:
            tx=mix(tail_x,345,smooth(t,3.957,4.229));ty=544+38*smooth(t,3.91,4.045)+5*spring(t,4.229,29,7)+lift*58
            tz=7+sin(pi*u)*15+arc*100
            hold=smooth(t,2.63,2.97)*(1-smooth(t,4.38,4.7))
            pivot=.1*sin(pi*u)-lift*.18
            if hold:
                draw('tagWord',tx-5,ty,tz-.1,51,35,pivot,alpha=.91*hold)
            draw('orphan',tx,ty,tz,52,41,pivot,alpha=1-smooth(t,5.44,5.86))
def pagewave(t,front):
    # Nested leaves, unrolling in two successive banks. A page head follows the page in front.
    for i in range(13):
        if front!=(i>=10):continue
        t0=4.63+.235*i
        u=ramp(t,t0,t0+2.82)
        if u<=0:continue
        q=smooth(u,0,1)
        # Pendular overshoot is damped once paper meets the stack.
        d=smooth(t,10.54+.049*i,12.21+.053*i)
        if d>=1:continue
        s=.64+.068*(i%3)
        a=sin(pi*q)
        x=mix(231,261+36*i,q)+a*(174*sin(i*.31)+52)+d*(1640+34*i)
        floor=638+14*i
        y=mix(1592+39*(i%3),floor,q)-a*(427+56*sin(.71*i))+d*406
        r=mix(-.32,-.33+.051*i,q)+a*(.47*sin(i*.392)-.55)+1.45*d
        z=17+i*7.1+a*77+d*70
        x+=14*spring(t,t0+2.76,18,3)
        y+=31*spring(t,t0+2.73,15,3)
        ry=.28*sin(.81*i)*a+.033*(i-6)
        rx=-.049-.22*a-.35*d
        bend=(36+16*sin(i),.21+2.23*a,11+24*a,31*cos(i))
        shade(x+40,y+48,z-23,877*s,1390*s,.68,r)
        draw('solid',x+14,y+17,z-9,868*s,1109*s,r,rx,ry,17,.204,'28251e',bend=bend)
        for n in range(2,0,-1):
            draw('solid',x+2*n,y+3*n,z-n*2,862*s,1100*s,r,rx,ry,17,1,'c6c7c0' if n==1 else '969c9d',bend=bend)
        draw('leaf'+str(i%4),x,y,z,862*s,1100*s,r,rx,ry,17,bend=bend)
def static_start(t,transfer):
    # The document folds into a transferring page above a recessed queue.
    if t<11.61:desk(t)
    else:
        if transfer:transfer.back(t-14)
        prog=smooth(t,11.61,13.51)
        if prog<1:
            draw('editor',800,500-975*prog,-3*prog,1600,1000,.047*prog,rx=-1.26*prog,ry=-.11*prog,mode=20,bend=(33*prog,.998*prog,14*prog,0))
    if t<12.36:
        panel('folio',800,706,4,1132,1100,shadow=10)
    else:
        v=smooth(t,12.36,13.99)
        k=1-.945*v;x=800-448*v;y=706-376*v
        draw('folio',x,y,12+119*sin(pi*v),1132*k,1100*k,-.35*sin(pi*v),-.56*sin(pi*v),.36*sin(pi*v),17,alpha=1-smooth(v,.95,1),bend=(75*sin(pi*v),1.47*sin(pi*v),-67*sin(pi*v),0))
def play(t,transfer):
    params=key(t,[(0,800,500,1,0,0,0,27,.0015),(.77,800,500,1,0,0,0,27,.0015),
        (1.68,805,473,1.359,.061,-.011,.012,41,.0035),
        (2.23,831,468,1.839,.064,-.05,-.021,45,.003),(2.69,830,471,1.844,.064,-.05,-.021,45,.003),(3.38,813,481,1.719,.081,-.05,-.021,43,.003),
        (4.16,672,508,1.451,.021,-.053,-.016,37,.003),
        (5.36,744,479,1.222,.114,.085,.038,46,.004),
        (6.63,792,506,1.15,.132,.137,.057,99,.0045),
        (7.83,806,479,1.074,.094,.057,.015,134,.0036),
        (8.94,827,489,1.143,.113,.019,-.02,125,.003),
        (9.89,873,526,1.198,.045,-.041,-.031,100,.003),
        (10.85,1014,491,1.516,.049,-.06,-.023,40,.0035),
        (11.47,1019,494,1.544,.047,-.058,-.019,39,.0035),
        (12.34,893,518,1.26,.09,-.024,-.038,66,.004),
        (13.26,792,499,1.132,.064,.03,.026,46,.004),
        (14,800,500,1,0,0,0,38,.0015)])
    camera(*params,.44)
    rect(800,500,-75,2570,1860,'516575')
    static_start(t,transfer)
    if t<11.67:
        for i in range(14 if t<4.88 else 31):line(i,t)
    if t<11.61:footer(t)
    pagewave(t,False)
    A=key(t,[(0,932,320,86,0),(.64,527,362,84,.12),(1.23,458,561,94,-.178),
        (1.94,586,669,99,.21),(2.45,557,600,96,.12),(3.33,554,586,88,-.04),
        (3.81,699,610,85,-.17),(4.38,414,609,62,.11),(4.87,376,601,53,.09),
        (5.39,530,496,82,-.37),(5.96,578,433,96,.22),(6.29,532,344,129,-.09),
        (6.85,619,278,157,.56),(7.39,671,407,166,-.21),(7.82,602,388,172,.43),
        (8.43,543,323,172,-.17),(8.98,686,515,175,.72),(9.79,726,664,135,.58),
        (10.92,582,599,165,-.04),(11.68,656,534,113,.23),(12.18,515,492,146,-.281),
        (12.87,697,320,130,.21),(13.49,541,477,85,.28),(14,479,405,69,.05)])
    if t>=.69:arrow(t,A,[.72,2.42,4.69,4.85,7.8,12.59])
    pagewave(t,True)
    if t<12.33:photo(t)
    else:
        v=smooth(t,12.33,13.43)
        if v<1:
            k=1-v
            draw('mat',1045-498*v,542-107*v,56,504*k,361*k,-.53*v,ry=.96*v)
            draw('sea',1045-498*v,519-84*v,58,484*k,295*k,-.53*v,ry=.96*v)
    if t<.69:arrow(t,A,[.72])
    P=jumps(t,[(0,562,438,86,-.22,.12,0),(.37,516,573,66,.21,1.06,0),
       (.91,683,417,78,.23,-.18,91),(1.29,740,428,70,.1,.32,0),
       (1.64,742,430,66,-.04,.19,0),(2.12,765,421,60,-.076,.55,0),
       (2.52,746,411,72,.084,-.33,0),(2.76,741,423,70,-.17,-.06,0),
       (3.27,722,424,71,-.17,.06,0),(3.83,721,418,64,.049,.13,0),
       (4.34,730,412,64,.15,.36,0),(4.82,731,426,58,.22,1.16,0),
       (5.47,949,291,83,.35,-.16,57),(5.59,969,309,75,.15,1.07,0),
       (6.23,1111,305,87,.281,.07,73),(6.49,1139,302,60,-.13,.27,0),
       (7.12,1132,297,74,-.26,-.11,16),(7.68,1145,303,64,-.08,.58,0),
       (8.57,1187,286,95,.08,.21,68),(8.86,1193,304,64,-.26,1.11,0),
       (9.42,1138,292,63,-.22,.16,23),(10.31,1149,295,70,-.08,.22,0),
       (11.12,1140,296,70,-.14,.16,0),(11.69,1147,307,68,.22,.81,0),
       (12.29,1315,444,156,.43,-.33,62),(12.93,1077,607,141,.33,.37,12),
       (13.41,795,458,124,-.17,.09,64),(14,604,436,79,-.15,.31,0)])
    actor(t,P,.8-.090*smooth(t,4.83,5.5),[.36,1.34,2.51,4.22,5.54,6.24,7.89,8.81,9.67,12.8],
        .18*pulse(t,2.41,.54),.29*pulse(t,2.49,.31))

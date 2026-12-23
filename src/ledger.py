from style import *
pine='#125643';ink='#243935';mint='#1f805b'
def setup():
    q=Art(1600,1000,2.25)
    title(q,'沿岸观测_经费报销.xls   -   工作簿','#104e3c','文件(F) 编辑(E) 视图(V) 插入(I) 格式(O) 工具(T) 数据(D) 窗口(W) 帮助(H)',0)
    q.bevel(7,106,160,33,'#fafbf6',True);q.poly([(146,120),(155,120),(150,127)],K)
    q.mid(198,122,'×',23,RED,True);q.mid(231,122,'✓',19,pine,True);q.mid(265,122,'ƒx',20,NA,True,'Georgia')
    q.bevel(287,106,1302,33,WH,True)
    q.box(5,143,1590,760,'#f9fbf5')
    q.bevel(5,143,59,39)
    q.poly([(35,175),(56,150),(56,175)],'#7a837d')
    for j in range(8):
        x=64+j*196; w=min(196,1567-x)
        q.bevel(x,143,w,39,vy(143,39,'#f4f3ec','#c2c6be'))
        q.mid(x+w/2,162,chr(65+j),20,ink,True,SAN)
        q.box(x-1,182,1.1,722,'#b6c5b9')
    for j in range(15):
        y=182+j*50
        q.bevel(5,y,59,50,'#d4d7ce');q.mid(34,y+24,str(j+1),18,ink,False,SAN)
        q.box(64,y-1,1503,1.2,'#a3b5ac')
    q.box(64,182,1372,49,'#e2ede5');q.box(64,182,7,49,pine)
    q.text(89,206,'近岸观测站     /     差旅费报销明细',23,pine,True)
    q.text(1511,206,'项目编号   OS–0624     ·     单位   人民币元',16,pine,False,UI,'r')
    q.box(64,232,1372,50,pine)
    for j,k in enumerate('日期 摘要 交通费 住宿费 资料费 小计 审核'.split()):
        x=64+196*j;q.mid(x+89,256,k,19,'#f7fff8',True);q.bevel(x+166,247,18,18,'#dde4de')
        q.poly([(x+170,254),(x+180,254),(x+175,259)],pine)
    data=['港口踏勘','浮标布设','潮位测量','样品采集','海图复印','照片冲印','论文装订','返回学校']
    flags=['已核','已核','已核','待补票','已核','已核','待补票','已核']
    rows=[(26,180,0),(52,180,35),(96,180,0),(16,180,48),(0,0,36),(38,120,24),(0,0,268),(195,0,0)]
    for i,(a,b,c) in enumerate(rows):
        y=307+i*50;q.text(235,y,'06 / %02d'%(17+i),20,ink,False,MON,'r');q.text(281,y,data[i],19,ink)
        q.mid(1338,y,flags[i],18,mint if flags[i]=='已核' else '#ab5121')
        for j,n in enumerate([a,b,c,a+b+c]):
            block('amt%d_%d'%(i,j),('%0.2f'%n if n else '—'),173,46,23,pine if j==3 else ink,j==3,MON,align='r')
    for i,(a,b,c) in enumerate(rows):
        for j,n in enumerate([a,b,c,a+b+c]):
            if i==5:continue
            q.text(631+j*196,306+i*50,('%0.2f'%n if n else '—'),23,pine if j==3 else ink,j==3,MON,'r')
    q.box(64,682,1372,50,'#e3f0e8');q.box(64,681,1372,2,pine);q.box(64,729,1372,2,pine)
    q.text(1217,707,'%.2f'%sum(sum(k)for k in rows),23,pine,True,MON,'r')
    q.text(87,707,'合  计',21,pine,True)
    for j in range(3):q.text(629+j*196,707,'%.2f'%sum(k[j]for k in rows),23,pine,True,MON,'r')
    q.text(82,760,'备注    第 6、9 行单据需补交原件。',16,'#536c62')
    q.text(86,810,'制表人',17,ink);q.box(156,822,195,1,ink);q.text(479,810,'复核人',17,ink);q.box(554,822,195,1,ink)
    q.bevel(1567,143,27,770,CI,True);q.bevel(1567,176,27,299);q.bevel(1567,888,27,25)
    q.box(5,905,1562,45,BG)
    for i,s in enumerate(['|◀','◀','▶','▶|']):q.bevel(8+33*i,913,32,26);q.mid(24+33*i,925,s,11,K)
    for i,s in reversed(list(enumerate(['差旅明细','经费汇总','发票登记','备份']))):
        x=144+128*i;q.poly([(x,908),(x+150,908),(x+130,944),(x+19,944)],'#fafbf5' if not i else '#c3c6be','#69756c',1)
        q.mid(x+75,925,s,16,pine if not i else K,i==0)
    q.bevel(801,911,789,27,'#eaeae2',True);q.bevel(824,911,421,27)
    for x,w,s in [(9,747,'就绪'),(760,389,'自动计算'),(1158,270,'数字格式     货币'),(1433,156,'NUM')]:
        q.bevel(x,957,w,33,BG,True);q.text(x+14,973,s,16)
    gridimage=q.finish()
    global backed
    backed=gridimage.copy()
    image('grid',gridimage)
    for k,st in enumerate(['=SUM(F3:F10)','=SUM(#REF!)','']):
        block('fx'+str(k),st,373,26,21,pine if not k else '#973823',True,MON,align='l')
    for k,st in enumerate(['F11','F3:F10']):block('name'+str(k),st,124,29,19,ink,True,MON,align='l')
    q=Art(196,50,4);q.box(0,0,196,50,'#fff8e6')
    q.box(1,1,194,48,None,0,pine,2.3)
    q.poly([(3,3),(20,3),(3,20)],'#a83920');q.mid(99,24,'#REF!',32,'#932c28',True,MON)
    q.box(190,44,6,6,mint);tile=q.finish();image('ref',tile)
    global error_tile
    error_tile=tile
    # Flatten numbers into a preview plane for the hole.
    c=gridimage.copy()
    c[1535:1647,2349:2790]=cv2.resize(tile,(441,112),interpolation=cv2.INTER_AREA)
    image('split',c)
    q=Art(232,44,3);q.bevel(0,0,232,44,'#fffde4');q.poly([(25,9),(39,32),(11,32)],'#ebbe51','#684417')
    q.mid(25,24,'!',14,ink,True);q.text(51,21,'单元格引用无效',19,K);q.finish('invalid')
    block('total','=SUM(F3:F10)',188,45,22,pine,True,MON)
    # Contour of the torn lip seen from below the drawing surface.
    q=Art(1600,820,1.7)
    edge=[(x,480+48*sin(x*.007)+31*sin(x*.012)+11*sin(x*.09)+9*rand(x))for x in range(0,1601,2)]
    q.poly([(0,0),(1600,0)]+edge[::-1],vy(320,284,'#061422','#163140','#435762'));q.path(edge,None,'#d0caba',6)
    for i in range(330):
        x,y=edge[int(rand(i)*790)]
        q.line(x,y-3,x-8+rand(i+17)*13,y+rand(i+16)*13,'#cfdfd7',.8)
    q.finish('lip')
def grid(t,pull,error):
    # Keep the formula fields separate from the sheet.
    draw('grid',800,500,0,1600,1000,mode=12,extra=(0,0,1,1),bend=(pull,23*error,13*t,0))
    draw('name'+str(int(3.58<t<6.47)),76,123,1,124,29)
    draw('fx'+str(1 if t>=6.64 else 0 if t>=3.56 else 2),480,123,1,373,26)
    if t<6.64:
        rect(1142,707,1,196,50,'ecf4de')
        for j in [-1,1]:
            rect(1142+97*j,707,3,3,50,pine);rect(1142,707+24*j,3,196,3,pine)
        rect(1237,731,3,8,8,pine)
        if t>=3.55:draw('total',1142,707,4,186,46)
    else:
        sw=1+.045*spring(t,6.64,39,9)
        draw('ref',1142,707,4,196*sw,50*sw)
    if 3.56<=t<6.65:
        v=smooth(t,3.56,4.47)
        yy=657-175*v
        x=1142-294*smooth(t,4.12,4.88)
        rect(1142,yy,2,191,50+350*v,'29a263',.21)
        rect(1142,yy,5,194,50+350*v,'177053',mode=16,extra=(194,50+350*v,t,0))
        if t>4.14:
            p=smooth(t,4.14,4.96)*(1-smooth(t,6.24,6.59))
            rect(x,482,3,195+(1142-x)*2,397,'48b48a',p*.14)
            rect(x,482,6,195+(1142-x)*2,397,'21684a',.8*p,mode=16,extra=(195+(1142-x)*2,397,t,0))
    for i in range(8):
        for j in range(4):
            x=554+j*196;y=307+i*50
            p=smooth(t,4.77+.092*(7-i)+.135*(3-j),5.48+.088*(7-i)+.135*(3-j))
            if p==1:continue
            f=sin(pi*p)
            x=mix(x,1142,p)+f*(102-49*j);y=mix(y,707,p)+f*(11-38*j)
            k=1-.11*f-.82*p*p
            draw('amt%d_%d'%(i,j),x,y,6+99*f,173*k,46*k,f*(.35+.115*i),rx=f*.25,ry=-f*.5,alpha=1-smooth(p,.62,.95))
    if t>=6.82:
        p=smooth(t,6.82,6.97)*(1-smooth(t,7.92,8.18))
        panel('invalid',1114,778,25,222*p,42*p,shadow=7*p)

def play(t,word):
    # Horizontal strips pivot independently around the broken reference.
    x,y,z,rx,ry,r,focus,ap=key(t,[
       (0,562,409,2.18,-.33,-.17,.121,156,.008),(.82,562,569,1.641,.17,.135,.05,87,.007),
       (1.51,674,527,1.35,.16,.131,.039,65,.004),(2.68,800,500,1,0,0,0,21,.001),
       (3.69,800,500,1,0,0,0,15,.001),(4.58,885,486,1.178,.06,-.029,-.037,43,.003),
       (5.71,900,582,1.331,.16,.065,-.055,84,.004),(6.43,980,592,1.42,.179,.088,-.074,83,.004),
       (6.73,1031,638,1.53,.037,.023,-.012,48,.003),
       (7.45,1103,651,1.953,.072,.035,.019,34,.005),(7.98,1091,651,1.876,.097,.069,.031,44,.005),
       (8.91,898,494,1.28,.14,.08,.027,102,.006),(9.98,800,500,1,0,0,0,27,.0015)])
    camera(x,y,z,rx,ry,r,focus,ap,.5)
    rect(800,500,-41,2500,1630,'254841')
    pull=smooth(t,4.4,6.39)*(1-smooth(t,6.47,6.69))
    err=spring(t,6.639,31,4)
    if t<8.21:
        grid(t,pull,err)
    else:
        if word:word.static(0)
        for j in range(19):
            top=[0,102,182]+[232+50*i for i in range(15)]+[932,1000]
            y1,y2=top[j:j+2];yy=(y1+y2)/2
            if y2<=y1:continue
            d=-1 if yy<704 else 1
            u=smooth(t,8.21+abs(yy-704)*.00102,9.16+abs(yy-704)*.00104)
            if u>=1:continue
            h=y2-y1
            draw('split',800+138*sin(u*pi)*d,yy+d*u*860,3+246*sin(u*pi),1600,h+.48,
                 .054*d*sin(u*pi),d*u*1.84,.116*sin(pi*u),mode=13,
                 extra=(0,y1/1000,1,h/1000),bend=(83*sin(pi*u),0,1.32*u,78*d*sin(pi*u)))

    if t<.79:
        d=smooth(t,0,.79)
        draw('lip',599,296-472*d+215*(1-smooth(t,-.03,.42)),218,1650,903,.064)
    P=jumps(t,[(0,554,90,185,-.49,.2,0),(.29,558,397,204,-.31,.04,15),(.66,532,614,99,.24,.12,0),(.77,543,628,71,.18,1.39,0),
       (1.22,644,533,83,.34,.11,82),(1.37,661,542,70,.22,.94,0),
       (2.03,841,421,73,.28,.21,106),(2.14,850,435,64,.19,.87,0),
       (2.82,1037,477,70,.19,-.14,96),(2.93,1054,486,65,.03,.92,0),
       (3.49,1295,544,81,.5,-.13,123),(3.69,1325,567,70,-.31,1.,0),
       (4.21,1086,446,85,-.33,.04,92),(4.36,1057,459,70,-.34,.94,0),
       (4.98,718,506,85,-.29,-.31,134),(5.19,687,545,58,-.45,.89,0),
       (5.55,669,533,68,-.44,.12,28),(5.83,718,558,82,-.29,.05,0),(6.21,881,633,87,.64,-.33,0),
       (6.49,1073,697,74,1.29,-.53,18),(6.66,1120,681,32,1.15,1.47,0),
       (7.18,924,586,92,-.16,.29,124),(7.29,901,608,65,-.42,.94,0),
       (7.51,898,591,61,-.13,-.04,19),(7.8,921,593,66,.11,.14,0),(8.13,929,611,53,.24,1.34,0),
       (8.57,1101,518,129,.44,-.23,88),(9.24,871,524,210,-.16,-.3,117),(10,562,438,86,-.22,.12,12)])
    shake=pulse(t,5.83,.42)
    P[0]+=5*shake*sin(91*t);P[3]+=shake*.07*sin(81*t)
    actor(t,P,.8-.36*pulse(t,6.66,.357),[.75,1.28,2.08,2.89,3.64,4.32,5.18,6.63,7.22,8.25,9.46],
          .42*sin(11*t)*pulse(t,6.57,.76),-.59*pulse(t,6.56,.42))
    A=key(t,[(0,302,-108,178,.34),(.55,341,290,101,.18),(.99,378,441,111,.08),
       (1.38,491,513,85,.08),(1.81,746,546,112,-.32),(2.27,706,431,86,.15),
       (2.92,884,349,77,-.08),(3.39,1177,128,64,.14),(3.55,1179,83,47,.07),
       (3.98,1202,212,63,.1),(4.39,1226,287,55,.04),(4.92,1216,579,75,.066),
       (5.39,1239,670,59,.07),(5.87,1169,627,79,-.46),(6.45,1229,619,85,.31),
       (6.71,1312,544,88,.29),(7.41,1281,613,91,.16),(7.93,1281,613,91,.16),
       (8.19,1213,701,44,-.12),(8.74,1167,434,167,-.05),(9.48,945,389,129,-.11),(10,932,320,86,0)])
    arrow(t,A,[1.36,3.56,4.4,5.41,6.65,8.19],.94,1-smooth(t,.52,1.03))

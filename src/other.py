from desktop import *
import random
def rand(i):return (sin(i*138.56+.4)*17289.08)%1
M='#9dfacf';DARK='#04100f'
def glowtext(q,x,y,s,fs=30,col=M,anchor='l'):
    for d,c in [(2,'#184bd198'),(-1,'#2841d3a4'),(0,col)]:
        q.text(x+d,y,s,fs,c,True,MON,anchor)
def fos(q,name):
    a=q.finish()
    lum=a[:,:,:3].copy();blur=cv2.GaussianBlur(cv2.resize(lum,(a.shape[1]//3,a.shape[0]//3)),(0,0),3.6)
    a[:,:,:3]=cv2.addWeighted(lum,1.,cv2.resize(blur,(a.shape[1],a.shape[0])),.34,1.)
    image(name,a)
def terminal():
    q=Art(1736,1128,2);q.window('命令行   —   C:\\DESK\\')
    q.box(5,35,1726,1088,glow(768,469,967,'#0b2421','#020909'))
    for i in range(20):
        y=68+i*51
        q.line(89,y,108,y,'#15554a',1)
    for j,row in enumerate(['C:\\DESK> DIR /O:D','', '  06-20   23:45          72,304     THESIS~4.TXT','  06-22   23:46          89,712     THESIS~5.TXT', '  06-24   23:47         106,496     THESIS~6.BAK']):
        glowtext(q,147,121+j*42,row,28,'#6ec39b')
    glowtext(q,142,954,'  3 File(s)          268,512 bytes',25,'#539c84')
    glowtext(q,142,996,'  1 Dir(s)       129,245,184 bytes free',25,'#539c84')
    glowtext(q,1586,122,'C:  /  80×25',23,'#51947b','r')
    q.box(90,1036,1556,1,'#227663')

    fos(q,'console')
    for i,s in enumerate(['C:\\DESK>','DEL','"毕业论文_终版_真终版.txt"','^C','C:\\DESK> _']):
        w=[318,122,650,100,378][i];q=Art(w,79,2.5)
        q.text(7,38,s,54 if i!=2 else 46,'#ffcb69' if i==1 else M,True,MON,maxw=w-16)
        if i==2:
            # Cut between glyphs including variable-width CJK and punctuation.
            global stops
            met=QFontMetricsF(q.p.font());adj=min(1.,(w-16)/met.horizontalAdvance(s))
            stops=[7+met.horizontalAdvance(s[:j])*adj for j in range(len(s)+1)]
            assert len(stops)==18
        q.finish('pr'+str(i))
def artbg():
    q=Art(1340,742,2.35)
    q.box(0,0,1340,742,LG(0,14,1240,780,'#f0ede1','#fffef9','#f7f6ef'))
    # Hand-plotted print. An incomplete woodcut of a light station under a cobalt sky.
    rng=random.Random(247)
    q.p.setRenderHint(QPainter.Antialiasing,False)
    x0,y0=46,63;w,h=309,586
    q.p.save();q.p.translate(x0,y0);q.p.setClipRect(QRectF(0,0,w,h));q.p.scale(.904,.904)
    q.box(0,0,w,h,vy(0,425,'#11324c','#296282','#7f9eac','#e3c49d','#f1c583'))
    q.oval(356,202,82,82,'#fadd97')
    for j in range(49):
        x=rng.uniform(15,505);y=rng.uniform(28,310);q.line(x,y,x+1,y,'#ffffde',1.25)
    for j in range(18):
        x=rng.uniform(-65,455);y=rng.uniform(110,330);w1=rng.uniform(20,128)
        for m in range(6):q.line(x+15*sin(m),y+m*1.5,x+w1+rng.random()*27,y+m*1.5,'#60f8dfb3',.65)
    for j in range(4):
        k=281+j*32
        pts=[(x,k+30*sin(x/67+j*.7)+25*sin(x/103)+5*sin(x*.044)+rng.uniform(-3,3))for x in range(0,535,3)]
        q.poly(pts+[(535,430),(0,430)],['#918d8b','#5e7980','#2e5a6a','#1f4659'][j])
    q.box(0,405,535,245,vy(405,245,'#ffcf8b','#45809d','#18465c','#0c243b'))
    for i in range(1700):
        x=rng.uniform(0,531);y=rng.uniform(405,654);close=abs(x-354)<(y-400)*.35+16
        q.line(x,y,x+rng.uniform(2,26),y,rng.choice(['#ffd492','#ffdf9e','#e59866']) if close else rng.choice(['#26627e','#82a8ac','#ffddaf','#133750']),rng.uniform(.4,2.1))
    for j in range(58):
        x=rng.uniform(-40,162);y=rng.uniform(355,565)+x*.42
        q.poly([(x-95,y-24),(x-44,y-42),(x,y-51),(x+82,y-13),(x+128,y+42),(x-49,y+63)],rng.choice(['#102d3c','#16374a','#194353','#112b3b']))
        q.line(x-35,y-43,x,y-51,'#d8b37c',2)
    # Lighthouse and railing
    q.poly([(73,374),(102,158),(156,158),(181,362)],'#efe6c7')
    q.poly([(73,374),(102,158),(130,158),(119,380)],'#76868a')
    q.poly([(90,250),(96,198),(162,198),(168,250)],'#af4930')
    q.poly([(90,250),(96,198),(127,198),(125,250)],'#7a3930')
    for y in [176,221,278,332]:q.box(133,y,9,16,'#11324c')
    for y in range(177,358,6):q.line(102-(y-174)*.126,y,126,y,'#465a61',.7)
    q.box(85,144,88,15,'#102e3c');q.box(100,102,61,42,'#ffd476')
    q.box(106,107,51,31,'#fff3bb')
    for x in range(99,163,15):q.box(x,100,4,46,'#112e42')
    q.poly([(87,103),(117,76),(141,76),(172,103)],'#082235');q.box(126,53,4,23,'#102935')
    q.line(81,129,177,129,'#122d43',2)
    for x in range(81,178,8):q.line(x,128,x,145,'#112c41',1.75)
    q.poly([(0,344),(80,311),(106,344),(106,396),(0,396)],'#132e3b')
    for j in range(8):
        x=rng.randrange(226,521);y=rng.randrange(137,339);s=rng.uniform(.35,1.2)
        q.path([(x-10*s,y),(x-4*s,y-3*s,x,y+6*s,x,y+6*s),(x+4*s,y+1*s,x+9*s,y-2*s,x+15*s,y)],None,'#0d3048',2*s)
    q.p.restore()
    for i in range(4):
        x=x0+(i%2)*w;y=y0+(i//2)*h;s=1 if i%2 else -1;r=1 if i//2 else -1
        q.line(x+5*s,y,x+21*s,y,'#718385',1);q.line(x,y+4*r,x,y+18*r,'#718385',1)
    # Provisional pencil registration lines and half-completed swatches in the margin
    for x in [645,1261]:q.line(x,64,x,676,'#a6c6d2',.6)
    for y in [107,626]:q.line(619,y,1290,y,'#bbccd0',.65)
    for j,f in enumerate(['#11354a','#38667f','#92adb1','#f2dca9','#b14b33']):
        for k in range(17):
            x=685+j*54;y=21+k*1.28
            q.line(x+rng.random()*4,y,x+39+rng.random()*6,y-2,f,2.1)
    q.text(1230,39,'Nº  03    /    05',14,'#75858a',False,MON,'r')
    q.text(638,694,'NORTH BREAKWATER     ───     COLOUR STUDY',14,'#5d727a',False,MON,space=1.35)
    q.text(1272,693,'06 / 24',14,'#5d727a',False,MON,'r')
    # Matching second woodcut on the same sheet: nocturne, painted in cobalt and tarnished silver.
    q.p.save();q.p.translate(389,63);q.p.scale(1.455,1.134);q.p.setClipRect(QRectF(0,0,615,517))
    q.box(0,0,615,517,vy(0,517,'#0d2445','#235273','#d58f7c','#e6bb83','#173e5a','#0c2038'))
    for i in range(87):
        x=rng.uniform(0,615);y=rng.uniform(0,112)
        q.line(x,y,x+1,y,'#b0b2dae0',1)
    q.oval(426,95,40,40,'#ffecd1')
    for j in range(24):
        x=rng.uniform(0,615);y=rng.uniform(80,194)
        for z in range(3):q.line(x,y+z*1.6,x+rng.uniform(19,94),y+z*1.6,'#5398aabb',1)
    for j in range(4):
        pts=[(x,147+16*j+18*sin(x/44-j)+9*sin(x/25)+rng.uniform(-3,4))for x in range(-2,620,3)]
        q.poly(pts+[(620,230),(0,230)],['#54617b','#354c69','#223957','#122a47'][j])
    q.box(0,218,615,304,vy(218,305,'#345672','#153c58','#0c2840','#0e2439'))
    for i in range(1620):
        x=rng.random()*615;y=rng.uniform(219,517)
        f=abs(x-420)<13+(y-200)*.21 and rng.random()<.57
        col=rng.choice(['#f6be88','#dba486','#fadc9a'] if f else ['#98366279','#69081d36','#75457684','#554997a6'])
        q.line(x,y,x+rng.uniform(1,22),y-.6,col,rng.uniform(.4,2.15))
    for i in range(3):
        x=[89,164,324][i];y=[231,218,222][i]
        q.poly([(x-16,y),(x+20,y),(x+13,y+5),(x-9,y+5)],'#06172f')
        q.line(x,y,x,y-39,'#101a2c',1.7)
        q.poly([(x-2,y-35),(x-13,y-4),(x-2,y-6)],'#f2d3b0')
    q.p.restore()
    a=q.finish();p=a[:,:,:3].astype(np.float32)
    # Visible printed halftone, stepped pixels and fine stock grain.
    yy,xx=np.ogrid[:p.shape[0],:p.shape[1]]
    mark=(xx>63*2.35)&(xx<594*2.35)&(yy>44*2.35)&(yy<693*2.35)
    mark|=(xx>389*2.35)&(xx<1284*2.35)&(yy>63*2.35)&(yy<650*2.35)
    p[mark]=np.round(p[mark]/8)*8
    grain=np.random.default_rng(39).normal(size=mark.shape).astype(np.float32)
    dither=(((xx+yy)%2)*2-1)*7*mark
    a[:,:,:3]=np.clip(p+(grain*(1.45+mark*3.35)+dither)[:,:,None],0,255);image('art',a)
def tools(q):
    for j in range(16):
        x=17+j%2*47;y=143+j//2*47
        q.bevel(x,y,46,46,BG)
        q.p.save();q.p.translate(x+23,y+23);g='#14252c';m='#477995'
        if j==0:q.poly([(-14,1),(-7,-10),(7,-13),(13,-3),(6,11),(-11,8)],None,g,1.35)
        if j==1:q.dash(-13,-10,26,21,K,1.4)
        if j==2:q.poly([(-15,5),(-2,-10),(13,-7),(1,10)],'#e28d7b',K,1.5);q.line(-11,5,3,8,WH,2)
        if j==3:
            q.poly([(-14,0),(-2,-12),(12,1),(1,13)],brushed(-14,28),g,1.5)
            q.poly([(7,-2),(14,-3),(14,11),(9,6)],'#274aa4')
            q.line(-3,3,-3,-14,K,2)
        if j==4:q.line(-10,10,9,-9,g,6);q.line(-9,9,4,-4,WH,3);q.line(1,-11,11,-1,g,2)
        if j==5:q.oval(-3,-3,9,9,'#c0e4e8',g,2);q.line(4,4,13,13,g,4)
        if j==6:q.line(-11,11,10,-11,g,6);q.line(-10,10,10,-11,'#f5ce5d',3)
        if j==7:q.line(0,0,11,-13,g,6);q.oval(-6,6,6,7,'#904833',g)
        if j==8:
            q.box(-7,0,11,14,m,1,g);q.box(-5,-5,8,5,g)
            for i in range(18):q.oval(3+rand(i)*14,-4-rand(i+23)*12,.9,.9,g)
        if j==9:q.mid(0,-1,'A',29,g,True,'Georgia')
        if j==10:q.line(-13,12,12,-12,g,2)
        if j==11:q.path([(-11,12),(-15,-11,14,11,11,-12)],None,g,2)
        if j==12:q.box(-13,-10,26,20,None,0,g,2)
        if j==13:q.poly([(-13,-8),(3,-6),(11,-13),(13,8),(0,11),(-11,4)],None,g,1.9)
        if j==14:q.oval(0,0,14,10,None,g,1.9)
        if j==15:q.box(-13,-10,26,20,None,6,g,2)
        q.p.restore()
def studio():
    q=Art(1600,1000,2);q.window('海港_03.bmp  -  画板',col='#152e6d');q.menu('文件(F) 编辑(E) 查看(V) 图像(I) 颜色(C) 帮助(H)')
    q.bevel(118,71,1470,808,'#777e7c',True)
    q.bevel(10,83,109,34);q.text(27,99,'工具箱',15)
    tools(q)
    q.bevel(18,534,88,182,CI,True)
    for i in range(6):q.box(33,553+i*26,55,i+1,'#1e2a2a')
    q.bevel(18,737,89,110,BG,True)
    for i in range(12):q.oval(41+i%3*20,760+i//3*20,1+2*(i%3),1+2*(i//3),'#444b51')
    q.box(121,74,1441,32,'#f3f2e9');q.box(121,74,31,778,'#f3f2e9')
    for i in range(136):
        x=154+i*10;q.line(x,105,x,98 if i%5 else 91,K,.85)
        if i%10==0:q.text(x+4,85,str(i*10),13,K,False,MON)
        if i<74:
            y=107+i*10;q.line(150,y,144 if i%5 else 137,y,K,.85)
            if i%10==0:q.text(123,y+9,str(i*10),12,K,False,MON)
    q.box(154,108,1342,744,WH)
    q.bevel(1561,76,24,772,'#edece4',True);q.bevel(1561,128,24,380)
    q.bevel(155,853,1404,24,'#edece4',True);q.bevel(182,853,668,24)
    for k in range(4):
        x=[1561,1561,155,1536][k];y=[76,825,853,853][k];q.bevel(x,y,23,23)
        q.p.save();q.p.translate(x+11,y+11);q.p.rotate([0,180,-90,90][k]);q.poly([(-5,3),(5,3),(0,-4)],K);q.p.restore()
    q.bevel(11,892,71,65,'#969791',True)
    q.box(39,918,33,31,'#153646',0,K);q.box(22,901,33,32,WH,0,K)
    palette='0b1116 676a68 832b2a 795e32 255d39 24534c 113451 49396a 677546 254250 907452 854731 384751 893c56 374578 298591 eeece3 daced1 ffffff c3c2c1 cf4b37 e7b542 2da473 7bd4bb 244fae c77bc1 f8ec84 9ee1eb c8c2af d1a883 9cb1b9 f48297 7585c2 57bccc f3f2e2 8ba893'.split()
    for i,k in enumerate(palette):q.bevel(93+i%18*34,892+i//18*32,33,31,'#'+k,True)
    for a,w,t in [(738,276,'前景色    255, 255, 255'),(1023,334,'1340 × 742 像素'),(1368,207,'缩放    100%')]:
        q.bevel(a,909,w,32,BG,True);q.text(a+14,925,t,15)
    q.bevel(5,965,1590,30,BG,True);q.text(17,980,'按鼠标左键使用前景色，按右键使用背景色。',14)
    q.finish('studio')
    artbg()

def assets():
    terminal();studio();painttools()


def board(t):
    rect(800,500,-2,2200,1300,'204b51')
    draw('studio',800,500,0,1600,1000)
    draw('art',825,479,1,1340,742)

def painttools():
    # A tin of vitreous enamel. Rolled seams, reflected window, wire bail.
    q=Art(170,188,4)
    for y in (135,141,144):
        q.oval(86,y,70,26,brushed(16,141),'#56636a',.7)
    q.path([(17,52),(155,52),(155,140),(155,174,17,174,17,140),(17,52)],brushed(17,139),'#40525e',.9)
    def band(y,h,f):
        q.path([(17,y),(17,y+34,155,y+34,155,y),(155,y+h),(155,y+h+34,17,y+h+34,17,y+h),(17,y)],f,None)
    band(64,70,vx(17,138,'#0a1c29','#2e5066','#336083','#204566','#203e5a','#0b2030','#162c3c','#698499'))
    band(66,1,'#73ddebea');band(129,1,'#80fff0d5')
    band(70,7,vx(17,138,'#845d2b','#e4d6a8','#ffecbe','#ecd59f','#88703f','#f4deaf'))
    q.mid(85,117,'ENAMEL',15,'#f3ede0',True,SAN,108,1.4);q.mid(84,136,'01   /   白',11,'#eee1be',True)
    for i in range(7):q.line(135+i*1.55,101-i*1.1,135+i*1.55,133-i*1.3,'#bbb991',.64)
    q.oval(86,52,72,27,brushed(13,146),'#152830',1.1)
    q.oval(86,48,72,27,brushed(16,138),'#eff7f6',1.8);q.oval(86,48,65,22,vy(26,46,'#13232d','#6e8791','#e9f6fe'),'#3c4a4f',1.5)
    q.oval(86,51,63,18,vy(32,38,'#c8c6c2','#f8f7f3','#ffffff'),'#f9feff',.7)
    q.path([(25,48),(35,41,43,41,60,38)],None,WH,2)
    q.path([(21,65),(21,-11,146,-15,151,73)],None,'#2e373c',3.7)
    q.path([(21,65),(21,-11,146,-15,151,73)],None,'#dde1e1',1.4)
    for x in (20,150):
        q.oval(x,66,6,8,brushed(x-6,12),'#293c44');q.oval(x,65,2,3,K)
    q.path([(25,52),(18,64,40,59,38,77),(37,88,29,87,29,78),(30,63,18,67,23,49)],'#f9fcf9','#b0bac0',.52)
    def cast(q,k):
        a=q.finish();image(k,a)
        z=cv2.copyMakeBorder(a[:,:,3],192,192,192,192,cv2.BORDER_CONSTANT)
        m=cv2.GaussianBlur(cv2.resize(z,(272,286)),(0,0),9)
        image(k+'Shadow',np.dstack([np.full_like(m,255)]*3+[m]))
    cast(q,'tin')
    q=Art(172,91,4)
    q.path([(9,26),(10,24),(143,20),(162,36),(162,75),(157,80),(21,81),(8,65),(9,26)],vy(20,62,'#dc9184','#984738','#b0584a'),'#873e35',.7)
    q.box(21,34,141,45,vx(20,141,'#d68977','#e09b8c','#c3806f','#d68977'),5)
    q.path([(9,25),(11,14,13,14,21,13),(147,13),(161,34),(23,36),(16,35,12,30,9,25)],vy(13,22,'#ffdad0','#edaa96','#ffd1c6'),None)
    q.poly([(57,12),(133,12),(147,34),(70,34)],vy(13,24,'#587985','#224557','#0c2235','#6692ab'))
    q.box(70,34,77,48,vy(34,48,'#375a69','#234052','#193448','#10293e'),2)
    q.mid(109,50,'RUBBER',13,'#f8f0d9',True,SAN);q.mid(109,65,'软  •  2 B',10,'#c8dadc')
    q.line(76,30,139,30,'#eae4c6',.9)
    for j in range(600):
        x=22+rand(j)*45;y=39+rand(j+37)*36
        q.oval(x,y,.46,.44,'#48faddcf' if j%2 else '#4f631514')
    for j in range(9):q.line(22+j*3.7,74,23+j*3.7,79,'#6a7c4237',.69)
    cast(q,'rubber')
    q=Art(31,31,4);q.oval(15,15,13,13,glow(10,9,18,WH,'#d7d8d7'),'#d4d6d4',.42);q.oval(11,9,4,2,WH);q.finish('bead')
    q=Art(126,218,3)
    q.path([(85,1),(45,16,32,49,47,85),(65,137,38,147,19,188),(32,203,70,218,86,208),(110,158,96,131,79,85),(59,39,105,33,123,28),(85,1)],vx(23,86,'#a6adb5','#f0f1ec','#ffffff','#e0e2e1','#bec6cb'),'#dbe1df',.6)
    q.path([(85,12),(33,49,61,89,65,109),(80,157,50,171,46,193)],None,'#fbfefe',5)
    q.finish('pour')
    # Loose crumbs and frayed inner fibres are three layers. The near lip occludes a falling sheet.
    rng=np.random.default_rng(723)
    y,x=np.mgrid[-140:140:1/3,-242:242:1/3].astype(np.float32)
    def noise(k):
        return cv2.resize(rng.normal(size=(k,2*k)).astype(np.float32),(x.shape[1],y.shape[0]),interpolation=cv2.INTER_CUBIC)
    warp=1.3*noise(252)+2.7*noise(73)+4.4*noise(16)+4.1*noise(6)+.78*noise(504)
    X=x-.23*y;Y=y+.101*x
    dx=np.abs(X)-166;dy=np.abs(Y)-42
    d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(0,np.maximum(dx,dy))-46+warp
    checker=(((x+242)//22+(y+140)//22)%2)*37+179
    gl=8*noise(500)+noise(63)*2
    def tex(key,rgb,alpha):
        image(key,np.clip(np.dstack([*rgb,255*alpha]),0,255).astype(np.uint8))
    pix=checker-55*np.exp(np.minimum(0,d/6))+gl*.25
    tex('checker',[pix-4,pix,pix+2],np.clip(-d,0,1))
    # An uneven rip opens at the centre along the stroke.
    v=np.clip(-d/65,0,1);r=11+30*np.exp(-((d+23)/21)**2)*np.clip(.65+Y*.011,0,1)+.046*y+gl*.14
    tex('abyss',[r*.64,r*.91+5,r+13],np.clip(-d+1,0,1))
    holes=5+3*noise(57)+2*noise(299)
    rim=198+gl+42*np.sin((d+warp*.56)*.31)+np.clip(-Y,-56,38)
    tex('rim',[rim+7,rim+4,rim-6],np.clip(1-np.abs(d)/(2.4+np.abs(holes)),0,1))
    # Single stroke carried through to the underlying account sheet.
    shade0=np.clip(.34+.66*np.clip(-d/36,0,1)-.18*np.exp(-((d+13)/8)**2),.04,1.)
    tex('underGrid',[shade0*226+gl*.23,shade0*244+gl*.23,shade0*231+gl*.24],np.clip(-d+1,0,1))
    from ledger import backed
    cols=cv2.resize(backed[657:1266,600:1810,:3],(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR).astype(np.float32)
    tex('cells',[cols[:,:,k]*shade0+gl*.17 for k in range(3)],np.clip(-d+1,0,1))
    # Dark paper scraps gather outside the slit.
    q=Art(28,10,5);q.path([(2,7),(12,6,16,-1,26,5)],None,'#7f5447',3);q.path([(2,6),(12,5,16,-2,26,4)],None,'#f3cbbf',2);q.finish('crumb')

from art import *
def make_desktop():
    q=Art(2320,1480,1.6)
    q.box(0,0,2320,1480,LG(180,150,1680,1480,'#125c64','#187b79','#126968','#0c5057'))
    q.p.translate(360,240)
    for i,s in enumerate(['工作目录','参考文献','备份 03','完成待交']):
        x=112+i%2*120;y=102+i//2*123
        folder(q,x-34,y-28,1.04)
        q.mid(x+1,y+52,s,17,'#123939');q.mid(x,y+51,s,17,WH)
    for i,s in enumerate(['答辩记录','未命名 2','个人简历']):
        x=1494;y=141+151*i;smallpage(q,x-24,y-42,52,68)
        q.mid(x+1,y+52,s,17,'#123939');q.mid(x,y+51,s,17,WH)
    q.bevel(-330,942,2240,60)
    q.button(8,948,128,43,'　 开始  (S)')
    q.poly([(21,958),(40,955),(44,977),(25,981)],'#175583')
    q.line(27,964,37,962,WH,1.5);q.line(28,969,38,967,WH,1.5)
    for i in range(4):q.line(148+i*3,957,148+i*3,981,'#969694' if i%2 else WH,1)
    for i,t in enumerate(['我的文件','毕业论文_终版_真终版.txt','画板   -   海港.bmp']):
        x=176+i*270;q.bevel(x,949,260,41,'#e7e5db' if i==1 else BG,i==1)
        if not i:folder(q,x+11,959,.4)
        else:smallpage(q,x+11,957,19,24)
        q.text(x+42,969,t,16,'#252629',i==1,maxw=200)
    q.bevel(1360,950,229,38,CI,True);q.text(1381,969,'中   ·   音',16);q.text(1476,969,'23:58',19,K,False,MON)
    q.finish('desktop')
    q=Art(610,428,2)
    q.window('我的文件  —  文档',inact=True);q.menu('文件(F) 编辑(E) 查看(V) 工具(T) 帮助(H)')
    q.bevel(9,72,591,314,'#fffef6',True)
    for x,w,name in [(12,324,'名称'),(336,103,'大小'),(439,156,'修改时间')]:
        q.bevel(x,74,w,25);q.text(x+10,86,name,14)
    for i,s in enumerate(['论文提纲.txt','参考文献.txt','毕业论文_初稿.txt','毕业论文_修改稿.txt','毕业论文_终版.txt','毕业论文_终版_真终版.txt','毕业论文_终版_真终版.bak','报销说明.txt']):
        y=120+32*i;smallpage(q,20,y-11,16,21)
        if i==5:q.box(40,y-12,221,24,'#164880');q.dash(41,y-11,219,22,WH)
        q.text(46,y,s,15,WH if i==5 else '#10171c');q.text(417,y,str(4+i*17)+' KB',15,K,False,MON,'r');q.text(457,y,'06/'+str(12+i*2)+'  23:' +str(41+i),15,K,False,MON)
    q.bevel(9,392,315,27,BG,True);q.text(20,405,'8 个对象',14);q.bevel(329,392,271,27,BG,True);q.text(344,405,'已选定  1 项',14)
    q.finish('explorer')
    q=Art(166,126,3);q.box(1,2,163,122,'#fff4dc',1,'#b6ab8e')
    for x in [8,157]:
        for i in range(10):q.oval(x,10+i*11.8,2,2,'#c5b99f')
    q.box(17,10,132,105,None,0,'#d29080');q.mid(82,30,'报 销 发 票',19,RED,True,SER);q.line(17,45,149,45,RED)
    q.text(23,59,'No. 004126',11,'#923c27',False,MON);q.text(24,79,'¥  268.00',14,K,True,MON)
    for j in range(2):q.line(23,96+j*8,125,96+j*8,'#bd9983')
    q.oval(120,79,22,23,None,RED,1.8);q.oval(120,79,19,19,None,RED,.7);q.mid(120,79,'报销',13,RED,True)
    q.finish('bill')
    q=Art(188,237,3);q.box(2,2,184,233,'#293792ee');q.dash(2,2,184,233,'#e3fbff',1.35,3)
    for x in (2,186):
        for y in (2,235):q.box(x-1.8,y-1.8,3.6,3.6,WH)
    q.finish('select')
    for k,s,w in [('title','毕业论文_终版_真终版.txt',321),('trash','回收站',85)]:
        q=Art(w,34,4)
        if k=='title':q.box(1,1,w-2,32,'#0b3887');q.dash(2,2,w-4,30,'#b4d6e5',.8)
        q.mid(w/2,16,s,19,WH,False,UI,w-9)
        q.finish(k)
    q=Art(46,52,4)
    q.poly([(1,10),(23,1),(45,10),(39,37),(23,51),(7,38)],brushed(0,46),'#775423')
    q.poly([(4,12),(23,4),(42,12),(36,35),(23,47),(10,35)],vx(3,40,'#bc7c1c','#ffdf86','#dfa843','#ffe697'),'#92480f')
    q.line(15,24,21,30,'#8c6216',3);q.line(21,30,32,18,'#8c6216',3);q.finish('gold')
    for i in range(4):
        q=Art(442,185,3);q.window(['桌面整理','确认删除','操作未完成','文件正在使用'][i])
        if i==0:
            q.oval(51,81,25,25,vy(55,53,'#80ccec','#0e5898','#153c7e'),'#6d828b');q.mid(51,79,'i',38,WH,True,'Georgia')
            q.text(111,79,'已删除',25,'#161820');q.mid(214,78,'0',41,NA,True,SAN);q.text(242,79,'项',25)
            q.button(296,127,119,39,'确定',True)
        else:
            if i==1:
                q.poly([(50,54),(81,106),(19,106)],vy(56,50,'#ffea97','#f3b933'),'#39331a',2)
                q.mid(50,87,'!',32,'#27221c',True,SAN)
            else:
                q.oval(50,80,25,25,vy(56,52,'#ff8c5c','#cf311e','#942012'),'#892b23');q.line(39,69,61,91,WH,5);q.line(39,91,61,69,WH,5)
            q.text(100,68,['','确定要删除这个文件吗？','无法删除此文件。','请关闭文件后重试。'][i],20,'#151816')
            q.text(101,100,'毕业论文_终版_真终版.txt',15,'#434744')
            q.button(147,132,124,35,'删除 (D)' if i==1 else '重试 (R)',True);q.button(289,132,124,35,'取消')
        q.finish('dlg'+str(i))
    q=Art(318,57,2);q.bevel(0,0,318,57,'#ffffdf');q.text(13,26,'提示：财务文件已启用只读保护',17,K)
    q.finish('protect')
def clamp(x,a=0,b=1):return min(max(x,a),b)
def ramp(x,a,b):return clamp((x-a)/(b-a))
def smooth(t,a,b):
    x=ramp(t,a,b);return x*x*(3-2*x)
def mix(x,y,p):return x+(y-x)*p
def pulse(t,k,width=.1):return max(0,1-abs(t-k)/width)**2
def decay(t,k,d=.24):return clamp(1-(t-k)/d)**2 if t>=k else 0
def spring(t,k,fr=30,s=6):return 0 if t<k else sin((t-k)*fr)*exp(-(t-k)*s)
def key(t,keys):
    if t<=keys[0][0]:return tuple(keys[0][1:])
    for a,b in zip(keys,keys[1:]):
        if t<=b[0]:
            v=smooth(t,a[0],b[0])
            return tuple(mix(x,y,v) for x,y in zip(a[1:],b[1:]))
    return tuple(keys[-1][1:])
def jumps(t,ks):
    # A flight is a ballistic arc. Separate ease-in poses before toe-off and follow-through.
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]:
            p=ramp(t,a[0],b[0]);z=p*p*(3-2*p);f=p*(1-p)*4;h=b[-1]
            if h:z=z*.42+p*.58
            v=[mix(i,j,z) for i,j in zip(a[1:-1],b[1:-1])]
            v[1]-=h*f;v[2]+=abs(h)*.44*f
            v[3]+=sin(p*2*pi)*(.17 if h else 0);v[4]-=.6*f if h else 0
            return v
    return list(ks[-1][1:-1])
def sheet(x,y,z,ang,bow,twist,flick,scale=1,rx=0,ry=0,ground=0,shadow=True,opacity=1,lip=(0,0,0,0)):
    w=129*scale;h=167*scale
    lift=max(0,z-ground)
    if shadow:
        a=clamp(.39-lift*.0015,.085,.39)*opacity
        panelShadow(x+.22*lift,y+.38*lift,ground,w,h,ang,18+lift*.25,a)
        shade(x,y+86*scale,ground+1,w*1.37,29+lift*.39,clamp(.72-lift*.007,0,.5)*opacity)
    b=(bow,twist,.48*sin(x*.012+y*.021)+bow*.64,flick)
    w*=1+bow*.051;h*=1-bow*.152
    for i in range(3,0,-1):
        draw('page',x+.09*i,y+.64*i,z-i*.51,w,h,ang,rx,ry,7,opacity,'#dcdddc' if i%2 else '#abadab',bend=b,extra=lip)
    for m in (1,2):draw('page',x,y,z,w,h,ang,rx,ry,m,opacity,bend=b,extra=lip)
def panelShadow(x,y,z,w,h,r,d,alpha):
    rect(x,y,z,w+2*d,h+2*d,'00121d',alpha,r,mode=5,extra=(max(.04,(w-d)/(w+2*d)),max(.04,(h-d)/(h+2*d)),0,0))
def pointerAt(t,x,y,z,r,scale=1,pressure=0,white=0,opacity=1):
    w=95*scale*(1+.035*pressure);h=w*1.312*(1-.12*pressure)
    dx=.457*w;dy=.47*h;x+=dx*cos(r)-dy*sin(r);y+=dy*cos(r)+dx*sin(r)
    off=(1-pressure*.68)
    attenuate=1-white*.76*(1-smooth(t,23.18,24.2))
    draw('arrSh',x+8*off,y+14*off,z-7,w*1.54,h*1.41,r,alpha=.58*opacity*attenuate,tint='02101b')
    draw('arrSh',x+1,y+5,z-3,w*1.48,h*1.34,r,alpha=.48*opacity*attenuate,tint='071528')
    for i in [4,2,0]:
        draw('arrow',x,y+i*.9*scale,z-i,w,h,r,.08*pressure,.1*sin(t*4),3,opacity,(.4,.47,.52)if i else (1,1,1),extra=(.43+.54*sin(t*3.8+r),white,0,0))
def desktop(t):
    x,y,k,rx,ry,r,foc,ap=key(t,[
    (0,892,419,1.79,.118,-.088,-.031,99,.009),(.71,918,444,1.91,.13,-.13,-.046,112,.011),
    (1.19,923,433,2.035,.178,-.135,-.051,119,.012),(1.91,805,493,1.235,.061,-.041,.017,58,.004),
    (2.78,805,500,1.34,.033,-.05,.013,69,.005),(3.66,1019,463,1.23,.06,.122,.037,38,.007),
    (4.15,1112,454,1.57,.09,.158,.048,56,.006),(4.62,1103,459,1.54,.11,.149,.047,41,.006),
    (5.53,730,583,1.085,.043,-.06,-.026,54,.003),(6.65,664,567,1.08,.084,-.102,-.036,99,.004),
    (8.19,819,409,1.185,.088,-.09,-.044,142,.004),(9.4,1031,317,1.29,.103,-.09,-.022,168,.004),
    (10.27,1160,301,1.32,.106,-.062,.031,201,.006),(10.78,1152,297,1.32,.065,-.042,.015,222,.003),
    (12,800,500,1,0,0,0,50,.001)])
    camera(x,y,k,rx,ry,r,foc,ap,.68-.19*smooth(t,10.49,12),0)
    draw('desktop',800,500,-12,2320,1480)
    panel('explorer',177,588,5,610,428,shadow=24)
    # A narrow seam at the crown, with separate front and rear lip.
    X,Y=963,548
    lid=key(t,[(0,-1.51),(.44,-1.46),(.83,-.26),(1.18,-.2),(1.39,-.55),(1.72,-.51),(1.99,0),(3.5,0)])[0]+.094*spring(t,1.99,46,10)
    shade(X+23,Y+198,1,410,111,.56)
    draw('binBack',X,Y+80,14,322,277)
    draw('trash',X,Y+260,4,85,34)
    tilt=.31*(smooth(t,2.94,3.26)-smooth(t,4,4.22))+.088*spring(t,4.21,46,9)
    panel('bill',1330,453,23,151,115,tilt,.03,.08,11)
    if t>=4.12:
        p=smooth(t,4.12,4.27)
        draw('gold',1394,498,47,37*p,42*p)

    if t<2.02:
        d=smooth(t,1.43,1.99)
        draw('select',918+33*d,358+95*smooth(t,0,.8)+114*d,31,185*(1-.87*d),234*(1-.87*d),-.05+.3*d)
        draw('title',886,209+66*smooth(t,0,.83),48,321,34,alpha=1-smooth(t,.8,1.15))
    if 2.07<t<3.28:
        s=smooth(t,2.075,2.225)*(1-smooth(t,3.06,3.26))
        panel('dlg0',805,294,80,442*s,185*s,shadow=18*s)
    if 2.88<t<3.36:
        p=ramp(t,2.88,3.36)
        draw('select',958+345*p,501-132*sin(pi*p),76,110-56*p,131-66*p,3*p)
    P=jumps(t,[
    (0,914,352,106,.13,.0,0),(.56,931,445,105,-.045,-.23,0),(.81,948,491,101,.082,-.44,0),
    (1.015,951,491,111,.106,.84,0),(1.19,927,500,117,-.15,1.38,0),
    (1.75,577,517,104,-.45,-.12,139),(1.84,558,533,84,-.28,1.09,0),(2.04,531,562,66,.18,.02,28),
    (2.18,530,556,65,.045,.08,0),(2.69,531,559,65,.04,.12,0),(3.23,626,520,66,.28,-.26,48),
    (3.78,819,516,75,.17,0,91),(4,827,503,67,-.26,.38,0),(4.44,822,514,71,.132,.04,0),
    (4.72,816,522,65,-.04,.31,0),(5.48,314,636,90,-.29,.1,93),(5.58,309,647,89,-.2,.92,0),
    (5.77,322,653,87,.14,1.1,0),(6.52,520,526,105,.09,.08,154),(6.63,534,540,104,.16,1.03,0),
    (7.49,702,412,128,.04,.11,157),(7.59,714,425,127,.13,.93,0),
    (8.36,891,306,150,.08,.12,128),(8.46,906,319,149,.13,1.,0),
    (9.09,1071,200,170,.02,0,103),(9.21,1087,214,167,.21,1.08,0),
    (9.63,1151,189,178,.38,.28,53),(10.26,1099,218,208,-.18,.77,0),
    (10.88,1126,379,262,-.55,-.21,65),(11.44,978,482,216,.35,.16,0),(12,722,501,95,-.22,-.08,0)])
    xh,yh,zh,a,bow=P;flutter=sum(spring(t,k,38,7)for k in [.77,1.22,1.82,3.88,4.33,5.54,6.58,7.52,8.42,9.13,10.56])
    def paperdraw():
        sheet(xh+2.3*sin(t*91)*pulse(t,1,.34),yh,zh,a+.12*flutter,bow+.19*flutter,.22*sin(7*t)+flutter*.78,.51+.24*sin(t*6)+.73*flutter,1-.175*smooth(t,10,11.8),-.1+.32*flutter,.2*sin(5*t)+.3*flutter,0 if t<5 else max(5,zh-58))
    if t<1.50:paperdraw()
    draw('binFront',X,Y+80,51+65*(1-smooth(t,1.43,1.98)),322,277)
    # lid hinged at the right, its leading edge pins the sheet for twelve frames
    lx=X+144-144*cos(-lid);ly=Y+144*sin(lid)
    draw('lid',lx,ly,53+68*(1-smooth(t,1.43,1.98)),316,123,-lid,rx=.08)
    for i,ts in enumerate([5.22,6.27,7.23,8.11,8.84]):
        if t<ts:continue
        p=smooth(t,ts,ts+.194);z=41+i*20
        wx=380+i*184;wy=814-i*111
        # Lagged redraw of window content. Only the foremost copy has live controls.
        for j in range(5,-1,-1):
            d=smooth(t,ts+.052*j,ts+.24+.052*j)
            dx=wx-(1-d)*138-8*j;dy=wy+(1-d)*122+10*j
            if j and t<ts+.029*(5-j):continue
            panel('dlg'+str(i%3+1),dx,dy,z-j*1.86,442,185,shadow=15 if j==0 or j==5 else 0)
    if 4.12<t<5.32:panel('protect',1293,573,65,297,53,shadow=7,alpha=smooth(t,4.12,4.27)*(1-smooth(t,4.94,5.32)))
    if t>9.35:
        pull=smooth(t,9.36,10.33);p=smooth(t,10.39,12)
        tx=mix(1160,800,p);ty=mix(440,500,p);w=880*pull+(1736-880)*p
        panel('console',tx,ty,mix(154,0,p),w,w*mix(.65,1128/1736,p),-.044*(1-p),.067*(1-p),-.12*(1-p),32)
    if t>=1.50:paperdraw()
    ax,ay,az,ang=key(t,[(0,961,293,138,.047),(.83,1014,408,147,.05),(1.49,1018,414,144,.015),
        (1.93,966,519,136,.17),(2.13,1031,456,108,-.31),(2.66,1028,455,106,-.29),(3.19,721,515,119,.23),
        (3.44,755,495,114,-.18),(3.99,1381,416,99,.11),(4.22,1376,405,85,.03),(4.57,1378,401,84,-.08),
        (5.28,561,595,114,.31),(5.79,429,733,134,.08),(6.14,361,649,130,.16),
        (6.62,399,741,155,.07),(7.08,562,555,155,.33),(7.47,546,615,159,-.1),
        (8.1,712,412,172,.31),(8.42,738,501,179,.02),(9.14,887,287,190,.1),(9.5,932,345,204,-.12),
        (10.11,1106,262,222,.19),(10.63,997,355,267,.48),(11.26,1262,404,254,-.03),(12,1036,445,98,-.05)])
    snaps=[1.92,4.06,4.22,5.78,6.57,7.48,8.43,9.46,10.35]
    press=sum(pulse(t,k,.117) for k in snaps)
    pointerAt(t,ax,ay,az,ang+.051*sum(spring(t,k) for k in snaps),.98,press)

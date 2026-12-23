from style import *
dark='#233346';muted='#68788a';white='#fbfcfd';sep='#d9e0e7';green='#00796d';purple='#7456c3';rust='#b64d35'
def fork(q,x,y,c,s=1):
    q.p.save();q.p.translate(x,y);q.p.scale(s,s);q.path([(-6,-8),(-6,8),(-6,-3,7,4,7,-7)],None,c,2)
    for x,y in [(-6,-8),(-6,8),(7,-8)]:q.oval(x,y,3,3,white,c,1.7)
    q.p.restore()
def pill(q,x,y,s,c,back,w):
    q.box(x,y-13,w,26,back,5);fork(q,x+15,y,c,.66);q.text(x+30,y-1,s,15,c,True,MON,maxw=w-38)
def dot(q,x,y,c,r=8):
    q.oval(x,y+1,r+1,r+1,'#24424d57')
    q.oval(x,y,r,r,WH,c,2.8)
    q.oval(x,y,r*.55,r*.55,c)
def setup():
    q=Art(1600,1000,2.4,white)
    chrome(q,'desk-cleaner    /    版本历史',('仓库','编辑','分支','远程','视图','窗口'))
    q.box(0,40,1600,76,vy(40,76,'#ffffff','#e9eef4'))
    q.text(31,77,'desk-cleaner',24,dark,True,SAN);q.text(242,77,'⌄',20,muted)
    for i,s in enumerate(['提交','拉取','推送','分支','合并','贮藏']):
        x=334+i*116
        if i in (1,2):
            a=1 if i==1 else -1
            q.line(x,77-a*10,x,77+a*9,muted,2);q.path([(x-7,77+a*3),(x,77+a*10),(x+7,77+a*3)],None,muted,2)
        elif i in (3,4):fork(q,x,76,green if i==3 else purple)
        elif i==5:
            for j in range(3):q.box(x-9,68+7*j,19,5,None,1,muted,1.5)
        else:q.oval(x,77,11,11,None,green,1.7);q.path([(x-6,77),(x-2,81),(x+5,73)],None,green,2.3)
        q.text(x+22,77,s,17,dark)
    q.box(1185,58,375,37,'#f5f7fa',6,'#c8d0dc');q.oval(1209,75,7,7,None,muted,1.8);q.line(1214,80,1221,87,muted,1.9)
    q.text(1233,76,'搜索提交、分支或标签',16,muted)
    q.box(0,116,276,853,'#edf1f5');q.box(275,116,1,853,sep)
    for i,s in enumerate(['工作区','文件状态','提交历史','已贮藏','本地分支','main','cleanup','archive','远程仓库','origin','origin/main','标签','v1.2.0','v1.1.0']):
        y=149+i*40+16*(i//4)
        if i in (0,4,8,11):q.text(19,y,'⌄    '+s,15,muted,True)
        else:
            if i==2:q.box(10,y-17,252,35,'#d5e5f4',5)
            if i in (5,6,7,10):fork(q,53,y,green if i==5 else muted,.74)
            else:q.box(44,y-6,16,13,None,3,muted,1.4);q.line(47,y-2,56,y-2,muted,1.4)
            q.text(75,y,s,17,green if i==5 else dark,i in (2,5),MON if i>4 else UI)
            if i==5:q.mid(239,y,'✓',17,green,True)
    rule(q,0,116,1600,sep)
    q.box(277,117,1323,45,'#f2f5f9')
    for x,s in [(300,'分支图'),(633,'提交说明'),(1155,'作者'),(1307,'提交时间'),(1482,'哈希')]:
        q.text(x,139,s,16,muted,True);q.box(x-17,126,1,25,sep)
    labels=['整理桌面文件','保存提交前的快照','修正清理脚本','整理观测站归档目录','跳过只读文件','移除多余副本','更新排版规则','保留发票原件','修复下载超时','归档观测记录','合并图像导出工具','加入文件类型检查','建立工作目录']
    for j,s in enumerate(labels):
        y=184+j*45
        if j%2:q.box(277,y-22,1323,45,'#f5f8fc')
        if j==0:q.box(277,162,1323,45,'#e0eefb')
        if j in (0,2,4,8):
            i=[0,2,4,8].index(j);pill(q,634,y,['main','cleanup','archive','v1.2.0'][i],[green,purple,rust,'#3869a9'][i],['#c4eae2','#ece4fd','#fbe2d7','#dceafe'][i],106)
        q.text(812 if j==1 else 757 if j in (0,2,4,8) else 640,y,s,18,dark,False)
        ix=[0,1,0,2,1,0,1,1,2,2,1,2,0][j]
        q.oval(1169,y,12,12,['#346185','#4d827c','#896658'][ix]);q.mid(1169,y,'QYS'[ix],13,WH,True,SAN)
        q.text(1192,y,['Qin','Yun','Shen'][ix],16,dark,False,SAN);q.text(1311,y,'昨天  23:%02d'%(59-j*4),15,muted)
        q.text(1475,y,'%07x'%(int(rand(j)*0xfffffff)),17,muted,False,MON)
    q.line(369,183,369,724,green,4)
    for x,y,b,c in [(463,274,589,purple),(557,364,724,rust),(463,544,724,purple)]:
        bend=45 if y==544 else 87
        q.path([(369,b),(371,b-32,x,b-20,x,b-bend),(x,y)],None,c,4)
    q.path([(369,229),(370,258,436,259,463,274)],None,purple,3)
    for j,col in enumerate([0,0,1,0,2,1,1,2,1,0,2,1,0]):
        x=[369,463,557][col]
        dot(q,x,184+45*j,[green,purple,rust][col])
    rule(q,277,749,1323,sep);q.box(277,751,1323,215,'#f6f8fb')
    q.text(305,781,'提交详情          文件更改     2          差异',16,dark,True)
    q.box(305,803,69,3,green);q.box(623,805,1,162,sep)
    for i,s in enumerate(['M    src/pursuit.cpp','M    rules/cleanup.ini']):
        q.text(317,840+i*39,s,17,green,False,MON)
    q.text(655,824,'@@ -29,5 +29,5 @@  void Pursuit::tick(Frame& frame)',16,muted,False,MON)
    q.box(625,846,975,33,'#fbe7e3');q.text(658,862,'−       trash.enqueue(target)',18,rust,False,MON)
    q.box(625,880,975,33,'#dcf3e9');q.text(658,896,'+       trash.enqueue(target);',18,green,False,MON)
    q.text(658,929,'        pointer.release();',18,dark,False,MON)
    q.box(0,966,1600,34,'#dfe6ee');fork(q,29,983,green,.73);q.text(51,982,'main       ↑ 1     ↓ 0        工作区干净',15,muted)
    q.text(1551,982,'13 次提交      ·      本地仓库',15,muted,False,UI,'r');q.finish('log')
    q=Art(605,222,3,white)
    q.box(0,0,605,222,None,0,'#bec6d0',2)
    q.box(1,1,603,43,'#f1f4f7')
    fork(q,26,23,green,.82);q.text(52,22,'创建分支',18,dark,True)
    q.text(32,75,'分支名称',16,muted);q.box(136,56,434,39,WH,5,'#397fc5',2)
    q.text(149,76,'keep/invoice',21,dark,True,MON);q.box(293,64,1.3,24,dark)
    q.text(32,125,'起始位置',16,muted);q.text(146,125,'main',18,green,True,MON)
    q.box(34,171,16,16,green,3);q.mid(42,178,'✓',13,WH,True)
    q.text(62,178,'立即切换',15,dark)
    q.box(453,159,117,42,'#1d6a5d',5);q.mid(511,180,'创建',17,WH,True);q.finish('branch')
    q=Art(570,305,3,white);q.box(0,0,570,305,None,1,'#b5bfc7',2);q.box(2,2,566,42,'#eef1f5')
    q.text(21,22,'合并冲突    /    rules/cleanup.ini',17,dark,True)
    for i,s in enumerate(['<<<<<<< HEAD','action = keep','=======','action = delete','>>>>>>> cleanup']):
        y=70+i*38
        q.box(3,y-19,564,38,['#ccebe2','#e1f4ec','#f4f4f6','#ffebe4','#f8d8cf'][i])
        q.text(20,y,str(31+i),16,muted,False,MON);q.text(72,y,s,21,[green,green,muted,rust,rust][i],i%2==0,MON)
        if not i:q.text(453,y,'当前更改',16,green)
        if i==4:q.text(453,y,'传入更改',16,rust)
    q.text(23,271,'未合并    1 个文件',17,rust,True);q.text(363,269,'接受当前    |    接受传入',14,muted)
    q.finish('conflict')
    q=Art(741,540,2.6)
    for weight,tone in [(12,'#eefdfffd'),(5,'#0b7563')]:
        q.path([(19,517),(19,365,243,424,243,312),(243,22)],None,tone,weight)
    for x,y in [(19,517),(243,312),(243,157),(243,22)]:dot(q,x,y,green,9)
    pill(q,283,22,'keep/invoice',green,'#c2ebdd',167)
    q.finish('rail')
    q=Art(499,47,3)
    q.box(1,1,497,45,'#fffdf6',5,'#cabb9f');q.text(16,22,'合并已暂停',18,rust,True);q.text(154,22,'请先解决所有冲突',17,dark)
    q.finish('halt')
def base(t):draw('log',800,500,0,1600,1000)
def play(t,nxt):
    params=key(t,[(0,800,500,1,0,0,0,38,.0015),(.9,800,500,1,0,0,0,38,.0015),
      (1.91,674,481,1.174,.039,-.086,-.019,58,.003),(2.84,698,429,1.229,.08,-.089,-.017,81,.004),
      (3.58,766,439,1.351,.087,-.039,-.024,78,.004),(4.44,745,509,1.314,.11,-.065,-.035,88,.004),
      (5.65,770,467,1.153,.083,.041,.022,79,.004),(6.76,840,441,1.178,.08,.056,.026,67,.003),
      (7.56,862,457,1.303,.124,.046,-.032,117,.005),(8.64,853,487,1.301,.093,-.044,-.029,163,.006),
      (9.36,848,488,1.303,.067,-.08,.017,124,.004),(10.21,837,453,1.13,.032,-.02,.01,82,.003),
      (11.27,804,496,1.029,.021,.014,.02,89,.003),(12,800,500,1,0,0,0,58,.002)])
    camera(*params,.47)
    rect(800,500,-42,2312,1566,'33445a')
    if t>10.1 and nxt:nxt.base(0)
    u=smooth(t,10.1,11.93)
    k=1-.972*u
    x=800+184*u;y=500+435*u
    if t<10.1:base(t)
    elif u<1:
        draw('log',x,y,26*sin(pi*u),1600*k,1000*k,-.125*sin(pi*u),-.73*sin(pi*u),.162*sin(pi*u),17,alpha=1-smooth(u,.93,1),bend=(95*sin(pi*u),.91*sin(pi*u),-54*sin(pi*u),0))
    if 2.72<t<4.43:
        v=smooth(t,2.72,2.951)*(1-smooth(t,4.18,4.43))
        panel('branch',859,424,62,605*v,222*v,shadow=23*v)
    if t>4.19 and u<.96:
        p=smooth(t,4.19,6.21)
        draw('rail',720,477,0,741,540,mode=10,extra=(1,0,1,1-min(1,p*1.09)),alpha=1-smooth(t,9.96,10.1))
    P=jumps(t,[(0,474,466,78,.1,.28,0),(.67,369,557,83,-.1,.18,56),(.79,376,576,65,.15,.84,0),
       (1.34,465,392,80,.18,-.19,63),(1.51,467,413,78,.27,.74,0),(2.24,571,268,90,.33,-.08,66),
       (2.81,677,158,79,.07,.38,46),(3.03,677,171,55,.14,.86,0),(3.37,526,337,116,-.28,-.16,12),
       (3.89,371,587,81,-.43,.04,0),(4.22,368,635,65,.21,1.07,0),
       (4.83,559,516,99,.23,-.14,91),(4.99,575,522,69,.13,.85,0),
       (5.54,593,306,88,.21,-.27,58),(5.77,607,316,77,.18,.83,0),(6.12,793,191,92,.24,-.12,38),
       (6.46,1053,219,107,.29,-.18,56),(6.65,1078,237,81,-.18,1.22,0),
       (7.16,1243,361,118,.24,-.09,71),(7.39,1257,395,87,-.19,1.09,0),
       (8.01,1228,376,84,-.28,.19,23),(8.43,1227,387,81,-.11,.28,0),
       (9.12,1241,390,89,.16,.26,34),(9.54,1237,371,88,-.21,.27,0),
       (10.18,1359,299,93,.32,.13,81),(10.37,1378,326,85,.24,.83,0),
       (11.13,1252,462,157,.32,-.31,138),(12,1063,504,95,-.22,.17,28)])
    A=key(t,[(0,663,592,92,-.22),(.72,508,584,95,.047),(1.49,412,534,89,-.023),
      (2.01,510,421,91,.121),(2.64,589,288,77,.087),(3.39,745,240,83,-.31),
      (4.14,1063,492,89,.16),(4.31,1052,465,97,.04),(5.12,485,589,94,.14),
      (5.67,646,442,98,.31),(6.11,811,262,85,.32),(6.46,797,241,76,-.08),
      (6.83,813,328,88,.06),(7.18,866,453,104,-.24),(7.48,839,485,128,.17),
      (7.88,821,460,127,-.45),(8.49,911,469,163,.14),(8.83,884,458,152,-.22),
      (9.36,923,327,188,-.31),(9.52,922,345,188,.16),(9.93,916,448,182,.14),(10.46,874,580,183,-.44),
      (11.34,903,762,135,-.14),(12,931,795,97,.14)])
    if 6.43<t<11.11:
        for j in range(8):
            s=6.43+.257*j
            if t<=s:continue
            v=smooth(t,s,s+.25)
            sc=1-.02*(1-v); opacity=smooth(t,s,s+.112)*(1-smooth(t,10.13+.046*j,10.44+.047*j))
            cx=645+31*j+283*max(0,u);cy=512+19*j+10*sin(4*j)+490*u+61*(1-v)
            panel('conflict',cx,cy,56+12*j,552*sc,294*sc,(-.079+.021*j)+.15*spring(t,s+.21),shadow=18*sc,alpha=opacity)
            if j==5 and 7.76<t<9.33:arrow(t,A,[7.92,8.42,8.71],.94)
    if t<7.76 or t>=9.33:arrow(t,A,[1.12,2.7,4.14,6.41,7.34,9.76],.94)
    if 9.02<t<10.44:
        v=smooth(t,9.02,9.24)*(1-smooth(t,10.11,10.44))
        panel('halt',827,343+19*(1-v),194,446,42,shadow=11,alpha=v)
    actor(t,P,.79,[.74,1.43,2.73,3.9,4.22,4.97,5.79,6.61,7.27,9.68,10.32,11.76],.18*sin(7*t))

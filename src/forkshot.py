"""Two revisions of the same rule. The conflict jaws are drawn in front of the beak."""
from history import *
import home
red='#b94734'; pine='#047663'
def setup():
    q=Art(994,552,2.45)
    q.box(1,1,992,550,vy(0,550,'#fefefe','#f5f8fb'),12,'#8595a7',1.4)
    q.box(3,3,988,52,vy(3,52,'#f7f9fc','#e5ecf2'),9)
    fork(q,32,29,pine,1.22)
    q.text(60,28,'分支历史',18,dark,True)
    q.text(176,28,'desk-cleaner   /   rules   /   cleanup.ini',17,muted,False,MON)
    q.text(952,28,'工作区     ·     本地',16,muted,False,UI,'r')
    rule(q,1,55,992,'#c3ceda')
    for y in range(75,493,16):
        for x in range(20,980,16):q.oval(x,y,.88,.88,'#d8e1e9')
    rule(q,2,497,990,'#c1ccd4')
    smallpage(q,21,512,19,25)
    q.text(54,524,'cleanup.ini',17,dark,True,MON)
    q.text(205,524,'第 32 行',16,muted)
    q.text(327,524,'action   =',18,dark,False,MON)
    q.text(958,525,'UTF-8     ·     CRLF',15,muted,False,MON,'r')
    q.box(193,507,1,34,sep);q.box(305,507,1,34,sep)
    q.text(478,524,'delete',18,red,True,MON)
    q.text(688,524,'1  /  1',15,muted,False,MON)
    q.finish('rev')
    block('keepval','keep',89,30,18,pine,True,MON,'#f5f8fb','l')
    for i,(name,c,fill) in enumerate([('cleanup',red,'#ffe6dd'),('keep/invoice',pine,'#d5f6ea')]):
        q=Art(205,48,3)
        q.box(1,1,203,46,vy(1,47,'#fffefd',fill),9,c,1.6);fork(q,26,24,c,1)
        q.mid(118,23,name,20,c,True,MON);q.finish('tag'+str(i))
        q=Art(720,330,2.5)
        path=[(20,166),(107,166,101,43,245,43),(678,43)]if i==0 else [(20,166),(107,166,101,289,245,289),(678,289)]
        for col,size in [('#fffefd',13),(c,6),(fill,1.6)]:q.path(path,None,col,size)
        yy=43+i*246
        dot(q,240,yy,c,10);dot(q,644,yy,c,11)
        q.finish('tracks'+str(i))
        q=Art(362,134,3)
        q.box(1,1,359,132,vy(0,135,'#fffefc',fill),7,c,2)
        q.text(23,24,'32',17,muted,False,MON)
        q.text(68,24,'action = '+['delete','keep'][i],20,c,True,MON)
        rule(q,14,47,332,c)
        q.text(24,89,['传入更改','当前更改'][i],16,c,True)
        q.finish('jaw'+str(i))
    q=Art(148,112,4)
    folder(q,7,9,1.91);q.finish('kept')
    for i,(txt,c) in enumerate([('创建分支',pine),('合并', '#344c72')]):
        q=Art(162,56,3);q.box(1,1,160,54,vy(0,52,c,'#12473f' if not i else '#213655'),10,'#122d39',1)
        q.line(8,3,154,3,'#69ffffff',1)
        if i:
            q.path([(27,15),(27,40),(27,26,45,32,45,15)],None,WH,2)
            for x,y in [(27,15),(27,40),(45,15)]:q.oval(x,y,3.5,3.5,c,WH,2)
        else:fork(q,23,28,WH,1.03)
        q.mid(95,27,txt,20,WH,True)
        q.finish('forkbtn'+str(i))
    q=Art(810,268,2.75);q.box(1,1,808,266,'#fcfdff',9,'#8a98aa',1.6)
    q.box(4,3,802,49,'#eaf0f6',6);q.text(24,27,'合并冲突',20,'#9b412c',True)
    q.text(146,27,'rules/cleanup.ini',19,dark,False,MON)
    q.mid(688,27,'1 个文件未合并',16,rust,True)
    q.text(35,231,'keep/invoice    ←    cleanup',18,muted,True,MON)
    q.text(764,232,'合并暂停',18,red,True,UI,'r')
    q.finish('clash')
    q=Art(130,130,3)
    for r,c in [(63,'#e4e9ee'),(57,'#ced9e5'),(54,'#ffffff')]:q.oval(65,65,r,r,c)
    q.finish('dock')
    for i,col in enumerate([pine,red]):
        q=Art(74,74,3);q.oval(37,37,35,35,'#fefffb',col,3.5);q.oval(37,37,29,29,col)
        q.path([(20,38),(32,49),(54,25)],None,WH,5);q.finish('seal'+str(i))
def trash(x,y,z,s,a,r=0):
    shade(x+3,y+47*s,z-2,s*138,s*25,.5*a)
    for n in ('binBack','binFront'):draw(n,x,y,z,124*s,106*s,r,alpha=a)
    draw('lid',x-3*s,y-39*s,z,126*s,51*s,r-.093,alpha=a)
def keep(x,y,z,s,a,r=0):
    shade(x+5,y+43*s,z-2,s*146,s*29,.44*a)
    draw('kept',x,y,z,138*s,104*s,r,alpha=a)
def play(t):
    u=smooth(t,10.25,11.96)
    cam=key(t,[(0,800,500,1,0,0,0,38,.0015),(.98,834,487,1.29,.036,-.032,-.013,70,.003),(2.06,878,410,1.46,.062,-.026,-.029,92,.003),(3.22,729,514,1.47,.046,.058,.015,87,.003),(4.52,821,552,1.32,.027,.031,.03,81,.004),(5.67,858,532,1.305,.02,-.038,-.018,72,.003),(7.38,948,507,1.39,.095,-.058,-.028,110,.003),(8.8,874,495,1.29,.06,.047,.02,134,.004),(9.6,880,475,1.302,.025,.02,.021,139,.004),(10.28,800,500,1,0,0,0,38,.001),(12,800,500,1,0,0,0,38,.0015)])
    camera(*cam,.47)
    rect(800,500,-42,2312,1566,'33445a')
    if u:home.base(0)
    k=1-.972*u
    if u<1:draw('log',800+184*u,500+435*u,26*sin(pi*u),1600*k,1000*k,-.125*sin(pi*u),-.73*sin(pi*u),.162*sin(pi*u),20,alpha=1-smooth(u,.93,1),bend=(95*sin(pi*u),.91*sin(pi*u),-54*sin(pi*u),0))
    a=smooth(t,.10,.55)*(1-smooth(t,10.23,10.73));b=smooth(t,.35,.79)*a
    p=key(t,[(0,663,592,92,-.03),(.47,913,283,160,.39),(.91,1096,376,90,.08),(1.32,1170,413,148,.42),(1.9,1157,457,126,-.13),(2.61,1088,411,97,.04),(3.31,1099,428,89,-.17),(4.7,1083,404,112,-.09),(5.55,1116,278,119,.12),(6.24,868,344,98,.03),(6.38,868,344,92,.03),(6.92,905,497,164,-.16),(7.28,871,601,109,.12),(7.53,875,609,95,.16),(7.88,872,509,123,-.13),(8.25,837,479,125,.04),(8.68,797,514,129,.08),(8.88,798,516,125,.08),(9.16,800,528,179,-.35),(9.33,797,510,129,.16),(9.68,799,529,181,-.29),(10.25,806,507,143,.045),(10.67,840,588,126,-.16),(10.93,914,790,120,-.4),(11.49,913,852,77,.22),(12,931,795,97,.14)])
    def cursor():arrow(t,p,[.91,6.24,7.32,7.88,8.62,9.33],1.02)
    if a:
        rect(800,500,18,1850,1250,'15263a',.47*a)
        panel('rev',800,500+44*(1-a),55,994,552,shadow=26,alpha=a)
        # The shared ancestor and the two commit lines occupy fixed lanes.
        for j,start in enumerate([.92,4.67]):
            prog=smooth(t,start,start+.85)
            if prog:draw('tracks'+str(j),796,488,59,720,330,mode=8,extra=(1.02*prog,0,0,0),alpha=b)
        if t>=4.67:draw('keepval',820,748,56,93,30,alpha=a)
        draw('dock',456,489,65,112,112,alpha=b)
        sheet(455,488,69,-.06,.16,.08,.55,.405,shadow=False,opacity=b)
        for j,when in enumerate([.38,3.22]):
            y=366+j*246
            vis=a*smooth(t,when,when+.35)
            if vis<.001:continue
            s=1-.16*pulse(t,[.91,4.63][j],.17)+.14*spring(t,[.91,4.63][j])
            draw('dock',1117,y,64,133,133,alpha=vis)
            (trash if not j else keep)(1117,y,69,.83*s,vis)
            if t>[.93,4.67][j]:
                q0=[.93,4.67][j];r=.92*smooth(t,q0,q0+.19)+.21*spring(t,q0)
                draw('seal'+str(1-j),1161,y+39,74,54*r,54*r,alpha=vis)
            drag=j==0 and 6.24<t<7.4
            panel('tag'+str(j),842,y-24,67,205,48,shadow=4,alpha=vis*(.26 if drag else 1))
        if 6.24<t<7.48:
            f=smooth(t,6.24,6.47)*(1-smooth(t,7.28,7.48))
            panel('tag0',p[0]-23,p[1]-6,84,205,48,.035*sin(t*13),shadow=12,alpha=b*f)
            trash(p[0]-124,p[1]-9,86,.56,b*f)
        if 1.85<t<3.64:
            d=smooth(t,1.85,2.39)*(1-smooth(t,3.27,3.64));w=1-.115*pulse(t,3.2,.15)
            panel('forkbtn0',543,585,72,162*w,56*w,shadow=6,alpha=d)
        if 7.07<t<8.13:
            d=smooth(t,7.07,7.4)*(1-smooth(t,7.93,8.13));w=1-.13*pulse(t,7.88,.11)
            panel('forkbtn1',889,501,88,162*w,56*w,shadow=7,alpha=d)
        if t>7.94:
            vis=smooth(t,7.94,8.29)*a
            rect(808,500,90,1800,1220,'0c2234',.26*vis)
            panel('clash',800+184*u,487+435*u,110,810*k,268*k,alpha=vis)
            d=smooth(t,8.16,8.64)
            gap=116*(1-d)+25*abs(spring(t,8.64,25,6))+8*pulse(t,9.16,.17)
            if 8.32<=t<10.73:cursor()
            for i in [0,1]:
                x=800+184*u+(181+gap)*k*(1 if not i else -1)
                panel('jaw'+str(i),x,486+435*u,149,362*k,134*k,shadow=5,alpha=vis)
                (trash if not i else keep)(x+21*k,511+435*u,152,.596*k,vis)
    if t<8.32 or t>=10.73:cursor()
    if 10.05<t<10.4:
        rect(1471,19,4,44,30,'6096bc',.5*pulse(t,10.26,.19))
    P=jumps(t,[(0,474,466,78,.1,.28,0),(.41,567,508,135,.1,.55,36),(.86,768,398,123,.21,.16,74),(1.36,990,369,108,.27,.27,62),(1.53,1009,386,108,-.18,1.41,0),(1.88,894,415,149,-.52,.52,19),(2.38,631,486,116,-.19,.56,121),(2.65,522,490,128,-.1,.34,21),(2.96,480,619,135,.08,.14,0),(3.21,505,633,103,-.12,1.16,0),(3.49,545,605,151,.11,.21,0),(3.97,776,582,144,.22,.24,64),(4.28,986,638,132,-.11,.06,34),(4.63,1059,661,99,-.14,1.21,0),(4.97,984,671,137,.13,.08,31),(5.39,1097,546,120,.19,.24,12),(5.9,1243,574,123,.14,.61,10),(6.47,1238,571,114,-.17,.14,0),(7.39,1211,573,130,-.32,.34,0),(8.14,1244,556,125,.19,.14,22),(8.71,1277,564,135,.26,1.14,13),(9.07,1241,554,117,-.21,.14,0),(9.55,1268,514,129,.16,.63,21),(9.78,1283,483,133,.21,1.09,0),(10.26,1409,87,79,-.18,1.21,62),(10.64,1385,192,163,-.25,.12,0),(11.22,1273,475,180,.11,.21,41),(12,1063,504,95,-.22,.17,28)])
    actor(t,P,.78+.01*smooth(t,11.2,12),[.41,1.49,2.57,3.21,4.63,5.89,8.71,9.77,10.26,11.26],.16*sin(t*7))

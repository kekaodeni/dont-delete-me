"""Drawing of a windless day at the outer breakwater. The waterline stays level."""
from style import *
def landscape():
    rng=random.Random(16693)
    q=Art(1000,620,2)
    q.box(0,0,1000,620,vy(0,365,'#6b9caa','#9abaC0','#e6d7bb','#ffd29b'))
    q.oval(681,215,191,191,glow(681,215,190,'#ffffe5ad','#00ffecb5'))
    q.oval(681,214,47,47,'#fff3d4')
    for i in range(102):
        x=rng.uniform(-300,890);y=rng.gauss(169,64);f=rng.uniform(40,350)
        q.path([(x,y),(x+f*.24,y-1,x+f*.4,y-4,x+f,y-1),(x+f*.72,y+1,x+f*.3,y+2,x,y)],rng.choice(['#22ffefd6','#25fff2d9','#3380abb0']),None)
    # Mountain ranges in receding air
    for j,c in enumerate(['#edc297','#d7ac89','#ac9991','#82838a','#506d78','#285367']):
        def ridge(x):
            return 298+11*j+.067*(x-500)+28*sin(x/155+2.1*j)+14*sin(x/66+1.54*j)+5*sin(.063*x+j)+2.2*sin(.171*x+j)
        end=[1010,1010,1010,1010,492,297][j]
        pts=[(x,ridge(x)+rng.uniform(-1.68,1.68))for x in range(0,end,2)]
        q.poly(pts+[(end+107,394),(-2,394)],c)
    for i in range(146):
        x=rng.uniform(-10,327);y=327+23*sin(x*.008)+rng.uniform(-20,14);h=rng.uniform(3,18)
        q.box(x,y,h*1.49,h,rng.choice(['#315366','#3e6171','#d3b090','#718086']))
        q.line(x,y,x+h*1.5,y,'#e8c09b',1.7)
    q.box(0,368,1000,259,vy(368,252,'#eabf94','#92aaa9','#518594','#1e576b','#0e3a50'))
    for i in range(3250):
        y=rng.uniform(369,621);x=rng.uniform(-75,1001);s=(y-368)/252
        w=rng.uniform(1,29)*(1+1.76*s)
        col=rng.choice(['#40295460','#4ca3c7ca','#4a174958','#34f9d1a9','#409fc9c1'])
        if abs(x-680)<rng.uniform(-6,19+154*s):col=rng.choice(['#f3bf82','#fff1c3','#e7ab78','#e79e66','#ffdf9e'])
        q.line(x,y,x+w,y+rng.uniform(-.7,.75),col,.29+rng.random()*(1+1.1*s))
    for j in range(74):
        x=rng.uniform(620,710);y=rng.uniform(367,555);q.line(x,y,x+rng.uniform(2,44),y,'#fff0ad',.41+rng.random()*1.4)
    for j in range(8):
        x=rng.uniform(20,396);y=372+j*1.77;q.line(x-88,y,x+37,y,'#385268',1.1)
    # A tiny light station echoes the print in Paint.
    q.poly([(781,370),(805,360),(964,343),(1000,310),(1000,379),(918,378)],'#1e4051')
    q.poly([(880,359),(891,268),(910,268),(918,359)],'#f5e7ca')
    q.poly([(901,269),(910,268),(918,359),(898,359)],'#4a5965')
    q.box(887,287,25,18,'#a74e35');q.box(889,291,7,4,'#5b4944')
    q.box(884,261,33,10,'#193342');q.box(889,245,23,16,'#ffdf94',0,'#173442',2)
    q.poly([(884,246),(904,234),(918,246)],'#112f3c');q.line(902,225,902,237,K,1.5)
    for x in range(886,919,5):q.line(x,256,x,263,K,1)
    q.line(884,256,918,256,K,1)
    q.box(917,328,41,21,'#cab08b');q.poly([(911,328),(934,311),(967,328)],'#162e39')
    # A boat at anchor, rigging, reflected mast and a red buoy.
    hull='#103344'
    q.poly([(280,445),(467,447),(447,461),(321,462)],hull)
    q.poly([(286,447),(462,448),(451,452),(305,451)],'#f1c693')
    q.poly([(343,429),(403,429),(426,446),(334,446)],'#fff2d8')
    for j in range(4):q.box(348+14*j,434,10,5,hull)
    q.line(366,215,366,445,hull,3.6);q.line(322,292,406,292,hull,1.8)
    for x,y in [(285,445),(456,447),(401,292),(329,292)]:q.line(366,218,x,y,hull,1.05)
    q.path([(372,256),(382,296,427,368,441,405),(412,396,383,398,372,400)],'#fff1d1','#dbba91',1)
    q.poly([(361,266),(302,408),(360,399)],'#ead3b3');q.poly([(365,216),(331,225),(365,231)],'#a64329')
    q.oval(543,461,6,7,'#c65538');q.line(543,466,543,476,'#294a5c',1)
    for j in range(140):
        y=rng.uniform(464,619);x=rng.uniform(361,376)+(y-462)*rng.uniform(-.044,.044)
        w=rng.uniform(1,18)
        if j%3==1:x=rng.uniform(370,417);w*=1.3
        if j%7==3:x=337+rng.uniform(-47,65);y=464+rng.random()*12;w*=3
        q.line(x-w/2,y,x+w/2,y,'#94051e2e' if x<376 or y<480 else '#9bd9c5ab',1.26)
    for x,y,s in [(470,145,1.2),(520,109,.72),(446,125,.57),(843,131,.47),(806,155,.53)]:
        q.path([(x-s*16,y),(x-2*s,y+s,x-3*s,y+3*s,x,y+6*s),(x+3*s,y+2*s,x+6*s,y-3*s,x+18*s,y-s)],None,'#28444d',1.8*s)
    a=q.finish()
    g=np.random.default_rng(893).normal(0,3.8,size=a.shape[:2])
    a[:,:,:3]=np.clip(a[:,:,:3].astype(np.float32)+g[:,:,None],0,255)
    image('sea',a)

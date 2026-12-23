from cast import *
import random
def rand(i):return (sin(i*88.537+.234)*17244)%1
def title(q,name,c,menu,kind):
    q.window('     '+name,c)
    q.box(10,9,18,19,'#f3f5eb',0,'#172d41',.8)
    if kind==0:
        for j in range(4):q.box(12,12+4*j,14,1,'#217262')
        for j in range(3):q.box(12+j*6,12,1,13,'#217262')
    else:
        q.box(13,12,9,3,c)
        for j in range(3):q.box(13,17+3*j,12,1,c)
    q.menu(menu)
    for x in [11,368,872,1323]:
        for i in range(2):
            q.box(x+i*4,70,1,24,'#838580');q.box(x+1+i*4,70,1,24,WH)
    iconcolor='#273c54'
    for i in range(10):
        x=29+i*33;y=71
        if i==0:smallpage(q,x+3,y,17,22)
        if i==1:folder(q,x,y+3,.365)
        if i==2:
            q.box(x,y,22,22,'#445577',2,K);q.box(x+4,y,14,8,'#dedcd7');q.box(x+4,y+12,14,10,'#edece5')
            q.box(x+13,y+1,3,6,K);q.box(x+6,y+15,8,1,CI)
        if i==3:
            q.box(x+3,y,16,9,WH,0,K);q.box(x,y+6,22,12,'#929ca2',2,K)
            q.box(x+3,y+13,16,9,WH,0,K);q.box(x+3,y+9,3,2,'#73e38d')
        if i==4:
            smallpage(q,x+2,y,15,21);q.oval(x+12,y+11,6,6,'#7edfefef',K,1.4);q.line(x+17,y+16,x+22,y+21,K,3)
        if i==5:
            q.line(x+1,y+2,x+14,y+16,K,1.5);q.line(x+19,y+3,x+7,y+16,K,1.5)
            for j in [5,16]:q.oval(x+j,y+18,3,3,None,NA,2)
        if i==6:
            for j in [0,6]:smallpage(q,x+j,y+j,14,17)
        if i==7:
            q.box(x+2,y+2,17,18,'#9c6d29',0,K);q.box(x+7,y,7,5,CI,1,K);smallpage(q,x+9,y+8,13,14)
        if i in (8,9):
            q.p.save();q.p.translate(x+11,y+11);q.p.scale(1 if i==8 else -1,1)
            q.path([(-9,0),(-4,-9,10,-8,9,5)],None,NA if i==8 else '#878982',2)
            q.poly([(-10,-6),(-11,3),(-2,2)],NA if i==8 else '#878982');q.p.restore()
    for x,w,txt in [(389,176,'宋体' if kind else '等线'),(573,81,'小四' if kind else '11')]:
        q.bevel(x,69,w,25,'#fffefb',True)
        q.text(x+8,81,txt,15);q.bevel(x+w-23,71,20,21)
        q.poly([(x+w-18,79),(x+w-8,79),(x+w-13,85)],K)
    for j in range(3):
        x=687+j*33
        q.mid(x,81,'BIU'[j],20,K,True,'Georgia')
        if j==2:q.box(x-8,91,16,1,K)
    for j in range(3):
        for i in range(5):
            n=20-6*(i%2)
            q.box(777+30*j+(20-n)*j/2,73+i*4,n,1.45,iconcolor)
    for j,k in enumerate((['¥','%','0.0','↤','↦','▥','¶','Σ','ƒx','Ω'] if not kind else ['¶','≡','Ⅰ','↤','↦','▥','Ω','A','▦','※'])):
        x=906+j*39
        if j==7 and not kind:q.bevel(x-17,68,33,28,'#eeeae2')
        q.mid(x,81,k,20 if j!=2 else 15,NA if j in (0,5,7,9)else K,True,'Cambria')
    q.bevel(1343,69,91,25,WH,True);q.text(1351,81,'100%',15,K,False,MON)
    q.poly([(1412,80),(1422,80),(1417,85)],K)
    q.text(1454,81,'简体中文',15)
    q.box(4,100,1591,1,'#858880');q.box(4,101,1591,1,WH)
def block(name,s,w,h,sz,f=K,b=True,font=UI,bg=None,align='m',res=3):
    q=Art(w,h,res,bg);q.text(w/2 if align=='m' else 5 if align=='l' else w-5,h*.47,s,sz,f,b,font,align,w-10);q.finish(name)
def actor(t,p,scale,hits,twist=0,flip=0,depth=0,shadow=True,stretch=0):
    x,y,z,a,b=p
    wave=sum(spring(t,k,33,6.4)for k in hits)
    sheet(x,y,z,a+.089*wave,b+.213*wave,.21*sin(t*7.1)+.65*wave+.65*twist,.52+.17*cos(9*t)+.81*wave+.32*flip,scale,-.077+.25*wave+flip,.183*sin(t*4.77)+.11*wave+twist,ground=depth,shadow=shadow,stretch=stretch)
def arrow(t,p,hits,scale=.95,white=0):
    x,y,z,a=p
    pointerAt(t,x,y,z,a+.078*sum(spring(t,k)for k in hits),scale,sum(pulse(t,k,.131) for k in hits),white)

ICE='#e2e9ef';DIM='#a0a9b4';line='#46505d';BLUE='#6dc1fb';AMBER='#ffc47c'
def chrome(q,title,menu=(),clr='#242934'):
    q.box(0,0,1600,40,vy(0,40,clr,'#202531'));q.box(0,39,1600,1,'#111620')
    q.box(16,11,19,17,None,3,'#9cced2',1.5);q.path([(17,25),(26,15),(33,24)],None,'#a8dce5',1.7)
    x=52
    for k in menu:x+=q.text(x,19,k,15,ICE)+24
    q.mid(895,19,title,15,ICE)
    for x in [1471,1519,1567]:
        if x==1471:q.line(x-5,22,x+5,22,ICE)
        if x==1519:q.box(x-5,14,10,10,None,1,ICE,1.1)
        if x==1567:q.line(x-5,14,x+5,24,ICE,1.2);q.line(x-5,24,x+5,14,ICE,1.2)
def rule(q,x,y,w,f='#404753'):q.box(x,y,w,1,f)
def field(q,x,y,w,name,sz=14):
    q.box(x,y,w,26,'#1e2229',4,'#535961',1);q.text(x+9,y+12,name,sz,'#e2e7e8',maxw=w-24)
    q.path([(x+w-17,y+10),(x+w-13,y+15),(x+w-9,y+10)],None,DIM,1.3)
def cross(q,x,y,s,f,l=1):
    q.line(x-s,y,x+s,y,f,l);q.line(x,y-s,x,y+s,f,l)
def mesh(q,x,y,w,h,n=8,f='#e0e1df'):
    q.box(x,y,w,h,WH)
    for i in range(int(w/n)):
        for j in range(int(h/n)):
            if (i+j)%2:q.box(x+i*n,y+j*n,n,n,f)
def plate(name,x,y,w,h,dx,dy,p,d=0,ang=0):
    # Each programme plane leaves around its own long axis.
    if p>=1:return
    draw(name,x+p*dx,y+p*dy,d+112*sin(pi*p),w,h,ang*p,-.41*p,.83*p,17,bend=(44*p,.93*p,67*p,12*p))
def ink(q,name,sigma=3):
    a=q.finish();noise=np.random.default_rng(180).normal(0,sigma,a.shape[:2])
    a[:,:,:3]=np.clip(a[:,:,:3].astype(np.float32)+noise[:,:,None],0,255)
    image(name,a)

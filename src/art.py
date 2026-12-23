from draw import *
import cv2
from PySide6.QtGui import QPainter, QImage, QPen, QFont, QFontMetricsF, QBrush, QLinearGradient, QRadialGradient, QPolygonF,QPainterPath,QColor
from PySide6.QtCore import Qt,QRectF,QPointF
cv2.setNumThreads(3)
NONE=Qt.PenStyle.NoPen
WH='#ffffff';K='#233039';BG='#d2d0c7';CI='#b7b8b2';NA='#122e62';RED='#bc3f2a'
MON='Consolas';UI='Microsoft YaHei';SER='Source Han Serif SC';SAN='Tahoma'
def color(s):return QColor(s) if isinstance(s,str) else s
def LG(x,y,X,Y,*stops):
    g=QLinearGradient(x,y,X,Y)
    for i,k in enumerate(stops):
        if isinstance(k,tuple):a,b=k
        else:a,b=i/(len(stops)-1),k
        g.setColorAt(a,QColor(b))
    return g
def vx(x,w,*c):return LG(x,0,x+w,0,*c)
def vy(y,h,*c):return LG(0,y,0,y+h,*c)
def glow(x,y,r,c1,c2):
    g=QRadialGradient(x,y,r);g.setColorAt(0,QColor(c1));g.setColorAt(1,QColor(c2));return g
class Art:
    def __init__(self,w,h,res=2,bg=None):
        self.img=QImage(round(w*res),round(h*res),QImage.Format.Format_RGBA8888);self.img.fill(QColor(bg) if bg else Qt.GlobalColor.transparent)
        self.p=QPainter(self.img);self.p.scale(res,res);self.p.setRenderHints(QPainter.Antialiasing|QPainter.TextAntialiasing);self.w=w;self.h=h
    def finish(self,k=None):
        self.p.end()
        a=np.frombuffer(self.img.bits(),np.uint8).reshape(self.img.height(),self.img.width(),4).copy()
        if k:image(k,a)
        return a
    def line(self,a,b,x,y,f=K,m=1):
        self.p.setPen(QPen(color(f),m));self.p.drawLine(QPointF(a,b),QPointF(x,y))
    def style(self,f,s=None,m=1):
        self.p.setPen(QPen(color(s),m) if s else NONE);self.p.setBrush(QBrush(color(f)) if f else Qt.NoBrush)
    def box(self,x,y,w,h,f,r=0,s=None,m=1):
        self.style(f,s,m)
        self.p.drawRoundedRect(QRectF(x,y,w,h),r,r)
    def oval(self,x,y,w,h,f,s=None,m=1):
        self.style(f,s,m);self.p.drawEllipse(QRectF(x-w,y-h,w*2,h*2))
    def poly(self,pts,f,s=None,m=1):
        self.style(f,s,m)
        self.p.drawPolygon(QPolygonF([QPointF(*p) for p in pts]))
    def path(self,pts,f=None,s=K,m=1):
        self.style(f,s,m)
        a=QPainterPath(QPointF(*pts[0]))
        for row in pts[1:]:
            if len(row)==2:a.lineTo(*row)
            else:a.cubicTo(*row)
        self.p.drawPath(a)
    def text(self,x,y,txt,size=15,f=K,b=False,font=UI,anchor='l',maxw=None,space=0):
        font=QFont(font);font.setPixelSize(int(size));font.setBold(b)
        if space:font.setLetterSpacing(QFont.AbsoluteSpacing,space)
        self.p.setFont(font);self.p.setPen(QColor(f));me=QFontMetricsF(font);w=me.horizontalAdvance(txt)
        self.p.save();self.p.translate(x,y)
        if maxw and w>maxw:self.p.scale(maxw/w,1)
        self.p.drawText(QPointF(-w/2 if anchor=='m' else -w if anchor=='r' else 0,(me.ascent()-me.descent())*.5),txt)
        self.p.restore();return w
    def mid(self,x,y,text,size=15,f=K,b=False,font=UI,cap=None,space=0):return self.text(x,y,text,size,f,b,font,'m',cap,space)
    def bevel(self,x,y,w,h,f=BG,down=False,m=1):
        self.box(x,y,w,h,f)
        for i,(a,b) in enumerate([(WH,'#494b4f'),('#eceae2','#838586')]):
            if down:a,b=b,a
            l=x+i*m;r=x+w-(i+1)*m;t=y+i*m;d=y+h-(i+1)*m
            self.box(l,t,r-l+m,m,a);self.box(l,t,m,d-t+m,a);self.box(l,d,r-l+m,m,b);self.box(r,t,m,d-t+m,b)
    def dash(self,x,y,w,h,col=K,m=.8,d=2):
        pen=QPen(QColor(col),m);pen.setDashPattern([d,d]);self.p.setPen(pen);self.p.setBrush(Qt.NoBrush);self.p.drawRect(QRectF(x,y,w,h))
    def button(self,x,y,w,h,txt,hot=False):
        if hot:self.box(x-1,y-1,w+2,h+2,'#282928',1)
        self.bevel(x,y,w,h)
        if hot:self.dash(x+4,y+4,w-9,h-9,'#575755')
        self.mid(x+w/2,y+h/2-1,txt,15,'#151719')
    def window(self,title,col='#14387c',inact=False,ic=''):
        w,h=self.w,self.h;self.bevel(0,0,w,h)
        self.box(4,4,w-8,29,vx(4,w-8,'#656967','#9b9c94') if inact else vx(0,w,col,'#4177a9'))
        self.text(12,18,title,15,WH,True,maxw=w-112)
        for i in range(3):
            x=w-74+i*22;self.bevel(x,9,20,19)
            if i==0:self.box(x+5,22,9,2,'#1b1d1d')
            elif i==1:self.box(x+4.5,13.5,10,9,None,0,K);self.box(x+5,14,9,1,K)
            else:
                self.line(x+6,14,x+14,22,K,1.75);self.line(x+14,14,x+6,22,K,1.75)
    def menu(self,labels):
        x=13
        for j,t in enumerate(labels.split(' ')):
            self.text(x,48,t,14,'#1a1f20');x+=max(71,len(t)*12+13)
        self.box(4,62,self.w-8,1,'#8f928b');self.box(4,63,self.w-8,1,WH)
def brushed(x,w):
    return vx(x,w,'#425360','#fbffff','#849aa1','#4a626e','#cededf','#f7ffff','#69787e','#2f4350','#d0d9da')
def smallpage(q,x,y,w,h):
    q.poly([(x,y),(x+w*.7,y),(x+w,y+w*.3),(x+w,y+h),(x,y+h)],vy(y,h,'#fffef6','#e1dfcf'),'#585f5e',1)
    q.poly([(x+w*.7,y),(x+w,y+w*.3),(x+w*.7,y+w*.3)],'#b4bdc3','#5a6362',.7)
    for j in range(5):q.box(x+w*.15,y+h*(.36+j*.105),w*(.45 if j==4 else .7),h*.022,'#525e60')
def folder(q,x,y,s):
    q.p.save();q.p.translate(x,y);q.p.scale(s,s)
    q.poly([(0,4),(4,0),(25,0),(31,6),(65,6),(65,48),(1,48)],vy(0,45,'#fce59a','#c08835'),'#725429',1.3)
    q.line(3,3,24,3,WH);q.box(6,10,54,34,'#fffef2',1,'#866647')
    for i in range(3):q.box(11,12+i*3,43,1,'#8d9599')
    q.poly([(0,18),(60,18),(66,15),(70,15),(64,49),(0,49)],vy(17,30,'#fff1a9','#efc770','#e2aa48'),'#745121',1.1)
    q.line(2,19,59,19,WH,1.4);q.line(2,47,62,47,'#ffdf79',1)
    q.box(8,26,19,7,'#f9ecbe',.8,'#bd9448',.5);q.line(11,29,23,29,'#b9a46c',.9)
    q.p.restore()
def paper(pdf=False):
    q=Art(480,620,2.5)
    q.box(0,0,480,620,LG(21,0,412,617,'#fffef5','#f9f5e7','#eee9da'))
    q.box(10,0,2,620,'#e1d4b9');q.box(14,0,1,620,WH)
    q.box(47,0,2,584,'#dfb6a1');q.box(52,0,.8,584,'#ddc7ad')
    q.text(83,63,'THESIS     /     2026',18,'#71716d',True,MON,space=1.4)
    q.box(83,93,182,4,'#303941');q.text(78,167,'毕业论文',64,'#1e303e',True,SER,space=1.8)
    q.box(82,220,348,3,'#435563');q.box(82,228,348,1,'#64767b')
    for j,d in enumerate([.95,.98,.81,1,.64,.0,.97,.86,1,.51]):
        if d:q.box(83,266+j*22,344*d,6,'#60717a' if j%3==0 else '#86908b',1.6)
    q.box(81,514,351,1,'#b7b4a4')
    q.mid(381,557,'01',27,'#607079',False,MON);q.box(329,546,1.8,26,'#b3a895')
    q.box(0,514,191,76,'#b6a290',2);q.box(0,507,188,76,vy(508,76,'#c8492b','#ae341d','#bd4326'),2)
    q.box(0,509,187,2,'#e98964');q.mid(97,541,'PDF' if pdf else 'TXT',51,'#fff4dc',True,MON,space=5)
    q.path([(341,467),(375,418,366,497,417,435)],None,'#b34830',5);q.line(364,471,424,451,'#c9593c',3)
    a=q.finish();rng=np.random.default_rng(10);g=rng.standard_normal(a.shape[:2],np.float32)
    noise=g*2+cv2.GaussianBlur(g,(0,0),3,.5)*6
    a[:,:,:3]=np.clip(a[:,:,:3].astype(np.float32)+noise[:,:,None],0,255)
    image('pdf' if pdf else 'page',a)
def pointer():
    size=640;h=840
    mask=np.zeros((h,size),np.uint8)
    cv2.fillPoly(mask,[np.int32([[27,25],[610,473],[369,483],[506,739],[365,808],[238,544],[31,737]])],255,lineType=cv2.LINE_AA)
    mask=cv2.GaussianBlur(mask,(21,21),4)
    dist=cv2.distanceTransform(np.uint8(mask>=128),cv2.DIST_L2,5)
    yy,xx=np.mgrid[:h,:size].astype(np.float32);xx/=size;yy/=h
    ds=cv2.GaussianBlur(dist,(15,15),3.2)
    dx=cv2.Sobel(ds,-1,1,0,ksize=3)/8;dy=cv2.Sobel(ds,-1,0,1,ksize=3)/8
    edge=dx*.62+dy*.71
    t=xx*.61+yy
    rim=51+edge*32+13*np.cos(t*14)
    val=np.where(ds<7,19,np.where(ds<14,rim+edge*35+51,np.where(ds<25,rim*.57,np.where(ds<40,184+edge*66+np.cos(t*15)*14,247-yy*40-9*xx+5*np.cos(t*7)))))
    val+=np.exp(-((ds-40)/3)**2)*17
    a=np.dstack([val-7,val,val+8,mask]).clip(0,255).astype(np.uint8)
    image('arrow',a)
    z=cv2.copyMakeBorder(mask,170,170,170,170,cv2.BORDER_CONSTANT)
    sh=cv2.GaussianBlur(cv2.resize(z,(245,295)),(0,0),9)
    image('arrSh',np.dstack([np.full_like(sh,255)]*3+[sh]))
def basket():
    # Transparent steel weave, with distinct rear and near lip.
    q=Art(340,292,4)
    q.oval(170,62,158,54,brushed(12,315),'#152c35',2)
    q.oval(170,58,149,48,vy(11,92,'#203139','#628085','#1c353a','#071b21'),'#f4feff',2.3)
    for j in range(18):
        x=170+145*cos(j*.36);y=59-43*sin(j*.36)
        if y<56:q.line(x,y+2,x+(170-x)*.16,91,'#316068',1.1)
    q.oval(170,73,137,31,vy(42,62,'#234345','#102e35','#061c1f'));q.finish('binBack')
    q=Art(340,292,4)
    q.oval(170,237,117,44,brushed(53,234),'#23383e',1.5);q.oval(170,228,116,38,'#203d43')
    def point(a,t):return (170+(151-36*t)*sin(a),62+t*175+(53-16*t)*cos(a))
    body=[point(-pi/2+j*pi/100,0)for j in range(101)]+[point(pi/2-j*pi/100,1)for j in range(101)]
    q.poly(body,vx(13,315,'#21343a','#407079','#1d363d','#0d2731','#47636a','#17323a'))
    for direction in (-1,1):
        for j in range(-36,37):
            ps=[]
            for k in range(41):
                u=k/40;a=j*.092+direction*u*.98
                if abs(a)<pi/2:ps.append(point(a,u))
            if len(ps)>1:
                t=(ps[len(ps)//2][0])/340
                tone=int(122+82*cos(11*t-3)+30*sin(24*t))
                q.path(ps,None,'#10272c',3.9);q.path(ps,None,QColor(tone,tone+11,tone+15).name(),2.35)
                q.path([(x-.5,y-.65)for x,y in ps],None,'#96f2ffff',.63)
    for k in [0,1]:
        edge=[point(-pi/2+j*pi/100,k) for j in range(101)]
        for dz,col,l in [(7,'#152931',13),(4,brushed(14,310),13),(-1,'#ebf8f7',2.2),(8,'#4d676b',2)]:
            q.path([(x,y+dz)for x,y in edge],None,col,l if not k else l*.67)
    q.finish('binFront')
    q=Art(334,134,4)
    q.oval(167,77,159,49,brushed(8,318),'#27434b',1.2);q.oval(167,65,159,50,vy(15,100,'#f9fffe','#a8bdc1','#5b787e'),'#e7f1ee',2)
    q.oval(167,62,138,39,None,'#799698',1.4);q.oval(167,64,138,39,None,'#e3efef',1)
    q.box(126,38,84,26,'#507579',7);q.box(127,32,83,26,brushed(128,82),6,'#49636b');q.box(140,43,58,16,'#486672',4)
    q.finish('lid')
def load_common():
    paper();pointer();basket()

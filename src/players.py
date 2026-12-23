"""Expressive single-note player for the original score.
Written notes are concert pitch. Loudness is a performance offset in dB.
Natural attacks, releases, vibrato and pitch detail are from the individual takes."""
from soundstage import *
from collections import defaultdict
sustains={'vn','vl','va','vc','bs','vt','ct','bn','cl','fl','ob','hn'}
plucks={'hp','pn','vp','ap','cp','bp'}
# Mid/side width, seat, bass cut, timbre and room amount by desk.
seats={
 'vp':(-.43,76,.87,-14),'vn':(-.43,100,.98,-12.4),'vt':(-.48,150,.95,-12),'vs':(-.38,95,.87,-13.2),
 'vl':(-.24,138,.46,-13.8),
 'ap':(.08,82,.78,-14.4),'va':(.07,70,.79,-13),'as':(.08,74,.80,-13.2),
 'cp':(.34,46,.74,-15.3),'vc':(.34,43,.8,-13.4),'cs':(.31,50,.82,-13.5),'ct':(.29,45,.92,-12.5),
 'bp':(.11,30,.46,-15.7),'bs':(.13,32,.6,-14.1),
 'hp':(-.44,57,.68,-12.7),'pn':(.29,56,.67,-14.1),
 'cl':(-.095,102,.67,-13.5),'ck':(-.09,90,.6,-13.4),'fl':(-.27,165,.68,-13.4),'fs':(-.24,174,.61,-13.3),
 'bn':(.225,61,.71,-13.9),'bt':(.23,63,.61,-13.6),'ob':(.11,157,.67,-12.9),
 'hn':(.16,47,.89,-11.8),'hf':(.22,63,.71,-11.9)}
def pitch(p):
    if type(p)!=str:return p
    return (int(p[-1])+1)*12+('C D EF G A B'.index(p[0]))+p.count('#')-p.count('b')
def take(v,p,j):
    # Round-robin for short notes. Prefer closer tuning when equidistant.
    choices=takes[v]
    near=min(choices,key=lambda r:abs(r['note']-p)+.003*abs(r['cents']))
    alt=[r for r in choices if r['note']==near['note']]
    return alt[j%len(alt)]
def get_note(r,trans,d,hold,pluck,vel,tied=False,jitter=0.):
    v=r['id'];x,s=raw(str(Path('voices/VSCO')/r['path']))
    ratio=s/sr*2**(trans/12)
    # Closing the bow gently while keeping the real rasp and pitch motion.
    onset=r['ms']*.001
    if hold:
        bow=v in ('vn','vl','va','vc','vt','ct','bs')
        attack=(.087 if bow else .046)
        if tied:attack*=.73
        lead=(.114 if bow else .063) if not tied else (.085 if bow else .046)
        q=1.03 if tied else 0.
        pos=max(0,onset+(.053 if bow else -.021)+jitter+q)
        release=min(max(d*.34,.087),.263) if not tied else min(.123,max(.084,d*.26))
        limit=d+lead+release
    elif pluck:
        pos=max(0,onset-.024)
        lead=(onset-pos+.013)/ratio*s/sr
        release=min(max(.095,d*.68),.65 if v in ('hp','pn','cp','bp') else .216)
        attack=.00095
        limit=d+lead+release
    else:
        pos=max(0,onset-.019)
        lead=(onset-pos+(.047 if v in ['vs','cs','as','hf'] else .025))/ratio*s/sr
        release=min(.179,.069+.28*d)
        limit=d+lead+release
        attack=.0013
    a=scale_time(x[round(s*pos):],ratio,dur(limit))
    rel=min(release,len(a)*.43/sr)
    if not hold:rel=min(rel,.104 if len(a)<dur(limit)-10 else 1.0)
    fade(a,attack,rel)
    if hold:
        # Dynamic bow pressure and breath. Loudness contour in addition to the recorded vibrato.
        n=len(a);mid=lead+d
        a*=curve(n,[(0,-4 if not tied else -2),(lead+.027,0),(lead+.55*d,.8),(mid,-1.65 if d>.4 else -.4),(mid+rel,-3.5)])[:,None]
    # A dark-to-open spectrum, with retained bow and key air, variable with the player.
    hi=(10800 if hold else 12100)*np.clip(1+(vel+2)*.034,.59,1.17)
    a=eq(a,seats[v][1],hi)
    if v in ['vn','vt','vs','va','as','vl','ob']:a=bell(a,3120,.76,-2.9 if v!='ob' else -3.3)
    if v in ['fl','fs','ck','cl']:a=bell(a,2720,.86,-1.45)
    if v in ['hp','pn']:a=bell(a,4050,1,-1.55)
    a/=strong(a,.036 if hold else .028,.18 if hold else .076)
    return lead,a
def perc_clip(i,d,rate=1,offset=0):
    row=takes['percussion'][i]
    a,s=raw(str(Path('voices/VSCO')/row['path']))
    pos=round(s*offset);x=scale_time(a[pos:],rate*s/sr,dur(d))
    x=eq(x,28 if i in (1,2,9,10) else 125,11900)
    fade(x,.001 if i!=9 else .055,min(.318,.34*d))
    x/=strong(x,.022,.048)
    return x
class Orchestra(Stage):
    def __init__(self):
        super().__init__('chamber','hall',54823)
        self.repeat=defaultdict(int)
    def note(self,v,t,p,d=.3,g=-3,link=False,end=0.,pan=None,wet=None,exact=False):
        if type(p) in [list,tuple]:
            for j,h in enumerate(p):
                self.note(v,t+.008*j,h,d,g-1.6,link,end,pan,wet,exact)
            return
        p=pitch(p)
        assert p>0 and .045<=d<=6 and -30.<g<9.,(v,t,p,d,g)
        seat,lo,w,s=seats[v]
        j=self.repeat[v,p];self.repeat[v,p]+=1
        r=take(v,p,j)
        hold=v in sustains
        R=self.rng.normal
        cents=np.clip(r['cents'],-31,31)*(.66 if hold else .80)
        cents+=R(0,1.55 if hold else 2.2)
        t0=t if exact else t+np.clip(R(.003 if hold else .001,.009 if hold else .0067),-.021,.023)
        vl=g+R(0,.41)
        length=d*np.clip(R(1,.024 if hold else .055),.895,1.1)
        rr=(p-r['note'])-cents*.01
        lead,a=get_note(r,rr,length,hold,v in plucks,vl,link,jitter=min(.14,self.rng.uniform(0,.03)+.048*min(j,4)))
        if end:a*=curve(len(a),[(0,0),(lead,0),(length+lead,end)])[:,None]
        # Leave headroom for bow unisons, brass and treble woodwinds.
        gain={'bp':1.2,'bs':-.1,'cp':.67,'vc':-.4,'cs':.58,'bt':-.65,'bn':-.63,'fl':-1.68,'fs':-1.13,'ck':-.65,'cl':-1.15,'ob':-2.4,'vn':-1.4,'vt':-1.75,'vs':-.35,'va':-.92,'vl':-1.47,'hn':-.93,'hf':-.63,'hp':.66}.get(v,0)
        self.put(t0,a,vl+gain,seat+R(0,.019) if pan is None else pan,s if wet is None else wet,w,lead=lead,name=v,
            details=dict(note=p,intended=round(t,5),length=round(length,4),take=r['path'],transpose=round(rr,3),legato=link))
    def line(self,v,events,level=0,shift=0):
        for t,p,d,g,*tail in events:self.note(v,t+shift,p,d,g+level,*tail)
    def run(self,v,t,beat,notes,level=-4,length=.78,accent=(0,-2,-1,-2.75),connect=False):
        for i,p in enumerate(notes):
            if p is None:continue
            start=t+beat*i
            self.note(v,start,p,beat*length,level+accent[i%len(accent)],link=connect and i>0 and notes[i-1]!=None)
    def harp(self,t,notes,step=.058,g=-8,d=.8,pan=None):
        for i,p in enumerate(notes):
            self.note('hp',t+i*step,p,d-i*.02,g+math.sin(i*.88)*1.3,pan=pan)
    def drum(self,i,t,g=-5,d=.86,rate=1,pan=.1,send=-12,offset=0,rise=0):
        x=perc_clip(i,d,rate,offset)
        if rise:x*=curve(len(x),[(0,-rise),(d*.8,0)])[:,None]
        self.put(t,x,g,pan,send,.87,lead=0,name='pc',details=dict(take=takes['percussion'][i]['path'],rate=rate))
    def chord(self,t,d,notes,g,end=0,voices=('bs','vc','va','vn'),link=False):
        for i,(v,p) in enumerate(zip(voices,notes)):
            if p!=None:self.note(v,t+i*.007,p,d,g+[0,-1.1,-2,-1.7,-1.6][i],link,end)

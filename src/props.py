"""Close-miked gestures and synthesized objects, synchronised to absolute film time.
The recorded part is selected from single strikes and short turns, never effect tracks or phrases."""
from soundstage import *
from players import perc_clip
from collections import Counter

def normalized(a,lo,hi,frame=.018):
    y=eq(a,lo,hi)
    return y/strong(y,frame,.092)

def source(name):
    file='voices/hits/'+name+'.wav'
    if not Path(file).exists():file='voices/props/'+name+'.mp3'
    return raw(file)

# Measured transient centres, in source seconds, for manual sound editing.
PRESS=(.514,1.726,3.268,5.368,7.413,10.037,12.437,15.555,17.944,20.563,23.202,26.764)
RELEASE=(.644,1.856,3.377,5.478,7.503,10.172,12.561,15.674,18.094,20.703,23.332,26.859)
KEY=(.090,.226,.5,.589,.733,.848,.933,1.023,1.142,1.282,1.402,1.467,1.633,1.776,1.862,1.995,2.12,2.195,2.36)
FLIGHTS=(.635,1.075,1.855,2.27,2.75,3.04,3.85,4.345,4.875,5.575,6.305,6.84,7.19,8.575,8.89,9.405,10.855,11.29)
PAGES=(1.187,2.030,5.148,6.974,7.259,7.558,8.181)
PLY=(.215,.49,.665,1.27,1.485,2.945,3.13,3.59,4.045,4.785,5.23,6.045)
HINGE=(.561,1.366,6.12,6.446,6.67,6.885,7.175,7.585,7.805,13.825,14.145,20.14,20.55,21.135)
CROP={'metal-clang':.002,'glass-clink':.002,'book-flip':.003,'book-place':.045,
      'card-place-1':.155,'card-place-2':.165,'card-fan':.46,'cloth-1':.055,'cloth-2':.052,'punch-soft':.01,
      'door-close-1':.197,'door-close-2':.268,'die-throw':.003}
class Props(Stage):
    def __init__(self,tag,room,seed):
        super().__init__(tag,room,seed);self.count=Counter()
        self.cues=[]
    def rnd(self,a,b):return float(self.rng.uniform(a,b))
    def next(self,k,ls,step=1,offset=0):
        j=self.count[k];self.count[k]+=1
        return ls[(offset+j*step)%len(ls)]
    def mark(self,t,label,kind,pan=0):
        self.cues.append(dict(at=round(float(t),5),frame=round(t*60),label=label,kind=kind,pan=pan,bus=self.tag))
    def sample(self,name,t,g,p=0,speed=1,hit=None,pre=.042,post=.149,low=80,high=10400,wet=-16.4,end=None,width=.37,reverse=False):
        src,f=source(name)
        if hit is None:hit=CROP[name]
        start=max(0.,hit-pre*speed);stop=min(len(src)/f,hit+post*speed)
        a=src[round(start*f):round(stop*f)]
        y=scale_time(a,f/sr*speed)
        lead=(hit-start)/speed
        fi=min(.014,.44*lead,.175*len(y)/sr)
        fade(y,max(.00021,fi),min(.032,.34*(stop-hit)/speed))
        y=normalized(y,low,high,.0136 if len(y)<dur(.158) else .0224)
        if reverse:y=y[::-1].copy();lead=len(y)/sr-lead
        self.put(t,y,g,p,wet,width,end,lead,name,dict(cue=round(hit,5),ratio=round(speed,4),back=bool(reverse)))
    def body(self,tag,t,g,p,root,parts,dec=.11,touch=.00083,bend=0.,wet=-15.6,end=None,hi=11200,lo=49):
        # Damped plate modes with differing decay lengths, slightly flexible pitch and a soft moving attack.
        u=arr(min(3.4,5.42*dec+.009))
        y=np.zeros_like(u);f0=root
        for i,(ratio,a,factor) in enumerate(parts):
            freq=f0*ratio
            if freq>15000:continue
            drift=self.rnd(-.00095,.00095)
            phi=math.tau*(freq*((1.+drift)*u+bend*.028*(1-np.exp(-u/.028))))
            wave=np.sin(phi+self.rnd(-.21,.12))
            loss=np.exp(-u/(dec*factor))
            y+=a*wave*loss
            if i in [1,3,4] and freq>600:
                y+=a*.23*np.sin(phi*(1+self.rnd(.0021,.00773))+.5)*np.exp(-u/(dec*factor*.77))
        fade(y,touch,.025)
        y=normalized(y,lo,hi)
        self.put(t,y,g,p,wet,end=end,name=tag,details=dict(Hz=round(root,3)))
    def contact(self,t,p,g=-6.5,scale=1.,hard=False):
        if hard:
            self.sample('punch-soft',t,g-4,p,.92*scale,post=.24,low=46,high=1080,wet=-16.7)
        self.body('desk · contact',t,g-1.75,p,self.rnd(112,138)*scale,
            [(1,.67,1),(1.64,.73,.62),(2.34,.84,.78),(3.94,.47,.57),(5.27,.19,.36),(7.05,.18,.4),(10.2,.13,.28)],
            .031 if not hard else .058,.00144,.128,-16,hi=3720)
    def foley_perc(self,t,p,i,g,d,ratio,off=0,wet=-14.22,end=None):
        x=perc_clip(i,d,ratio,off)
        self.put(t,eq(x,55,8460),g,p,wet,.63,end,name='pit · '+str(i),details=dict(take=takes['percussion'][i]['path'],rate=ratio))
    def flip(self,t,p,g=-4.3,rate=1.,d=.196,end=None,var=None):
        if var is None:var=self.next('turn',[0,1,2,0,3,0,1],3)
        tone=self.rnd(.817,1.029)*rate
        if var==0:src,k='flutter',self.next('f',FLIGHTS,7,4)
        elif var==1:src,k='page',self.next('p',PAGES,3,2)
        elif var==2:src,k='ruffle',self.next('r',PLY,5,7)
        else:src,k='fold',self.next('h',HINGE,5,10)
        self.sample(src,t,g-.81,p,tone,k,.382*d,.714*d,128 if rate>.8 else 82,self.rnd(6240,9910),-15.36,end,.51)
    def bend(self,t,p,g=-8.6,d=.136,end=None):
        k=self.next('fibre',HINGE,9,4)
        self.sample('fold',t,g,p,self.rnd(.685,.941),k,d*.45,d*.57,275,7360,-18.43,end)
    def land(self,t,p,g=-3.,weight=1):
        src=self.next('sole',['card-place-1','page','card-place-2','page','book-place','page','card-place-1'],2,1)
        if src=='page':
            h=self.next('sole2',[2.03,1.187,7.259,7.558,5.148,8.181],5,3)
        else:h=CROP[src]
        self.sample(src,t,g,p,self.rnd(.846,1.16)/weight,h,.05,.116,92,8050,-16.8)
        self.contact(t+.002,p,g-3.18,1.17/weight,weight>1.21)
        if g>=-3.2:self.flip(t+self.rnd(.031,.075),p,g-6.86,1.085/weight,.131)
    def turn(self,t,p,g,end,rate=.91):
        self.flip(t-.028,p,g-2.37,rate,.314,end,0)
        self.flip(t+.069,p,g,rate*.93,.374,end,1)
        self.bend(t+.194,end,g-6.43,.12)
    def key(self,t,p,g=-4.76,rate=1,hard=False):
        h=self.next('key',KEY,7,2)
        self.sample('keyboard',t,g,p,self.rnd(.79,1.102)*rate,h,.012,.044 if not hard else .077,86,9250,-17.86)
        if hard:self.contact(t+.006,p,g-3.41,.94,False)
    def click(self,t,p,g=-3.3,hold=.073,rate=1,weight=1):
        j=self.next('click',list(range(len(PRESS))),5,2);v=self.rnd(.824,1.075)*rate
        self.sample('click',t,g-.69,p,v,PRESS[j],.017,.053,249,8120,-16.53,width=.12)
        self.sample('click',t+hold,g-3.72,p,.94*v,RELEASE[j],.016,.067,248,7380,-18.19,width=.12)
        self.key(t+.002,p,g-4.82,.923*rate)
        self.body('mouse · shell',t,g-3.69,p,592*v/weight,[(1,.74,.85),(1.36,.91,.63),(2.15,.45,.88),(2.61,1,.95),(3.29,.33,.47),(4.82,.18,.46)],.0131*weight,.00054,.045,-18.42,hi=7830)
        if weight>1.13:self.contact(t+.004,p,g-3.95,.97/weight)
    def alloy(self,t,p,g=-2.,size=1,ring=.123,end=None):
        # Low, inharmonic aluminium shell. A tiny real latch excites the ringing metal.
        self.sample('door-close-1',t,g-2.44,p,self.rnd(1.39,1.67)/size,.191,.018,.111,152,8280,-14.5,end)
        self.body('alloy · case',t,g-1.1,p,self.rnd(349,386)/size,
          [(1.,.57,.96),(1.519,.44,.66),(2.081,.79,.86),(3.17,.57,.75),(4.814,.56,.71),(5.09,.43,.52),
           (6.753,.34,.42),(8.518,.34,.27),(10.331,.24,.31),(14.174,.16,.4),(17.249,.115,.3)],ring,.00063,.0113,-13.4,end)
        self.contact(t+.002,p,g-1.9,.94/size,size>1.21)
        if size>=1.04:
            self.foley_perc(t+.011,p,0,g-8.18,.412,1.06/size,wet=-12.2)
    def wheel(self,t,p,g=-6.,d=.128,end=None):
        # Gliding across a surface: mouse-wheel detents and sleeve brush rather than a wash of air.
        self.sample('cloth-2',t,g-6.18,p,self.rnd(1.4,1.77),.052,.028,min(.079,d),125,2050,-19.57,end,.24)
        self.sample('die-throw',t+.015,g-5.63,p,self.rnd(1.545,1.86),.084,.039,min(d,.141),149,3920,-16,end)
    def open_panel(self,t,p,g,scale=1):
        self.sample('cloth-2',t+.016,g-3.57,p,self.rnd(1.3,1.49)*scale,.052,.05,.19,77,5980,-14.73)
        self.sample('book-place',t+.014,g-1.57,p,self.rnd(.92,1.11)*scale,.045,.05,.154,82,6760,-15.64)
        self.key(t+.026,p,g-4.14,.926*scale)
        self.body('case · spring',t,g-3.49,p,181*scale,[(1,.7,1.),(1.56,.61,.48),(2.163,1,.68),(3.05,.624,.63),(5.713,.73,.42),(9.12,.33,.41),(12.67,.25,.23)],
            .048/scale,.00246,-.128,-14.26)
    def latch(self,t,p,g,rate=1.0,shimmer=False):
        self.sample('door-close-1',t,g,p,1.217*rate,.197,.158,.219,77,9540,-12.94)
        self.sample('door-close-2',t+.018,g-3.77,p,1.352*rate,.278,.028,.267,54,5480,-13.66)
        self.contact(t+.021,p,g-1.45,.924*rate,True)
        self.key(t+.097,p,g-4.27,.86)
        self.body('latch · brass',t+.023,g-3.8,p,453*rate,[(1,.72,.54),(1.41,.42,.75),(2.08,.62,.55),(3.91,.58,.32),(5.39,.34,.27),(6.46,.38,.29),(7.59,.25,.22),(9.87,.28,.31),(12.34,.151,.219)],
          .182 if shimmer else .107,.00051,-.016,-12.99)
        if shimmer:self.foley_perc(t+.03,p,15,g-8.89,.71,.671*rate,wet=-10.71)
    def bubble(self,t,p,g,frequency,wet=-16,end=None):
        # A fluid cavity contracts as it comes to the surface. FM chirp plus coupled smaller inclusions.
        x=arr(.176);v=x*0
        for i,k in enumerate([1.,1.798,2.725,3.37,4.72]):
            rate=frequency*k*self.rnd(.953,1.047);delay=i*.00097
            u=np.maximum(0,x-delay)
            v+=np.sin(math.tau*rate*(1.27*u-.018*.36*(1-np.exp(-u/.018))))*np.exp(-u*k*43)/k**1.13
        fade(v,.0015,.016);v=normalized(v,75,6080,.018)
        self.put(t,v,g,p,wet,end=end,name='fluid · cavity',details={'Hz':frequency})
    def liquid(self,t,p,g,scale=1):
        self.sample('cloth-1',t+.009,g-3.12,p,1.12/scale,.055,.033,.172,52,3460,-16.)
        self.sample('punch-soft',t,g-3.76,p,1.394/scale,.012,.016,.202,45,2800,-16.)
        self.bubble(t+.001,p,g-.17,181/scale)
        for j in range(18):
            d=(j+self.rnd(0,.66))**1.23*.0055
            pan=p+self.rnd(-.145,.145)
            self.bubble(t+d,pan,g-self.rnd(6.3,12.41)-d*18,self.rnd(338,1860)/scale)
            if j%3==1:
                self.sample('page',t+d, g-12.13,pan,1.397,self.next('bead',PAGES,9),.008,.025,762,9500,-16.3)
    def clock_grit(self,t,d,p,g):
        # A finite stream of real tiny impacts blended with resonating glass grains.
        q=self.rng;v=np.zeros(dur(d),'f')
        for i in range(round(716*d)):
            at=int(q.integers(0,len(v)-900));z=at/len(v)
            nu=arr(self.rnd(.003,.015))
            f=self.rnd(2169,5420)
            x=(np.sin(math.tau*nu*f)+.49*np.cos(math.tau*nu*f*1.66))*np.exp(-nu*self.rnd(400,1490))
            v[at:at+len(x)]+=x*(self.rnd(.32,1.)**2)*(.32+.67*math.sin(z*7)**2)
        v=normalized(fade(v,.118,.111),1417,5686)
        self.put(t,v,g-4.14,p,-16.7,end=p-.037,name='hourglass · sand')
    def glass(self,t,p,g,scale=1):
        self.sample('glass-clink',t,g-5.31,p,1.12/scale,post=.35,low=375,high=9174,wet=-13.)
        self.sample('metal-clang',t+.021,g-12.23,p,.684/scale,post=.27,low=529,high=9638,wet=-12.74)
        self.key(t-.001,p,g-3.446,1.103)
        self.body('glass · bowl',t+.002,g-3.23,p,1282/scale,
           [(1,.86,1),(1.027,.61,.78),(1.699,.64,.55),(2.665,.416,.333),(3.428,.31,.24),(4.232,.228,.26),(5.833,.19,.149)],.19,.00096,.009,-11.21)
    def rub(self,t,d,p,end,g=-4,force=1):
        # The same rubber on two different surfaces. Friction consists of a paper bed,
        # short grains, and stick-slip bursts that start as the surface catches and yields.
        src,fs=source('page')
        rng=self.rng
        a=src[round(2.062*fs):round(2.58*fs)].mean(1)
        u=arr(d)
        motion=(.43+.57*np.sin(np.pi*u/d)**.75)
        speed=.73+.24*np.sin(2*np.pi*u/d-.71)+.08*np.sin(2*np.pi*7.54*u)
        v=np.zeros_like(u)
        for i in range(round(96*d)):
            centre=rng.integers(0,max(1,len(v)-4100));sx=rng.integers(0,len(a)-3150)
            z=scale_time(a[sx:sx+3016],self.rnd(.86,1.59)*speed[centre]*1.11)
            q=min(len(z),len(v)-centre)
            v[centre:centre+q]+=z[:q]*np.hanning(q).astype('f')*self.rnd(.41,1.37)
        v=bell(eq(v,241,3128),839,.94,1.3)
        v/=strong(v,.033,.18)
        b=0*u
        for off,k,w in [(.039,212,.085),(.243,291,.092),(.5,241,.081),(.812,286,.134)]:
            hit=off*d
            y=np.maximum(0.,u-hit)
            stepover=self.rnd(.876,1.14)*k
            inst=(stepover*speed+14*np.sin(y*119)+7*np.cos(y*67))
            phase=np.cumsum(inst.astype('float64'))*math.tau/sr
            z=np.tanh(2.*np.sin(phase)+.46*np.sin(phase*2.044)+.07*np.sin(phase*3.04))
            z*=np.exp(-y*3.55/(w*force))*xfade(y/.009)
            b+=z
        v+=.715*force*b
        v*=motion*(.75+.14*np.sin(u*29+.2)+.1*np.sin(u*65))
        v=normalized(fade(v,.035,.052),257,4712,.036)
        self.put(t,v,g-2.84,p,-17.92,end=end,name='rubber · drag')
        self.contact(t,p,g-.5,.91)
        self.contact(t+d-.013,end,g-3.3,1.075)
    def cable(self,t,p,g,root,d=.33,glide=-.28,end=None,decay=7.,damp=.1):
        # Twisted steel. The tension changes the fundamental while small inharmonic
        # dispersion and mode-by-mode energy loss keep it from becoming a pure oscillator.
        u=arr(d)
        rate=(1.+glide*xfade(u/d)+.018*np.sin(72*u)*np.exp(-8*u)+.034*np.exp(-38*u))
        phase=np.cumsum(rate,dtype='float64')*math.tau*root/sr
        v=np.zeros_like(u)
        for j in range(1,22):
            f=j*math.sqrt(1+.000973*j*j)*self.rnd(.9985,1.003)
            if f*root>12500:continue
            a=math.sin(j*1.14+.16)/j**.812
            fall=decay*(1+damp*j)
            v+=a*np.sin(f*phase+self.rnd(-.37,.3))*np.exp(-fall*u)
            if j<=6:
                v+=a*.42*np.sin(f*phase*1.019+.35)*np.exp(-1.3*u*fall)
        v=normalized(fade(v,.001773,min(.072,d*.295)),61,8734)
        self.put(t,v,g,p,-13.3,end=end,name='steel · tension',details=dict(Hz=root,bend=glide))
    def snap(self,t,p,g=0):
        self.sample('fold',t,g-1.5,p,1.149,6.445,.028,.094,358,11300,-14)
        self.sample('card-place-1',t-.004,g-2.31,p,1.21,.155,.054,.057,198,9630,-15)
        self.cable(t,p,g-.86,212,.486,-.61,.46,6.36)
        self.cable(t+.013,p-.08,g-2.13,372,.306,-.47,-.626,11.7)
        self.sample('book-flip',t+.038,g-3.1,p,.878,.003,.004,.138,407,8190,-12.63,.36)
        self.contact(t+.003,p,g-2.78,.81,True)
    def gears(self,t,p,g,d=.46,r=1.,end=None):
        self.sample('die-throw',t,g-3.62,p,1.251*r,.003,.012,d,116,6382,-18,end)
        count=max(2,round(16*d))
        for i in range(count):
            z=i/count
            q=t+d*(.65*z+.35*z*z)
            h=self.next('gear',KEY,5)
            loc=p if end is None else p+(end-p)*z
            self.sample('keyboard',q,g-3.36*z+self.rnd(-1.7,.6),loc,self.rnd(1.27,1.82)*r,h,.007,.028,408,6760,-17.1)
    def disk(self,t,d,p,g,rate=1.):
        # Low spindle from a struck cymbal recording, under a small eccentric fan tone.
        x=arr(d)
        y=.67*np.sin(math.tau*rate*119*x+.28*np.sin(19.3*x))+.34*np.sin(math.tau*rate*239.1*x)+.31*np.sin(math.tau*rate*61*x)
        a,s=source('flutter');a=scale_time(a[int(s*1.4):].mean(1),s/sr*.728,len(x))
        bed=eq(a,77,430)
        y+=.115*bed/strong(bed,.065,.12)
        y*=.883+.084*np.sin(x*24.81)+.032*np.sin(x*7.)
        y=normalized(fade(y,.229,.253),53,545)
        self.put(t,y,g,p,-14.,name='workstation · motor')

"""48 kHz scoring stage. Every source is a single recorded gesture, note or local physical model.
Time arguments for placement are the action, not necessarily the sample's first frame."""
from pathlib import Path
import os, sys, json, math, functools, subprocess
os.chdir(Path(__file__).resolve().parents[1])
import numpy as np, soundfile as sf
from scipy import signal as sp
from scipy.ndimage import gaussian_filter1d
from functools import lru_cache
sr=48000
N=108*sr
stems=Path('work/stems')
stems.mkdir(exist_ok=True,parents=True)
takes=json.loads(Path('voices/tune.json').read_text('utf8'))
def db(v):return 10**(v*.05)
def amp(x):return 20*np.log10(np.maximum(1e-10,x))
def rms(x):return float(np.sqrt(np.mean(x*x,dtype='float64')))
def arr(t):return np.arange(round(sr*t),dtype='float32')/sr
def dur(t):return int(round(t*sr))
def xfade(p):
    p=np.clip(p,0,1)
    return p*p*(3.-2.*p)
def fade(v,attack=.002,release=.008):
    for d,reverse in ((attack,False),(release,True)):
        n=min(dur(d),len(v))
        if n<2:continue
        f=xfade(np.linspace(0,1,n,dtype='float32'))
        if v.ndim==2:f=f[:,None]
        if reverse:v[-n:]*=f[::-1]
        else:v[:n]*=f
    return v
def curve(n,points,fs=sr,step=64,units='db'):
    if not points:return 1.
    a,b=np.array(points,dtype='float64').T
    x=np.arange((n+step-1)//step)/float(fs/step)
    r=np.interp(x,a,b)
    if units=='db':r=db(r)
    if step==1:return r.astype('f')
    return np.interp(np.arange(n,dtype='f'),x*fs,r).astype('f')
@lru_cache(None)
def design(mode,f,order):
    return sp.butter(order,float(f),mode,fs=sr,output='sos').astype('float32')
def eq(a,lo=0,hi=0,poles=2):
    if lo:a=sp.sosfilt(design('high',round(lo),poles),a,axis=0)
    if hi and hi<21000:a=sp.sosfilt(design('low',round(hi),poles),a,axis=0)
    return a
def bell(a,f,q,gain):
    w=math.tau*f/sr;al=math.sin(w)/(2*q);k=db(gain*.5)
    b=[1+al*k,-2*math.cos(w),1-al*k];c=[1+al/k,b[1],1-al/k]
    return sp.lfilter(np.array(b,'f'),np.array(c,'f'),a,axis=0)
@lru_cache(140)
def raw(name):
    x,rate=sf.read(name,dtype='float32',always_2d=True)
    assert np.isfinite(x).all() and x.shape[1] in (1,2),name
    return x,rate
def scale_time(a,r,length=None):
    # Cubic interpolation preserves the timing of fast pitched transients.
    n=int((len(a)-3)/r) if length is None else min(int((len(a)-3)/r),length)
    if n<2:raise ValueError((len(a),r,n))
    xx=np.arange(n)*r
    i=xx.astype(np.int32)
    f=(xx-i).astype('f')
    if a.ndim==2:f=f[:,None]
    w,x,y,z=a[i],a[i+1],a[i+2],a[i+3]
    return x+.5*f*(y-w+f*(2*w-5*x+4*y-z+f*(3*(x-y)+z-w)))
def strong(x,frame=.026,top=.095):
    # RMS of the loudest short windows. Isolated peaks do not set the playback level.
    n=min(max(dur(frame),1),max(1,len(x)//3))
    y=x[:len(x)//n*n].reshape(len(x)//n,-1)
    rms2=(y*y).mean(1)
    h=max(1,round(len(rms2)*top))
    return max(1.e-8,float(np.sqrt(np.mean(np.partition(rms2,-h)[-h:]))))
def spatial(x,pan=0,width=.8,end=None):
    if x.ndim==1:x=x[:,None]
    if x.shape[1]==1:ch=np.broadcast_to(x,(len(x),2)).copy()
    else:
        m=x.mean(axis=1,keepdims=True);ch=m+width*(x-m)
    pan=float(np.clip(pan,-.88,.88))
    if end is not None:
        end=float(np.clip(end,-.89,.89))
        p=pan+xfade(np.linspace(0,1,len(x),dtype='f'))*(end-pan)
    else:p=pan
    # Equal-energy amplitude and a modest Haas arrival difference (<0.33 ms).
    ch[:,0]*=np.sqrt(1-p);ch[:,1]*=np.sqrt(1+p)
    if end is None:
        lag=round(14*abs(pan))
        c=int(pan<0)
        if lag and lag<len(ch):
            ch[lag:,c]=ch[:-lag,c].copy();ch[:lag,c]=0
            if lag>=6:ch[:,c]=.68*ch[:,c]+.32*eq(ch[:,c],hi=5700)
    return ch
def add(bus,at,source,gain=1.):
    k=dur(at);i=max(0,-k);j=min(len(source),len(bus)-k)
    if j>i:bus[k+i:k+j]+=source[i:j]*gain
def roomIR(room):
    # Four transfer functions between the stereo send and two virtual microphones.
    # Late decay is frequency-dependent. Delays are fixed for all cues in the film.
    spec={'hall':(1.54,.0217,2197),'stage':(.83,.0118,372),'booth':(.455,.0067,1204),'loft':(1.12,.0161,231)}[room]
    rt,pre,seed=spec
    r=np.random.default_rng(seed);t=arr(rt*1.17);n=len(t)
    ir=np.zeros((n,2,2),'f')
    for s in (0,1):
        for j in (0,1):
            k=int(s!=j)
            f=pre*(1+.13*k)
            x=t-f
            # Gently increasing reflection density from sparse rays into diffusion.
            v=r.standard_normal(n,dtype='float32')
            trans=r.uniform(size=n)<np.minimum(1,.034+xfade(x/(.067*rt)))
            v*=trans
            early=np.zeros(n,'f')
            for ms,g in [(1,.85),(1.24,.71),(1.55,.53),(1.87,.58),(2.13,.41),(2.47,.36),(2.62,.3),(2.84,.37),(3.27,.26)]:
                i=dur(ms*f*r.uniform(.96,1.05))
                early[i]=g*r.choice([-1.,1.])
            early=eq(early,68,11800)
            low=eq(v,62,653)
            mid=eq(v-low,150,4800)
            high=eq(v-mid-low,3600,11400)
            late=(low*np.exp(-6.91*x/(rt*1.06))+.96*mid*np.exp(-6.91*x/rt)+.53*high*np.exp(-6.91*x/(rt*.59)))
            late*=xfade(x/(.017*rt))
            h=early*.29+late/max(1e-6,np.linalg.norm(late))
            ir[:,s,j]=h*(.55 if k else .83)
    return ir
def reverb(a,room):
    h=roomIR(room);ret=np.zeros_like(a)
    for i in [0,1]:
        for j in [0,1]:
            ret[:,j]+=sp.oaconvolve(a[:,i],h[:,i,j])[:len(a)]
    ret=eq(ret,85,9900)
    return ret
def save(path,x):
    assert np.isfinite(x).all()
    sf.write(str(path),x,sr,subtype='FLOAT')
class Stage:
    def __init__(self,tag,room,seed):
        self.tag=tag;self.room=room
        self.dry=np.zeros((N,2),'f')
        self.send=np.zeros_like(self.dry);self.rng=np.random.default_rng(seed)
        self.events=[]
    def put(self,at,v,gain,pan=0,wet=-9,width=.65,end=None,lead=0,name='',details=None):
        assert len(v)>1 and np.isfinite(v).all(),(at,name)
        a=spatial(v,pan,width,end)
        a*=np.float32(db(gain-23.6))
        add(self.dry,at-lead,a)
        add(self.send,at-lead,a,db(wet))
        self.events.append(dict(t=round(at,5),source=name,pan=round(float(pan),3),end=end,
            level=round(float(gain),2),send=wet,duration=round(len(a)/sr,4),lead=round(float(lead),5),**(details or {})))
    def print(self):
        Path(stems/self.tag).with_suffix('.json').write_text(json.dumps(sorted(self.events,key=lambda d:d['t']),ensure_ascii=False,indent=1),encoding='utf8')
        save(stems/(self.tag+'.wav'),self.dry)
        ret=reverb(self.send,self.room)
        save(stems/(self.tag+'_room.wav'),ret)
        print(self.tag,len(self.events),'dry',round(amp(rms(self.dry)),2),'peak',round(amp(abs(self.dry).max()),2),
              'return',round(amp(rms(ret)),2),'ratio',round(amp(rms(ret)/rms(self.dry)),2),flush=True)
def meter(filename):
    r=subprocess.run(['ffmpeg','-nostats','-hide_banner','-i',str(filename),'-vn','-af','loudnorm=I=-19.5:TP=-2.5:LRA=13:print_format=json','-f','null','-'],capture_output=True,check=True)
    s=r.stderr.decode('utf8',errors='replace')
    d=json.loads(s[s.rfind('{'):s.rfind('}')+1])
    return {k[6:]:float(v) for k,v in d.items() if k.startswith('input_')}

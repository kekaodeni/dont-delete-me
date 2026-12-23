from art import *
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
# Keep secondary motion in one phase while the scene's local clock changes.
phase=0.
def continuity(f):
    global phase
    phase=max(1-smooth(abs(f-k),0,16) for k in (720,1200,2400,3240,3904,3960,4440,4920,5640))
def sheet(x,y,z,ang,bow,twist,flick,scale=1,rx=0,ry=0,ground=0,shadow=True,opacity=1,lip=(0,0,0,0),corner=.296,stretch=0):
    if phase and scale>.60:
        twist*=1-phase
        flick=mix(flick,.61,phase)
        rx=mix(rx,-.079,phase);ry*=1-phase
        ground*=1-phase
    w=129*scale*(1-.29*stretch);h=167*scale*(1+.31*stretch)
    lift=max(0,z-ground)
    if shadow:
        a=clamp(.39-lift*.0015,.085,.39)*opacity
        panelShadow(x+.22*lift,y+.38*lift,ground,w,h,ang,18+lift*.25,a)
        shade(x,y+86*scale,ground+1,w*1.37,29+lift*.39,clamp(.72-lift*.007,0,.5)*opacity)
    b=(bow,twist,.48*sin(x*.012+y*.021)+bow*.64,flick)
    w*=1+bow*.051;h*=1-bow*.152
    for i in range(3,0,-1):
        draw('page',x+.09*i,y+.64*i,z-i*.51,w,h,ang,rx,ry,7,opacity,'#dcdddc' if i%2 else '#abadab',bend=b,extra=lip,fold=corner)
    for m in ((1,2) if corner>.001 else (1,)):draw('page',x,y,z,w,h,ang,rx,ry,m,opacity,bend=b,extra=lip,fold=corner)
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
        draw('arrow',x,y+i*.9*scale,z-i,w,h,r,.08*pressure,.1*sin(t*4)*(1-phase),3,opacity,(.4,.47,.52)if i else (1,1,1),extra=(.43+.54*sin(t*3.8+r)*(1-phase),white,0,0))

"""Cinema to nearfield stereo pass. Manual balance, gentle dynamics, no blanket maximization."""
from soundstage import *
from scipy.ndimage import maximum_filter1d
from collections import defaultdict
TARGET=-19.55
CUTS=[0,12,20,30,40,54,66,74,82,94,108]
# Lower the conducting hand at physical punchlines without hard side-chain pumping.
music_moves=[
 (0,-.36),(.57,-.55),(.78,-1.89),(1.264,-1.64),(1.54,-.3),(1.86,-1.75),(2.216,-.713),(3.,0),
 (4.083,-1.02),(4.571,0),(6.1,-.36),(8.951,-.63),(10.1,-.4),(11.51,-.95),
 (12.352,-2.04),(14.174,-1.22),(15.02,-.42),(16.513,-.05),(17.551,-.81),(18.251,-.71),(19.,.019),
 (20.614,-.61),(21.467,-1.28),(22.425,-1.89),(23.374,-.712),(23.831,-1.9),(24.433,-1.02),(25.203,-.54),(26.411,-1.13),
 (27.22,.05),(28.514,-1.16),(29.78,-.361),(30.701,-1.58),(31.337,-.678),(32.94,-.65),(33.21,-1.29),
 (34.106,-.84),(35.307,-1.62),(36.184,-1.08),(36.86,-1.94),(37.46,-.37),(39.481,-.6),(40.85,-.74),
 (41.657,-.19),(42.32,-1.4),(43.633,-.67),(44.15,-.15),(45.191,-1.38),(46.55,-1.88),(48.557,-2.83),
 (49.427,-1.213),(49.785,-.17),(51.44,-.15),(52.572,-1.12),(54.387,-.51),(55.978,-.15),(57.391,-.892),
 (58.597,-.25),(59.406,-.883),(60.95,-1.14),(61.358,-1.47),(62.17,-.432),(63.356,-1.97),(64.658,-.74),
 (65.761,-.581),(66.347,-1.48),(67.616,-.411),(69.471,-.37),(70.51,-.43),(71.833,-1.6),(72.941,-.94),
 (73.78,-.4),(74.225,-.01),(76.432,-.71),(76.741,-1.62),(77.393,-1.12),(78.658,-1.8),(79.283,-1.05),
 (80.623,-.475),(81.469,-.74),(82.42,-.14),(82.91,-1.16),(83.643,-1.06),(84.274,-.09),(85.202,-1.28),
 (85.671,-.32),(86.652,-1.72),(87.52,-.08),(88.32,-.49),(89.97,-1.11),(90.576,-2.41),(90.85,-.74),
 (91.49,-.06),(92.477,-.72),(93.87,-.59),(95.32,-.69),(96.819,-.718),(97.74,-1.19),(99.466,-1.07),
 (100.851,-.478),(101.142,-1.71),(101.385,-2.891),(101.928,-1.37),(102.303,-2.74),(102.649,-1.13),
 (103.556,-.73),(104.803,-.821),(105.738,-.14),(106.651,.22),(107.704,-.079),(108.,-.31)]
rides={
 'paper':[(0,-.38),(1.286,-.5),(2.05,-.454),(4.54,-.18),(5.57,-.65),(9.307,-.753),(10.72,.15),(14.85,-.14),(19.042,-.46),(23.747,.13),(25.401,-.45),(26.736,-.73),(28.51,-.02),(30.807,-.21),(36.539,.42),(37.25,-.092),(44.33,.02),(46.761,.61),(48.642,.81),(49.41,-.263),(52.173,.02),(61.32,-.095),(68.861,.02),(70.634,.57),(71.54,.16),(79.03,-.08),(84.6,.12),(89.,0),(96.107,-.15),(100.051,-.043),(106.,.14),(107.774,-.18)],
 'metals':[(0,-.29),(1.966,-.626),(4.093,-.58),(8.,0),(17.912,-.18),(21.692,.01),(22.495,.316),(23.98,-.061),(28.,-.03),(35.88,.385),(36.846,-.585),(37.347,.0),(48.483,-.26),(59.,.01),(61.271,-.344),(63.28,.08),(66.,.06),(76.704,.68),(78.54,.44),(80.,.12),(90.604,-.163),(93.,0.),(101.272,.425),(102.345,-.511),(103.04,-.14),(107.,-.22)],
 'devices':[(0,-.52),(4.699,-.143),(6.239,-1.123),(9.472,-.67),(11.81,.02),(14.094,-.31),(16.35,0),(18.258,.43),(20.507,-.26),(21.577,-.773),(23.044,-.2),(25.573,-.385),(26.691,-.431),(30,.02),(36.107,.217),(39.,-.26),(42.43,.49),(46.,0),(57.,-.06),(60.,-.02),(72.,.16),(76.,-.21),(89.,.0),(94.,-.334),(97.356,-.18),(99.6,-.135),(101.,.069),(106.7,.08)],
 'space':[(0,-.79),(14.,-.31),(22.2,-.125),(36.,.04),(44.641,.11),(46.43,.79),(48.632,.085),(49.94,-.25),(56.,-.73),(66.,0),(72.386,-.37),(84.4,-.07),(91.,0),(107.,0)]}
# Second print. Let the stage open at the crest and relax under tiny close-ups.
reflection=[(0,.06),(1.9,.37),(3.04,.53),(11.98,-.32),(13.7,-.83),(17.68,-.44),(18.77,.54),
 (21.4,-.17),(23.81,.16),(27.22,.25),(29.15,.87),(30.81,.23),(34.79,-.26),(36.,.34),
 (36.87,.96),(39.18,.25),(42.8,-.63),(44.3,-.14),(46.17,.93),(48.95,1.63),
 (49.61,1.86),(50.84,.14),(54.3,.02),(58.63,-.24),(62.,.45),(65.,.04),
 (68.82,-.28),(70.73,.21),(74.29,.25),(79.47,.72),(80.72,.49),(81.66,.09),
 (89.77,.38),(90.98,.87),(94.,.26),(98.7,.04),(100.48,.54),(101.33,1.29),
 (104.94,1.96),(105.57,1.53),(106.29,-.61),(107.86,-.18)]
# t in seconds, attack trim, plateau in seconds, and time either side for a smooth ramp.
accents={
 'devices':[(4.06,-.6,.084,.052),(18.05,-1.46,.103,.104),(20.925,-1.13,.09,.115),
 (35.524,-1.53,.12,.074),(42.422,-.42,.066,.11),(59.39,-.8,.38,.153),
 (69.23,-1.42,.09,.17),(71.82,-.91,.125,.145),(75.479,-1.44,.11,.092),
 (77.4,-.87,.126,.15),(82.93,-1.07,.125,.152),(86.71,-.76,.098,.083),
 (88.27,-.53,.18,.25),(89.88,-.93,.114,.15),(93.71,-1.58,.148,.17),
 (106.85,-1.72,.109,.12)],
 'space':[(45.7,.35,.2,.6),(48.55,.61,.48,1.52),(90.55,.58,.15,.24)],
 'metals':[(33.48,.71,.27,.48),(35.96,.48,.11,.153),(36.86,-.89,.1,.115),
 (61.15,-.69,.117,.129),(63.415,-.69,.195,.3),(66.35,-1.41,.17,.32),
 (71.054,-.93,.22,.25),(76.724,.38,.17,.31),(90.66,-.71,.11,.138),
 (101.34,.12,.14,.23),(102.31,-.94,.154,.222)],
 'paper':[(17.71,.58,.092,.171),(22.53,.56,.245,.347),(23.9,.55,.18,.23),
 (24.26,.66,.18,.096),(46.4,-.43,.33,.6),(47.45,-.71,.31,.48),
 (48.65,.53,.21,.73),(70.61,.43,.15,.23),(106.18,.28,.09,.11),(107.661,.46,.14,.09)]}
def gesture(tag,x):
    for t,g,w,r in accents[tag]:
        a=max(0,dur(t-w*.5-r));b=min(N,dur(t+w*.5+r))
        p=(np.abs(np.arange(a,b)/sr-t)-w*.5)/r
        x[a:b]*=db(g*(1.-xfade(p)))[:,None].astype('f')
    return x
def get(tag):
    x,f=sf.read(stems/(tag+'.wav'),dtype='float32',always_2d=True)
    assert f==sr and len(x)==N
    return x
def gain(t):
    return curve(N,t,step=160)[:,None]
def prepare():
    # Keep dry desks and their reflections separately available for small room revisions.
    mix=get('chamber')
    ret=get('chamber_room')
    mix+=ret*gain(reflection)
    del ret
    mix=bell(mix,374,.72,-.72)
    mix=bell(mix,3120,.93,-.99)
    mix=bell(mix,167,.92,.63)
    mix=bell(mix,8520,.72,.34)
    mix=mix.mean(1,keepdims=True)*-.071+mix*1.071
    mix*=gain(music_moves)
    save('work/orchestra.wav',mix)
    foley=np.zeros_like(mix)
    for tag in rides:
        dry=get(tag);rev=get(tag+'_room')
        send={'devices':.32,'paper':1.65,'space':.82,'metals':1.31}[tag]
        dry=gesture(tag,dry)
        dry+=rev*db(send);del rev
        if tag=='paper':
            dry=bell(dry,3840,.75,-1.44)
            dry=bell(dry,347,.64,.49)
        if tag=='metals':dry=bell(dry,2987,.83,-.918)
        if tag=='devices':
            dry=bell(dry,4680,.71,-1.33)
            dry=bell(dry,7621,.93,-.84)
        dry*=gain(rides[tag])
        foley+=dry;del dry
    save('work/fx.wav',foley)
    return mix,foley
def dynamics(x,drive):
    # Parallel low-order saturation at less than one percent at usual listening level.
    x=.932*x+.068*np.tanh(1.212*x)/1.212
    e=(x.reshape(-1,240,2)**2).mean((1,2))
    rms_db=amp(np.sqrt(gaussian_filter1d(e,12.0)))
    knee=6;v=rms_db+20.1
    reduction=.158*np.where(v>knee*.5,v,np.maximum(v+.5*knee,0.)**2/(2*knee))
    s=-gaussian_filter1d(reduction,11)
    x*=db(np.interp(np.arange(N,dtype='f'),np.arange(len(s),dtype='f')*240+120,s).astype('f')+drive)[:,None]
    return x,float(-min(s))
def headroom(x,gain_db,ceiling=-3.7):
    y=x*db(gain_db)
    # Fourfold detector, look-ahead 4.5 ms. No gain above unity.
    envelope=np.zeros(N,dtype='float32')
    for a in [0,1]:
        up=sp.resample_poly(y[:,a],4,1,window=('kaiser',9.))
        envelope=np.maximum(envelope,np.max(np.abs(up.reshape(-1,4)),1))
        del up
    e=maximum_filter1d(envelope,size=926,origin=210)
    over=np.minimum(0,ceiling-amp(e))
    ad=gaussian_filter1d(over[::16],4.47)
    ad=np.minimum(ad,gaussian_filter1d(maximum_filter1d(-ad,70,origin=34),18.6)*-.77)
    y*=db(np.interp(np.arange(N,dtype='f'),np.arange(len(ad),dtype='f')*16,ad).astype('f'))[:,None]
    return y,dict(gain=round(float(gain_db),4),beforeTP=round(float(amp(envelope.max())),3),maxCut=round(float(-min(ad)),4),timeOver1=round(float(np.mean(ad<-1))*108,5))
def mix(name='mix',fx=0.):
    if 'reuse' in sys.argv:
        a,b=raw('work/orchestra.wav')[0],raw('work/fx.wav')[0]
    else:a,b=prepare()
    x=eq(a+b*db(fx),29,18840)
    x=bell(x,251,.731,.24)
    del a,b
    x,red=dynamics(fade(x,.007,.091),0.)
    save('work/premaster.wav',x)
    original=meter('work/premaster.wav')
    print('pre',original,'dynamicTrim',round(red,3),flush=True)
    adj=TARGET-original['i']
    y,summary=headroom(x,adj)
    path='work/'+name+'.wav'
    sf.write(path,y,sr,subtype='PCM_24')
    actual=meter(path)
    print('print',actual,summary,flush=True)
    summary.update(input=original,meter=actual,masterCompressorMax=red,sfxTrim=fx)
    Path('work/'+name+'.json').write_text(json.dumps(summary,indent=1))
    assert abs(actual['i']-TARGET)<.26 and actual['tp']< -2.76
if __name__=='__main__':mix((sys.argv[1:] or ['mix'])[0])

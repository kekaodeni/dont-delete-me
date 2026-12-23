from cast import *
import desktop,other,ledger,word,transfer,layers,editor,history,home,escape,peep,forkshot
import cast
desktop.sheet=cast.sheet;desktop.pointerAt=cast.pointerAt
banks=[]
def prepare():
    load_common()
    shared=images.copy()
    def seal():
        banks.append(images.copy())
        images.clear();images.update(shared)
    desktop.make_desktop();ledger.setup();other.assets();word.setup();escape.setup();seal()
    word.setup();transfer.setup();seal()
    layers.setup();editor.setup();history.setup();home.setup();peep.setup();forkshot.setup();seal()
    banks[1]['sleeve']=banks[2]['sleeve']
    group(1);begin();camera()
    transfer.back(11.16,True)
    draw('cable',732,485,36,930,6,mode=15,bend=(.69,0,0,2))
    for x in (267,1197):draw('fix',x,485,39,21,21)
    # Unlit, linear render before the lens pass. No second layer of grading.
    glDisable(0x0BE2)
    glBindFramebuffer(0x8CA8,first.n);glBindFramebuffer(0x8CA9,mid.n)
    glBlitFramebuffer(0,0,W,H,0,0,W,H,0x4000,0x2600)
    tex=mid.read();tex[:,:,3]=255;image('depart',tex)
    for k in ['depart','folderback','folderface']:banks[2][k]=images[k]

def archive(t):
    group(2);layers.play(0,None,True)
    d=smooth(t,11.06,12.)
    p=smooth(t,11.06,11.93)
    # Keep the folder in continuous world space while the download panel curls away.
    camera()
    if p<1:
        draw('depart',800-1930*p,500+210*p,89*sin(pi*p),1600,1000,-.29*p,.2*p,.63*p,mode=20,bend=(36*p,.63*p,67*p,22*p))
    camera(800+331*d,500-47*d,1+.64*d,.19*d,.093*d,-.065*d,38+61*d,.0015+.0055*d,.44+.02*d)
    shade(1256,394+103*d,16,225,68,.35*(1-d))
    draw('folderback',1251,322+92*d,24,176+64*d,150,alpha=1-smooth(d,.46,.87))
    a=key(t,[(11.06,1251,289,59,-.133,.16),(11.44,1258,319,69,.08,.32),(11.74,1258,393,80,.05,.77),(12,1257,365,89,.08,.45)])
    layers.actor(t-12,a,.71+.08*d,[],.12*(1-d)+.09*sin(6*(t-12))*d)

    draw('sleeve',1251+4*d,335+100*d,50+62*d,165+86*d,89+116*d)

def group(n):
    images.clear();images.update(banks[n])
def frame(f):
    assert 0<=f<6480
    cast.continuity(f);begin();t=f/60.
    group(0 if f<2400 else 1 if f<3960 else 2)
    if f<720:desktop.desktop(t)
    elif f<2400:escape.play(t)
    elif f<3240:word.play(t-40,transfer)
    elif f<3904:transfer.play(t-54)
    elif f<3960:archive(t-54)
    elif f<4440:peep.play(t-66)
    elif f<4920:editor.play(t-74,history)
    elif f<5640:forkshot.play(t-82)
    else:home.play(t-94,None)
    return finish()

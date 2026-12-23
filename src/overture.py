"""The quiet anacrusis to 页脚出逃. Same players and seating used for the film."""
from pathlib import Path
import sys,os,hashlib
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parents[1]
import soundstage as stage
stage.N=230400
from players import Orchestra
from props import Props
import dub
from soundstage import *
from dub import dynamics,headroom
def score():
    o=Orchestra()
    n=o.note
    # Empty fifth, then the film's D–F–E–A played as a question.
    n('vc',.187,50,1.68,-12.9,False,1.92)
    n('va',.229,57,1.47,-14.6,False,2.1)
    o.harp(.181,[50,57,65,76],.057,-10.4,.94)
    n('cl',.361,62,.369,-6.07,False,1.6)
    n('cl',.776,65,.259,-5.32,True,-1.9)
    n('cl',1.061,64,.262,-6.61,True,-1.3)
    n('cl',1.348,69,.437,-6.43,False,-3.6)
    n('vp',.784,69,.33,-9.24)
    n('ap',1.064,60,.245,-9.86)
    n('cp',1.331,41,.42,-6.87)
    # The corner looks up. A woodwind's answer, then the attack is left to the mouse.
    n('bt',1.825,52,.15,-6.56)
    n('bt',2.019,49,.123,-7.9)
    o.harp(2.568,[45,52,57,61,67,70,76],.077,-7.67,.68)
    n('bp',2.559,33,.71,-4.68)
    n('vc',2.629,45,1.46,-10.9,False,3.25)
    n('va',2.691,55,1.31,-11.77,False,3.7)
    n('vl',2.866,61,1.09,-10.64,False,2.97)
    n('fl',3.105,76,.312,-7.04)
    n('fl',3.445,74,.173,-7.64,True)
    n('fl',3.644,73,.328,-7.33,True,-1.56)
    n('cs',3.81,45,.248,-6.4)
    n('vp',4.198,76,.18,-8.7)
    n('cp',4.198,45,.214,-6.7)
    x=o.dry+reverb(o.send,'hall')*db(1.35)
    x=bell(bell(bell(x,374,.72,-.72),3120,.93,-.99),167,.92,.63)
    x=1.071*x-.071*x.mean(1,keepdims=True)
    return o.events,x
def foley():
    f=Props('desk','booth',192346)
    f.bend(.90,.39,-17.7,.12)
    f.bend(1.344,.54,-11.94,.14)
    f.flip(1.833,.39,-12.1,1.12,.17,.48,2)
    f.wheel(2.082,.67,-10.63,.139,.57)
    f.click(2.35,.585,-4.81,.112,.91,1.21)
    f.bend(2.365,.46,-9.7,.122)
    f.flip(2.629,.32,-7.6,.88,.32,.62,0)
    f.flip(2.837,.37,-9.5,1.09,.253,.46,1)
    f.flip(3.106,-.22,-13.71,.89,.231,-.38,2)
    f.sample('cloth-1',3.609,.0-13.97,.34,.738,.065,.066,.225,90,4170,-13.56,.42)
    f.sample('door-close-2',3.77,-14.42,.43,.797,.206,.095,.18,96,3688,-15.3)
    f.alloy(4.192,.421,-6.15,1.112,.096,.497)
    f.bend(4.346,.11,-15.15,.117)
    b=bell(f.dry+reverb(f.send,'booth')*db(.9),3860,.79,-1.55)
    return f.events,b
if __name__=='__main__':
    notes,m=score(); fx,f=foley()
    y=eq(m+f,29,18840)
    y=bell(y,251,.731,.24)
    y[:dur(4.74)]=fade(y[:dur(4.74)],.112,.234);y[dur(4.74):]=0
    y,red=dynamics(y,0.)
    x,guard=headroom(y,2.57)
    x[dur(4.74):]=0
    wave=here/'work/intro.wav'
    sf.write(wave,x,sr,subtype='PCM_24')
    print('new music',len(notes),'foley',len(fx),'gain',guard)
    data={'notes':notes,'effects':fx,'sr':sr,'samples':len(x),'meter':meter(wave)}
    print(data['meter'])
    assert len(x)==230400 and not x[-2400:].any()

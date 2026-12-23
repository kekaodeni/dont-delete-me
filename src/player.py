"""Rebuild the offline edition from the three release assets."""
import base64,json,sys,subprocess as sp
from pathlib import Path
from fractions import Fraction
import cv2,numpy as np
cv2.setNumThreads(2)
base=Path(__file__).resolve().parents[1]
root=base/'dist'
head=288
length=head+6480
cuts=[0]+[head+60*t for t in [0,12,20,30,40,54,66,74,82,94]]
names=['片头','桌面','命令行','画板','电子表格','文档','下载','图层','编辑器','分支','午夜']
rail=[0]+[head+i for i in [24,848,1234,1907,2500,3347,4019,4575,4975,5710]]
strip=[0]+list(range(18,head,12))+list(range(head+15,length,30))
assert len(strip)==240 and all(a<=f<b for a,f,b in zip(cuts,rail,cuts[1:]+[length]))

def video(w,h):
    p=root/f'别删我_{w}x{h}_60.mp4'
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',str(p)]))
    v=next(s for s in meta['streams'] if s['codec_type']=='video' and not s['disposition']['attached_pic'])
    assert (int(v['nb_frames']),v['width'],v['height'],Fraction(v['avg_frame_rate']))==(length,w,h,60)
    assert Fraction(v['time_base'])*v['duration_ts']==Fraction(length,60)
    assert [Fraction(c['start_time'])*60 for c in meta['chapters']]==cuts
    assert [Fraction(c['end_time'])*60 for c in meta['chapters']]==cuts[1:]+[length]
    return p

def webp(img,q=84):
    ok,enc=cv2.imencode('.webp',img,[cv2.IMWRITE_WEBP_QUALITY,q])
    if not ok:raise ValueError('WebP failed')
    if q>100:assert np.array_equal(img,cv2.imdecode(enc,1))
    return 'data:image/webp;base64,'+base64.b64encode(enc).decode()

def sample(movie):
    # Decode one pass. Keep preview and rail samples on integer frame boundaries.
    numbers=sorted(set(strip+rail)-{0})
    expr="if(lt(n,288),eq(mod(n,12),6)*gte(n,18),eq(mod(n-288,30),15))+"+'+'.join(f'eq(n,{n})' for n in rail[1:])
    vf="select='"+expr+"',scale=272:170:flags=lanczos:in_color_matrix=bt709,format=bgr24"
    data=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-threads','6','-i',str(movie),'-map','0:v:0','-an','-filter_threads','2','-vf',vf,'-fps_mode','passthrough','-threads:v','1','-f','rawvideo','-'])
    return dict(zip(numbers,np.frombuffer(data,np.uint8).reshape(len(numbers),170,272,3)))

def main():
    video(2560,1600)
    movie=video(1600,1000)
    cover=cv2.imdecode(np.fromfile(root/'封面.png',np.uint8),1)
    assert cover.shape==(1600,2560,3)
    poster=webp(cover,101)
    cells=sample(movie)
    cells[0]=cv2.resize(cover,(272,170),interpolation=cv2.INTER_AREA)
    previews=[webp(cv2.resize(cells[f],(224,140),interpolation=cv2.INTER_AREA),76) for f in strip]
    chapters=[dict(title=name,f=n,poster=webp(cells[sampleframe],90)) for name,n,sampleframe in zip(names,cuts,rail)]
    html=Path(__file__).with_name('player.html').read_text(encoding='utf8')
    tokens={'__SCENES__':json.dumps(chapters,ensure_ascii=False),'__PREVIEWS__':json.dumps(previews),'__COVER__':poster}
    for key,val in tokens.items():
        assert html.count(key)==1
        html=html.replace(key,val)
    dst=root/'index.html'
    dst.write_text(html,encoding='utf8')
    print(dst,'bytes',dst.stat().st_size,'chapters',cuts,'preview bins',len(strip),'lossless cover OK')
if __name__=='__main__':main()

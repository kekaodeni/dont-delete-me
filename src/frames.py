"""Render the eleven camera reels. Feed the encoder directly, without a PNG sequence."""
from pathlib import Path
import sys, subprocess as proc, os, hashlib, time, cv2
os.chdir(Path(__file__).resolve().parents[1])
neg=Path('work/final')
neg.mkdir(parents=True,exist_ok=True)
Path('dist').mkdir(exist_ok=True)
marks=[0,12,20,30,40,54,66,74,82,94,108]
def encode(target,render,start,end):
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgba','-video_size','2560x1600',
          '-framerate','60','-i','-','-filter_threads','3',
          '-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1',
          '-c:v','libx264','-threads','11','-preset','medium','-aq-mode','3','-refs','4','-bf','3',
          '-force_key_frames','0','-crf','8.25','-g','24',
          '-keyint_min','8','-qcomp','0.71','-maxrate','140M','-bufsize','180M',
          '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
          '-video_track_timescale','60000','-movflags','+faststart',str(target)]

    clock=time.monotonic()
    with proc.Popen(cmd,stdin=proc.PIPE) as pipe:
        try:
            for i in range(start,end):
                a=render(i)
                if i==0 and start==0 and end==288:
                    cv2.imencode('.png',cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),[16,2])[1].tofile('dist/封面.png')
                pipe.stdin.write(a)
                if (i-start+1)%240==0 or i==end-1:
                    print(target,i+1,round((i+1-start)/(time.monotonic()-clock),2),'fps',flush=True)
        finally:pipe.stdin.close()
        if pipe.wait():raise RuntimeError('FFmpeg failed')
def head():
    import prologue
    cv2.setNumThreads(2)
    prologue.prepare()
    encode('work/head_2560x1600.mp4',prologue.main,0,288)
def body():
    import picture
    picture.prepare()
    cv2.setNumThreads(2)
    lines=['ffconcat version 1.0']
    for n,(a,b) in enumerate(zip(marks,marks[1:])):
        name='act_%02d.mp4'%n
        encode(neg/name,picture.frame,a*60,b*60)
        lines.extend(['file '+name,'duration '+str(b-a)])
    manifest=neg/'sequence.txt'
    manifest.write_bytes(('\n'.join(lines)+'\n').encode('ascii'))
    proc.run(['ffmpeg','-v','error','-xerror','-y','-f','concat','-safe','1','-i',str(manifest),'-c:v','copy','-video_track_timescale','60000','-movflags','+faststart',str(neg/'picture.mp4')],check=True)
def check():
    import picture
    picture.prepare()
    import json
    for f,h in json.loads(Path('src/anchors.json').read_text()):
        a=picture.frame(f)
        print(f,a.shape,hashlib.sha256(a).hexdigest()==h,flush=True)
        if a.shape!=(1600,2560,4):raise ValueError('Unexpected frame')
if __name__=='__main__':
    {'head':head,'body':body,'check':check}[sys.argv[1]]()

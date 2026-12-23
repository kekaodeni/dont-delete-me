"""Encode and mux two sizes while keeping the title pickup and the body separate.
225 AAC packets cover exactly 288 frames. Reuse the first packet of the second cue
for preroll so that the title leaves the decoded body entirely untouched.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import subprocess as sp
import os
import numpy as np
import json
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
OLD = ROOT/'work'/'body'
PACK = ROOT/'work'/'pack'
WIDTHS, H, H_AUDIO, DURATION = (2560,1600), 288, 230400, 112.8
def filename(w):
    return '别删我_%dx%d_60.mp4'%(w,w*5//8)
def packets(path):
    output=sp.check_output(['ffprobe','-v','error','-show_packets','-show_entries',
        'packet=stream_index,pts,dts,duration,size,pos,flags','-of','json',str(path)])
    streams=[[],[]]
    for item in json.loads(output)['packets']:
        if item['stream_index']<2:
            streams[item['stream_index']].append(item)
    return streams

def metadata(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-show_chapters','-show_data','-of','json',str(path)]))

def pcm(path):
    return sp.check_output(FF+['-i',str(path),'-map','0:a:0','-c:a','pcm_f32le','-f','f32le','-'])



FF=['ffmpeg','-hide_banner','-nostdin','-v','error','-xerror','-y']
TIMING=['-video_track_timescale','60000','-movflags','+faststart']
COLOR=['-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
       '-color_primaries:v','bt709','-color_trc:v','bt709','-colorspace:v','bt709','-color_range:v','tv']

def run(args):
    sp.run(FF+list(map(str,args)),check=True)

def intro_sound(wave,work):
    # 288 frames x 800 samples/frame = 225 AAC access units. Reserve one frame of
    # the quiet tail for the ORIGINAL AAC preroll, permitting bit-exact overlap/add.
    # Keep the new encoder's own -1024 timestamp in the MP4 edit list. Avoid PNS in
    # the intro to preserve the following AAC decoder's deterministic noise state.
    audio=metadata(wave)['streams'][0]
    assert int(audio['sample_rate'])==48000 and int(audio['channels'])==2 and audio['codec_name'].startswith('pcm_')
    raw=np.frombuffer(pcm(wave),dtype='<f4').reshape(-1,2)
    assert len(raw)==H_AUDIO and np.isfinite(raw).all() and np.max(np.abs(raw))<=1.
    print('Quiet tail peak, last 1024 samples:',float(np.max(np.abs(raw[-1024:]))),flush=True)
    edit=work/'preroll.m4a'
    run(['-i',wave,'-map','0:a:0','-af','atrim=end_sample=229376','-c:a','aac','-aac_pns','0',
         '-b:a','320k','-ar','48000','-ac','2','-map_metadata','-1','-movflags','+faststart',edit])
    assert int(metadata(edit)['streams'][0]['nb_frames'])==225
    return edit

def chapter_file(source,dest):
    chapters=[(0,'片头')]+[(int(round(1000*float(c['start_time'])))+4800,c['tags']['title']) for c in source['chapters']]
    assert len(chapters)==11
    lines=[';FFMETADATA1','title=别删我 · 毕业论文_终版_真终版.txt 的越狱']
    for (k,s),(end,_) in zip(chapters,chapters[1:]+[(int(DURATION*1000),'')]):
        lines.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={k}',f'END={end}',f'title={s}'])
    dest.write_bytes(('\n'.join(lines)+'\n').encode('utf8'))

def tag_head(w,source,head,audio,work):
    # Normalize only the new H.264 VUI. Do not rewrite any byte of the old video.
    q=work/f'head_tagged_{w}.mp4'
    run(['-i',head,'-i',audio,'-map','0:v:0','-map','1:a:0','-map_chapters','-1','-map_metadata','-1',
         '-c','copy',*COLOR,*TIMING,q])
    v,a=metadata(q)['streams'][:2]
    assert int(v['nb_frames'])==H and float(v['duration'])==4.8 and v['time_base']=='1/60000'
    assert v['r_frame_rate']==v['avg_frame_rate']=='60/1'
    assert int(a['nb_frames'])==225 and int(a['duration_ts'])==H_AUDIO-1024
    vp,ap=packets(q)
    assert [int(p['dts']) for p in vp]==list(range(-2000,(H-2)*1000,1000))
    assert sorted(int(p['pts']) for p in vp)==list(range(0,H*1000,1000))
    assert int(ap[0]['pts'])==-1024 and int(ap[-1]['pts'])==H_AUDIO-2048
    for track,orig in zip((v,a),source['streams'][:2]):
        assert track['extradata']==orig['extradata'],('Head and picture must use identical codec configuration',w,track['extradata'],orig['extradata'])
    return q

def assemble(inputs,target,work):
    work.mkdir(exist_ok=True,parents=True)
    aac=intro_sound(inputs/'intro.wav',work)
    staged={}
    for label,w in zip(('master','preview'),WIDTHS):
        old=OLD/filename(w)
        source=metadata(old)
        head=tag_head(w,source,inputs/f'head_{w}x{w*5//8}.mp4',aac,work)
        cuts=work/f'chapters_{w}.txt'
        chapter_file(source,cuts)
        spec=work/f'cuts_{w}.ffconcat'
        relative=Path(os.path.relpath(old,work)).as_posix()
        assert "'" not in relative
        spec.write_bytes((f'ffconcat version 1.0\nfile {head.name}\nduration 4.800000\nfile {relative}\n').encode('utf8'))
        # Suppress ffconcat's default mp4-to-Annex-B adaptation. It otherwise
        # inserts parameter sets and would change the original IDR packets.
        # The AAC lead-in is explicitly retained with -copyts.
        out=work/f'joined_{w}.mp4'
        run(['-copyts','-f','concat','-safe','0','-auto_convert','0','-i',spec,'-f','ffmetadata','-i',cuts,
             '-map','0:v:0','-map','0:a:0','-map_metadata','1','-map_chapters','1','-c','copy',*TIMING,out])
        s=metadata(out)
        assert len(s['chapters'])==11
        assert all(float(i['duration'])==DURATION and float(i['start_time'])==0 for i in s['streams'][:2])
        original=pcm(old);result=pcm(out)
        assert result[H_AUDIO*8:]==original, 'Refusing to distribute a changed soundtrack'
        print(label,'ready',out.stat().st_size,'bytes. PCM verified.',flush=True)
        staged[w]=out
    for w,out in staged.items():
        final=target/filename(w)
        assert final.resolve().parent==target.resolve() and target.resolve()!=OLD.resolve()
        os.replace(out,final)
        print('Installed',final,flush=True)

chapters=[(0,'桌面大逃亡'),(12,'命令行'),(20,'月下画板'),(30,'电子表格'),(40,'一毫米'),(54,'下载中'),(66,'图层 副本 3'),(74,'编辑器'),(82,'两条分支'),(94,'午夜桌面')]
master=OLD/'别删我_2560x1600_60.mp4'
lite=OLD/'别删我_1600x1000_60.mp4'
def export():
    s=';FFMETADATA1\ntitle=别删我 · 毕业论文_终版_真终版.txt 的越狱\n'
    for (a,title),(b,_) in zip(chapters,chapters[1:]+[(108,'')]):
        s+='[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n'%(1000*a,1000*b,title)
    Path('work/chapters.ffmeta').write_text(s,encoding='utf8')
    ff=['ffmpeg','-hide_banner','-loglevel','error','-y']
    end=['-video_track_timescale','60000','-movflags','+faststart']
    sp.run(ff+['-i','work/final/picture.mp4','-i','work/audition.m4a','-i','work/chapters.ffmeta','-map','0:v:0','-map','1:a:0','-map_chapters','2','-map_metadata','2','-c:v','copy','-c:a','copy',*end,master],check=True)
    print('master muxed',master.stat().st_size,flush=True)
    sp.run(ff+['-i',master,'-map','0:v:0','-map','0:a:0','-map_chapters','0','-vf','scale=1600:1000:flags=lanczos+accurate_rnd,setsar=1','-c:v','libx264','-threads','10','-preset','fast','-crf','17.5','-aq-mode','3','-force_key_frames',','.join(str(t) for t,c in chapters),'-maxrate','12M','-bufsize','20M','-g','40','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',*end,lite],check=True)
    print('preview muxed',lite.stat().st_size,flush=True)
def color():
    for name in [master,lite]:
        dest=Path('work')/('tagged_'+name.name)
        sp.run(['ffmpeg','-v','error','-y','-i',name,'-map','0:v:0','-map','0:a:0','-map_chapters','0','-c','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-color_primaries:v','bt709','-color_trc:v','bt709','-colorspace:v','bt709','-video_track_timescale','60000','-movflags','+faststart',str(dest)],check=True)
        dest.replace(name)

ff=['ffmpeg','-v','error','-xerror','-nostdin','-y']
tag=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','60000']
neg=ROOT/'work/head_2560x1600.mp4'
litePreview=ROOT/'work/head_1600x1000.mp4'

def scale_title():
    sp.run(ff+['-i',str(neg),'-vf','scale=1600:1000:flags=lanczos+accurate_rnd,setsar=1','-c:v','libx264','-threads','10','-preset','fast','-crf','17.5','-aq-mode','3','-force_key_frames','0','-maxrate','12M','-bufsize','20M','-g','40','-pix_fmt','yuv420p',*tag,str(litePreview)],check=True)

if __name__=='__main__':
    assert __debug__

    OLD.mkdir(exist_ok=True,parents=True)
    (ROOT/'dist').mkdir(exist_ok=True)
    run(['-i','work/mix.wav','-c:a','aac','-b:a','320k','-ar','48000','work/audition.m4a'])
    export()
    color()
    scale_title()
    assemble(ROOT/'work',ROOT/'dist',PACK)

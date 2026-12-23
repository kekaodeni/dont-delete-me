"""Build the film from the shot code, score and verified recordings."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
os.chdir(root)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('job', choices=['check','fetch','audio','frames','package','player','all'], default='check', nargs='?')
args=parser.parse_args()
os.environ['PYTHONUTF8']='1'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
for program in ['ffmpeg','ffprobe']:
    if not shutil.which(program):
        raise RuntimeError(program+' must be in PATH')
for d in ['work','dist']:
    Path(d).mkdir(exist_ok=True)

def run(name,*args):
    print('>>>',name,*args,flush=True)
    subprocess.run([sys.executable,'-B','-u','src/'+name+'.py',*args],check=True)

if args.job=='check':
    import cv2, numpy, soundfile, scipy, requests, PySide6
    run('frames','check')
if args.job in ('fetch','audio','all'):
    run('fetch')
if args.job in ('audio','all'):
    for step in ['score','spots','dub','overture']:
        run(step)
if args.job in ('frames','all'):
    for reel in ['head','body']:
        run('frames',reel)
if args.job in ('package','all'):
    run('package')
if args.job in ('player','all'):
    run('player')
    report=Path('dist/验收')
    report.mkdir(exist_ok=True)
    shutil.copyfile('src/film.html',report/'复核记录.html')

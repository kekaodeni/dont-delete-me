"""Fetch only the single-note recordings and props used in the final cut."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, os, time, shutil, sys, requests

root = Path(__file__).resolve().parents[1]
pool = root / 'voices'
def fetch(r):
    dest = (pool / r['path']).resolve()
    if pool not in dest.parents or not r['url'].startswith(('https://raw.githubusercontent.com/', 'https://cdn.freesound.org/')):
        raise ValueError(r['path'])
    def matches(data):
        return hashlib.sha256(data).hexdigest() == r['sha256']
    if dest.exists():
        if matches(dest.read_bytes()):
            return
        raise ValueError(f"Checksum mismatch. Inspect cached file {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(4):
        try:
            response = requests.get(r['url'], timeout=(15, 60))
            response.raise_for_status()
            if not matches(response.content):
                raise ValueError('Unexpected recording digest for '+r['path'])
            partial = dest.with_name(dest.name+'.part')
            partial.write_bytes(response.content)
            os.replace(partial, dest)
            return
        except requests.RequestException:
            if attempt==3:
                raise
            time.sleep(2**attempt)

def main():
    manifest = json.loads((root/'src/recordings.json').read_text('utf8'))
    rows = manifest['files']
    for r in rows:
        folder = (pool / r['path']).parent
        if pool not in folder.resolve().parents:
            raise ValueError(r['path'])
        folder.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=5) as workers:
        for i, _ in enumerate(workers.map(fetch, rows), 1):
            if i%20==0 or i==len(rows):
                print('Recordings verified',i,'/',len(rows), flush=True)
    shutil.copyfile(root/'src/tune.json',pool/'tune.json')

if __name__=='__main__':
    main()

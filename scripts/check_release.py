"""Check every release ZIP against its pinned size, SHA256 and CRC before upload."""
import json
from pathlib import Path
from verify_assets import verify_zip
ROOT=Path(__file__).resolve().parents[1]
def check():
    index=json.loads((ROOT/'catalog/package-index.json').read_bytes())
    assert len(index['packages'])==10
    sources=set();destinations=[]
    for r in index['packages']:
        path=ROOT/'packages'/r['file']
        if path.stat().st_size!=r['bytes']:raise ValueError('Release size changed: '+r['file'])
        verify_zip(path,r['sha256']);sources.update(r['sources']);destinations.extend(r['destinations'])
    if len(sources)!=75 or len(destinations)!=81 or len(set(destinations))!=81:raise ValueError('Release coverage drift')
    print('Release ready: 10 ZIPs; 75 native sources; 81 unique destinations; SHA256 and CRC verified.')
if __name__=='__main__':check()

"""Verify one or all extracted source packages, and optional regional ZIPs."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile
ROOT=Path(__file__).resolve().parents[1]
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def verify(sources=None):
    rows=json.loads((ROOT/'catalog/destinations.json').read_bytes())
    wanted=sorted(set(sources or [d['source'] for d in rows]));files=payloads=0
    for source in wanted:
        folder=ROOT/'source-assets'/source;report=json.loads((folder/'package.json').read_bytes())
        if report['source']!=source or report['status']!='verified-assets-not-integrated':raise ValueError('Invalid source status')
        for record in report['outputFiles']:
            p=PurePosixPath(record['path'])
            if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe package path')
            path=folder.joinpath(*p.parts)
            if path.stat().st_size!=record['bytes'] or sha(path)!=record['sha256']:raise ValueError('Decoded hash: '+str(path))
            files+=1
        for record in report['payloads']:
            raw=(folder/record['storedPath']).read_bytes()
            if len(raw)!=record['storedBytes'] or hashlib.sha1(raw).hexdigest()!=record['sha1']:raise ValueError('Original payload hash')
            payloads+=1
    return {'maps':len(wanted),'files':files,'originalPayloads':payloads}
def verify_zip(path,expected=None):
    if expected and sha(path)!=expected:raise ValueError('Regional ZIP SHA256 mismatch')
    with zipfile.ZipFile(path) as z:
        if len(set(z.namelist()))!=len(z.namelist()):raise ValueError('Duplicate ZIP paths')
        for name in z.namelist():
            p=PurePosixPath(name)
            if p.is_absolute() or '..' in p.parts or ':' in name or '\\' in name:raise ValueError('Unsafe ZIP path')
        bad=z.testzip()
        if bad:raise ValueError('ZIP CRC: '+bad)
    return True
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',action='append');p.add_argument('--zip',type=Path);p.add_argument('--sha256')
    args=p.parse_args()
    if args.zip:verify_zip(args.zip,args.sha256);print('Regional ZIP verified.')
    else:print(json.dumps(verify(args.source)))

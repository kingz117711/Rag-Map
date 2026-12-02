"""Build portable regional release archives without adding large files to Git history."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import zipfile
from verify_assets import verify, verify_zip, sha
ROOT=Path(__file__).resolve().parents[1]
def package(region):
    verify(region['sources'])
    output=ROOT/'packages'/('Ragna-Tactics-'+region['id']+'.zip')
    paths=[]
    for source in region['sources']:paths.extend(p for p in (ROOT/'source-assets'/source).rglob('*') if p.is_file())
    paths.extend(ROOT/'briefs'/(id+'.md') for id in region['destinations'])
    paths.append(ROOT/'regions'/(region['id']+'.json'))
    paths.extend([ROOT/'AGENTS.md',ROOT/'docs/NAVIGATION-POLICY.md',ROOT/'docs/SCALE-AND-VISIBILITY.md',ROOT/'docs/AGENT-HANDOFF.md'])
    paths.extend(ROOT/'tasks'/(t['id']+'.md') for t in json.loads((ROOT/'catalog/tasks.json').read_bytes()) if t['region']==region['id'])
    paths.extend(ROOT/'viewer/previews'/(source+'.webp') for source in region['sources'])
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for path in sorted(paths):z.write(path,path.relative_to(ROOT).as_posix())
    checksum=sha(output);verify_zip(output,checksum)
    print('Packaged',region['id'],len(region['destinations']),'destinations',output.stat().st_size,'bytes',flush=True)
    return {'region':region['id'],'name':region['name'],'file':output.name,'bytes':output.stat().st_size,'sha256':checksum,
            'destinations':region['destinations'],'sources':region['sources'],'entries':len(paths),'zipCrcVerified':True}
def main():
    regions=json.loads((ROOT/'catalog/regions.json').read_bytes());(ROOT/'packages').mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:reports=list(pool.map(package,regions))
    (ROOT/'catalog/package-index.json').write_text(json.dumps({'schema':1,'packages':reports},indent=2),encoding='utf-8')
    (ROOT/'packages/SHA256SUMS.txt').write_text(''.join(r['sha256']+'  '+r['file']+'\n' for r in reports),encoding='ascii')
    print('COMPLETE',len(reports),'regional archives; CRC and hashes verified.',flush=True)
if __name__=='__main__':main()

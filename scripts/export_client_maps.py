"""Export selected local client maps and portable lossless assets; never builds the game."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import struct
import time
import zipfile
import zlib
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
def digest(data):return hashlib.sha256(data).hexdigest()
def safe(root,name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or ':' in name or '\\' in name:raise ValueError('Unsafe client path')
    target=root.joinpath(*p.parts).resolve()
    if not target.is_relative_to(root.resolve()):raise ValueError('Client path escaped root')
    return target
def texture(data):
    if data[:4]!=b'RGT1':
        im=Image.open(io.BytesIO(data));im.load();return im.convert('RGBA')
    fmt,w,h,mips,compression,length=struct.unpack_from('<6I',data,4)
    if fmt!=25 or compression not in (0,1) or not (0<w<=8192 and 0<h<=8192):raise ValueError('Unsupported RGT1 header')
    raw=zlib.decompress(data[28:],-15) if compression==1 else data[28:]
    if len(raw)!=length:raise ValueError('RGT1 length mismatch')
    header=struct.pack('<7I',124,0x81007,h,w,((w+3)//4)*((h+3)//4)*16,0,mips)
    header+=bytes(44)+struct.pack('<8I',32,4,int.from_bytes(b'DX10','little'),0,0,0,0,0)+struct.pack('<5I',0x1000,0,0,0,0)
    im=Image.open(io.BytesIO(b'DDS '+header+struct.pack('<5I',98,3,0,1,0)+raw));im.load();return im.convert('RGBA')

def export(client,workers=4):
    started=time.time();pack=json.loads((client/'pack-manifest.cache.json').read_bytes())
    destinations=json.loads((ROOT/'catalog/destinations.json').read_bytes())
    sources=sorted({d['source'] for d in destinations});groups={s:[] for s in sources}
    for e in pack['files']:
        group=e.get('g','')
        source=group[4:] if group.startswith('map:') else None
        if source in groups:groups[source].append(e)
    for source,es in groups.items():
        known={e['p'] for e in es}
        es.extend(e for e in pack['files'] if e['p'].startswith('maps/'+source+'/') and e['p'] not in known)
        if not es:raise ValueError('Missing source '+source)
    def read(e):
        if 'a' in e:
            i=e['a']-1
            if not 0<=i<len(pack['archives']):raise ValueError('Archive index')
            path=safe(client,pack['archives'][i]['f'])
            if e['o']<0 or e['o']+e['s']>path.stat().st_size:raise ValueError('Incomplete archive '+e['p'])
            with path.open('rb') as f:f.seek(e['o']);raw=f.read(e['s'])
        else:raw=safe(client,e['f']).read_bytes()
        if len(raw)!=e['s'] or hashlib.sha1(raw).hexdigest()!=e['h']:raise ValueError('Source hash: '+e['p'])
        return raw
    def one(source):
        es=groups[source];lookup={e['p']:e for e in es}
        manifest_raw=read(lookup['maps/'+source+'/manifest.json']);m=json.loads(manifest_raw)
        folder=ROOT/'source-assets'/source;folder.mkdir(parents=True,exist_ok=True)
        previous=folder/'package.json'
        if previous.exists():
            try:
                prior=json.loads(previous.read_bytes())
                if prior['sourceManifestSha256']==digest(manifest_raw) and all((folder/r['path']).stat().st_size==r['bytes'] and digest((folder/r['path']).read_bytes())==r['sha256'] for r in prior['outputFiles']):
                    return {'source':source,'payloads':len(prior['payloads']),'storedBytes':sum(r['storedBytes'] for r in prior['payloads']),
                            'decodedBytes':sum(r['bytes'] for r in prior['payloads']),'instances':prior['modelInstances'],'walkable':prior['nativeWalkableCells'],
                            'packageSha256':digest(previous.read_bytes()),'status':prior['status']}
            except (OSError,ValueError,KeyError):pass
        raw_folder=folder/'original';raw_folder.mkdir(exist_ok=True)
        (folder/'native-manifest.json').write_bytes(manifest_raw)
        refs={v.lstrip('/'):k for k,v in m['files'].items()}
        records=[];files={};shapes={}
        for e in es:
            raw=read(e);stored='original/'+e['h']+Path(e['f']).suffix
            (folder/stored).write_bytes(raw)
            logical=e['p'];stem=PurePosixPath(logical).stem
            role=refs.get(logical)
            if role is None:
                candidates=[k for v,k in refs.items() if str(PurePosixPath(v).parent)==str(PurePosixPath(logical).parent) and PurePosixPath(k).stem==stem and (not e['f'].endswith('.rgt') or k.endswith(('.png','.webp')))]
                if len(candidates)==1:role=candidates[0]
            if logical.endswith('/manifest.json'):role='native-manifest.json'
            elif logical.endswith('/minimap.png'):role='minimap.png'
            elif logical.startswith('maps/server-cells/'):role='server-cells.bin'
            elif role is None:role=PurePosixPath(logical).name
            if '/' in role or '\\' in role or '..' in role:raise ValueError('Invalid role')
            data=zlib.decompress(raw,-15) if e['f'].endswith('.dz') else raw
            rec={'logicalPath':logical,'storedPath':stored,'sha1':e['h'],'storedBytes':len(raw),'path':role}
            if raw[:4]==b'RGT1' or e['f'].endswith('.rgt'):
                image=texture(raw);pixels=digest(image.tobytes())
                if not role.endswith(('.png','.webp')):raise ValueError('Texture role '+role)
                if role.endswith('.webp'):image.save(folder/role,lossless=True,quality=100,method=1,exact=True)
                else:image.save(folder/role,compress_level=3)
                restored=Image.open(folder/role).convert('RGBA')
                if digest(restored.tobytes())!=pixels:raise ValueError('Texture pixel round trip')
                rec.update({'width':image.width,'height':image.height,'rgbaSha256':pixels,'format':'lossless RGBA8'})
            else:
                if role in files and (folder/role).read_bytes()!=data:raise ValueError('Duplicate output role '+role)
                (folder/role).write_bytes(data)
                if role.endswith('.json'):json.loads(data)
                if role in ['terrain.bin','models.bin','height.bin','lightuv.bin']:
                    a=np.frombuffer(data,dtype='<f4')
                    if not np.isfinite(a).all():raise ValueError('Non-finite geometry')
            value=(folder/role).read_bytes();rec.update({'bytes':len(value),'sha256':digest(value)})
            records.append(rec);files[role]=role;shapes[role]=len(value)
        required={'terrain.bin':m['vertices']*24,'models.bin':m['modelVertices']*m['modelVertexStride']*4,
                  'height.bin':m['width']*m['height']*4,'walk.bin':m['width']*m['height'],
                  'tilecolor.bin':m['width']*m['height'],'lightuv.bin':m['vertices']*8,
                  'lightmap.bin':m['lighting']['width']*m['lighting']['height']*4}
        for role,n in required.items():
            if shapes.get(role)!=n:raise ValueError(source+' invalid '+role)
        for role in m['files']:
            if role not in files:raise ValueError(source+' missing dependency '+role)
        walk=np.frombuffer((folder/'walk.bin').read_bytes(),dtype=np.uint8)
        if not (walk==1).any():raise ValueError('No native walkable floor')
        foliage=json.loads((folder/'foliage.json').read_bytes()) if (folder/'foliage.json').exists() else []
        objects=[{'index':i,**chunk,'classification':'foliage-candidate' if i in set(foliage) else 'structural-or-other-candidate'} for i,chunk in enumerate(m['modelChunks'])]
        (folder/'objects.json').write_text(json.dumps(objects,separators=(',',':'))),
        report={'schema':1,'source':source,'status':'verified-assets-not-integrated','nativeManifest':'native-manifest.json',
                'sourceManifestSha256':digest(manifest_raw),'files':files,'payloads':records,
                'width':m['width'],'height':m['height'],'terrainVertices':m['vertices'],
                'modelVertices':m['modelVertices'],'modelVertexStride':m['modelVertexStride'],
                'modelInstances':len(objects),'nativeWalkableCells':int((walk==1).sum()),
                'walkCellValues':np.unique(walk).tolist(),'allComponentsRetained':True,
                'objects':'objects.json','foliageClassification':'candidates only; not a tree/building identity guarantee',
                'scaleStatus':'PENDING: buildings, trees, spacing and actor visibility; no trial scale applied'}
        for name in ['native-manifest.json','objects.json']:
            if name not in files:files[name]=name
        report['outputFiles']=[{'path':p.relative_to(folder).as_posix(),'bytes':p.stat().st_size,'sha256':digest(p.read_bytes())} for p in sorted(folder.rglob('*')) if p.is_file() and p.name!='package.json']
        (folder/'package.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
        return {'source':source,'payloads':len(records),'storedBytes':sum(r['storedBytes'] for r in records),
                'decodedBytes':sum(r['bytes'] for r in records),'instances':len(objects),'walkable':report['nativeWalkableCells'],
                'packageSha256':digest((folder/'package.json').read_bytes()),'status':report['status']}
    results=[];errors=[]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs={pool.submit(one,s):s for s in sources}
        for task in as_completed(jobs):
            source=jobs[task]
            try:results.append(task.result());print(f'{len(results)}/{len(sources)} verified {source}',flush=True)
            except Exception as error:errors.append({'source':source,'error':str(error)});print('FAILED',source,str(error),flush=True)
    report={'schema':1,'sourceMaps':len(sources),'verified':len(results),'failures':errors,'sources':sorted(results,key=lambda r:r['source']),
            'verifiedPayloads':sum(r['payloads'] for r in results),'seconds':round(time.time()-started,1)}
    (ROOT/'catalog/export-summary.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    if errors:raise ValueError('Some source maps could not be exported; see export-summary.json')
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--client',type=Path,required=True);p.add_argument('--workers',type=int,default=4)
    args=p.parse_args();summary=export(args.client.resolve(),args.workers)
    print('COMPLETE',summary['verified'],'maps,',summary['verifiedPayloads'],'verified original payloads',flush=True)

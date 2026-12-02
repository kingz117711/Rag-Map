"""Bake selected native model chunks into transparent sprites; scale must be chosen explicitly."""
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image
def bake(folder,indices,scale,output):
    if scale<=0:raise ValueError('pixels-per-unit must be positive')
    meta=json.loads((folder/'native-manifest.json').read_bytes());package=json.loads((folder/'package.json').read_bytes())
    model=np.frombuffer((folder/package['files']['models.bin']).read_bytes(),dtype='<f4').reshape(-1,meta['modelVertexStride'])
    atlas=np.asarray(Image.open(folder/package['files']['models.webp']).convert('RGBA'))
    heights=np.frombuffer((folder/package['files']['height.bin']).read_bytes(),dtype='<f4').reshape(meta['height'],meta['width'])
    output.mkdir(parents=True,exist_ok=True);records=[]
    for index in indices:
        ch=meta['modelChunks'][index];v=model[ch['first']:ch['first']+ch['count']]
        px=(v[:,0]-v[:,2])*scale;py=((v[:,0]+v[:,2])*.5-v[:,1])*scale
        left=int(np.floor(px.min()))-2;top=int(np.floor(py.min()))-2
        width=int(np.ceil(px.max()))-left+2;height=int(np.ceil(py.max()))-top+2
        if max(width,height)>4096:raise ValueError('Sprite too large: split the structure or choose a reviewed smaller scale')
        canvas=np.zeros((height,width,4),dtype=np.uint8);depth=np.full((height,width),-np.inf,dtype=np.float32)
        xy=np.stack((px-left,py-top),axis=1)
        for n in range(0,len(v),3):
            q=xy[n:n+3];tri=v[n:n+3]
            x0=max(0,int(np.floor(q[:,0].min())));x1=min(width-1,int(np.ceil(q[:,0].max())))
            y0=max(0,int(np.floor(q[:,1].min())));y1=min(height-1,int(np.ceil(q[:,1].max())))
            if x0>x1 or y0>y1:continue
            denominator=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
            if abs(denominator)<1e-8:continue
            yy,xx=np.mgrid[y0:y1+1,x0:x1+1];xx=xx+.5;yy=yy+.5
            a=((q[1,1]-q[2,1])*(xx-q[2,0])+(q[2,0]-q[1,0])*(yy-q[2,1]))/denominator
            b=((q[2,1]-q[0,1])*(xx-q[2,0])+(q[0,0]-q[2,0])*(yy-q[2,1]))/denominator;c=1-a-b
            uv=a[:,:,None]*tri[0,3:5]+b[:,:,None]*tri[1,3:5]+c[:,:,None]*tri[2,3:5]
            tx=np.clip((uv[:,:,0]*atlas.shape[1]).astype(int),0,atlas.shape[1]-1)
            ty=np.clip(((1-uv[:,:,1])*atlas.shape[0]).astype(int),0,atlas.shape[0]-1);sample=atlas[ty,tx].copy()
            light=a*tri[0,5]+b*tri[1,5]+c*tri[2,5];sample[:,:,:3]=np.clip(sample[:,:,:3]*(.65+.35*light[:,:,None]),0,255).astype(np.uint8)
            d=a*tri[0,:3].sum()+b*tri[1,:3].sum()+c*tri[2,:3].sum()
            mask=(a>=-1e-5)&(b>=-1e-5)&(c>=-1e-5)&(sample[:,:,3]>=115)&(d>=depth[y0:y1+1,x0:x1+1])
            canvas[y0:y1+1,x0:x1+1][mask]=sample[mask];depth[y0:y1+1,x0:x1+1][mask]=d[mask]
        x=float((v[:,0].min()+v[:,0].max())/2);z=float((v[:,2].min()+v[:,2].max())/2)
        floor=float(heights[int(np.clip(round(z),0,meta['height']-1)),int(np.clip(round(x),0,meta['width']-1))])
        name=f'model-{index}.webp';Image.fromarray(canvas).save(output/name,lossless=True,method=4,exact=True)
        records.append({'index':index,'file':name,'nativeAnchor':[x,floor,z],'offset':[left-(x-z)*scale,top-((x+z)*.5-floor)*scale],
                        'width':width,'height':height,'pixelsPerUnit':scale,'scaleApproval':'pending','lighting':'approximate source shade; original shaders not reproduced'})
    (output/'sprites.json').write_text(json.dumps(records,indent=2),encoding='utf-8');return records
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('--indices',type=int,nargs='+',required=True)
    p.add_argument('--pixels-per-unit',type=float,required=True);p.add_argument('--output',type=Path,required=True)
    args=p.parse_args();print(len(bake(args.source,args.indices,args.pixels_per_unit,args.output)),'native scenery sprites baked; proportions still require review.')

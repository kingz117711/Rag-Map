import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import hashlib,json,struct,tempfile,unittest,zipfile,zlib
import numpy as np
from PIL import Image
from export_client_maps import texture,safe
from verify_assets import verify_zip
from bake_scenery import bake
ROOT=Path(__file__).resolve().parents[1]
class Tools(unittest.TestCase):
    def test_raw_and_compressed_bc7_decode_identically(self):
        block=b'\x40'+bytes(15)
        raw=b'RGT1'+struct.pack('<6I',25,4,4,1,0,len(block))+block
        compressor=zlib.compressobj(wbits=-15);payload=compressor.compress(block)+compressor.flush()
        packed=b'RGT1'+struct.pack('<6I',25,4,4,1,1,len(block))+payload
        self.assertEqual(texture(raw).size,(4,4));self.assertEqual(texture(raw).tobytes(),texture(packed).tobytes())
        with self.assertRaises(ValueError):texture(b'RGT1'+struct.pack('<6I',25,4,4,1,0,99)+block)
    def test_client_paths_cannot_escape(self):
        for value in ['../outside','/absolute','C:/outside','bad\\path']:
            with self.assertRaises(ValueError):safe(ROOT,value)
    def test_region_zip_rejects_traversal_and_wrong_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'test.zip'
            with zipfile.ZipFile(path,'w') as z:z.writestr('../outside','x')
            with self.assertRaises(ValueError):verify_zip(path)
            with zipfile.ZipFile(path,'w') as z:z.writestr('source-assets/test/file.bin',b'123')
            self.assertTrue(verify_zip(path))
            with self.assertRaises(ValueError):verify_zip(path,'0'*64)
    def test_source_baker_emits_real_alpha_sprite_and_anchor(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);meta={'width':1,'height':1,'modelVertexStride':10,'modelChunks':[{'first':0,'count':3}]}
            (p/'native-manifest.json').write_text(json.dumps(meta));(p/'package.json').write_text(json.dumps({'files':{'models.bin':'models.bin','models.webp':'models.webp','height.bin':'height.bin'}}))
            verts=np.array([[0,0,0,0,0,1,0,0,0,0],[1,0,0,1,0,1,0,0,0,0],[0,2,0,0,1,1,0,0,0,0]],dtype='<f4')
            (p/'models.bin').write_bytes(verts.tobytes());(p/'height.bin').write_bytes(struct.pack('<f',0));Image.new('RGBA',(4,4),(40,180,60,255)).save(p/'models.webp',lossless=True)
            records=bake(p,[0],12,p/'out');image=Image.open(p/'out/model-0.webp').convert('RGBA')
            self.assertIsNotNone(image.getchannel('A').getbbox());self.assertEqual(records[0]['nativeAnchor'],[.5,0.0,0.0]);self.assertEqual(records[0]['scaleApproval'],'pending')
    def test_handoff_covers_81_destinations_and_keeps_six_aliases_explicit(self):
        rows=json.loads((ROOT/'catalog/destinations.json').read_bytes());self.assertEqual(len(rows),81);self.assertEqual(len({r['id'] for r in rows}),81)
        self.assertEqual(len({r['source'] for r in rows}),75);self.assertEqual(sum(r['match']=='authored-shared-variant' for r in rows),6)
        for row in rows:
            brief=(ROOT/'briefs'/(row['id']+'.md')).read_text(encoding='utf-8');self.assertIn('buildings AND trees',brief);self.assertIn(row['source'],brief)
if __name__=='__main__':unittest.main()

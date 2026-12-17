import sys,os,glob
sys.path.insert(0,'libs')
import oidn as o,numpy as np
from PIL import Image
d=o.NewDevice();o.CommitDevice(d)
for i in glob.glob('frames/*.png'):
 target='raw/'+i.split('/')[-1].replace('.png','.jpg')
 if os.path.isfile(target) and os.stat(target).st_mtime>os.stat(i).st_mtime:continue
 x=np.asarray(Image.open(i).convert('RGB'),dtype=np.float32)/255
 y=np.empty_like(x);h,w=x.shape[:2]
 f=o.NewFilter(d,'RT')
 for k,v in [('color',x),('output',y)]:o.SetSharedFilterImage(f,k,v,o.FORMAT_FLOAT3,w,h)
 o.CommitFilter(f);o.ExecuteFilter(f);o.ReleaseFilter(f)
 Image.fromarray((y.clip(0,1)*255).astype('uint8')).save(target,quality=95)
 print(target)
o.ReleaseDevice(d)

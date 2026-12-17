import sys,os,glob
from pathlib import Path
os.chdir('/workspace/work/film')
sys.path.insert(0,'../libs')
import oidn as o,numpy as np
from PIL import Image
d=o.NewDevice();o.CommitDevice(d)
for i in sorted(glob.glob('renders/*.png'),key=os.path.getmtime,reverse=True):
 target='plates/'+i.split('/')[-1]
 if os.path.isfile(target) and os.stat(target).st_mtime>os.stat(i).st_mtime:continue
 try:
  rgba=Image.open(i).convert('RGBA');x=np.asarray(rgba.convert('RGB'),dtype=np.float32)/255
 except:continue
 y=np.empty_like(x);h,w=x.shape[:2]
 f=o.NewFilter(d,'RT')
 for k,v in [('color',x),('output',y)]:o.SetSharedFilterImage(f,k,v,o.FORMAT_FLOAT3,w,h)
 o.CommitFilter(f);o.ExecuteFilter(f);o.ReleaseFilter(f)
 res=Image.fromarray((y.clip(0,1)*255).astype('uint8'));res.putalpha(rgba.getchannel('A'));res.save(target)
 print(target,flush=True)
o.ReleaseDevice(d)

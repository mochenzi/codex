import re,hashlib,zipfile
from pathlib import Path
out=Path('output')
src=out/'AI-Design-Project.zip'
def which(f):
 if f.endswith('music.wav'):return '04-music'
 if f.endswith('effects.wav'):return '05-effects'
 if '/plates/' not in f:return '01-core'
 return '03-motion' if re.search(r'/[df][0-9]+\.png$',f) else '02-scenes'
original={}
check={}
with zipfile.ZipFile(src) as z:
 for f in z.namelist():
  original[f]=hashlib.sha256(z.read(f)).digest()
 for part in sorted({which(f) for f in original}):
  dest=out/(part+'.zip')
  with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as dst:
   for name in original:
    if which(name)==part:dst.writestr(name,z.read(name))
  with zipfile.ZipFile(dest) as back:
   assert back.testzip() is None
   for f in back.namelist():
    assert f not in check
    check[f]=hashlib.sha256(back.read(f)).digest()
   print(dest,len(back.namelist()),dest.stat().st_size)
assert original==check
print('all',len(original),'entries matched byte for byte')

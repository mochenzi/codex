import os
os.makedirs('out',exist_ok=True)
import draw as d,sys
for i in sys.argv[1:]:
 p=d.scene(float(i));p.save('out/'+i+'.jpg',d.s.kJPEG,95)
 p.resize(640,360).save('out/q'+i+'.jpg',d.s.kJPEG,88)

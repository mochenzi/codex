exec(open('/workspace/work/film/home.py').read().split("save('home')")[0])
show(body,False);show(fill,True)
for o in living:
 if abs(o.location.x-3.4)<.01 and o.type=='MESH' and o.data.materials[0]==oak:o.hide_render=True
s.render.resolution_x=880;s.render.resolution_y=495;s.cycles.samples=4
allm=room+gear+shell+isle+west+stools+living
orig=[(o,o.data.materials[0]) for o in allm if hasattr(o.data,'materials') and len(o.data.materials)]
palettes=[{oak:pale,ink:dune,dune:sage,wall:cream,rust:caramel},{oak:ink,dune:caramel,stone:grey,wall:coal,flax:rust,pale:oak},{oak:dune,wall:cream,ink:cream,sage:rust,flax:cream,dune:foam},{oak:sage,wall:wall,dune:dune,flax:rust,pale:oak,ink:oak},{oak:cream,dune:rust,ink:coal,wall:grey,pale:wall,cream:ink}]
for k,d0 in enumerate(palettes):
 for obj,mt in orig:obj.data.materials[0]=d0.get(mt,mt)
 whole('alt'+str(k))

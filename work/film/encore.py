exec(open('/workspace/work/film/home.py').read().split("save('home')")[0])
s.cycles.samples=5
def see(n):
 snap(n,(5.238,-9.12,5.351),(3.872,-.288,1.238),47)
 aim(n)
show(fill,True)
for o in living:
 if abs(o.location.x-3.4)<.01 and o.type=='MESH' and o.data.materials[0]==oak:o.hide_render=True
see('again')
for o in living:
 if abs(o.location.x-3.4)<.01 and o.type=='MESH' and o.data.materials[0]==oak:o.hide_render=False
show(fill,False)
see('clear')

exec(open('/workspace/work/film/home.py').read().split("save('home')")[0])
s.cycles.samples=5
def see(n):
 snap(n,(8.338,-9.672,5.467),(3.872,-.288,1.238),47)
 aim(n)
show(fill,True)
for o in living:
 if abs(o.location.x-3.4)<.01 and o.type=='MESH' and o.data.materials[0]==oak:o.hide_render=True
see('wall')
for o in living:
 if abs(o.location.x-3.4)<.01 and o.type=='MESH' and o.data.materials[0]==oak:o.hide_render=False
show(fill,False)
see('window')
show(body,False);show(fixtures,False)
curr=gr
box((3.271,.903,1.264),(.077,.176,.184),cream,.01)
box((3.228,.903,1.264),(.025,.135,.126),wall,.006,(0,.108,0))
box((3.167,.964,1.177),(.051,.682,1.026),oak,.01)
box((3.127,.688,1.117),(.027,.019,.293),brass)
light((3.224,.755,1.268),(0,0,0),1.27,'FF3A14',.037,kind='POINT')
snap('switch',(2.532,.077,1.43),(3.213,.796,1.235),49)

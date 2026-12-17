s.cycles.samples=7
s.render.resolution_x=848;s.render.resolution_y=477
door(0)
for ob in room+isle+west:
 if ob.type=='MESH' and ob.data.materials[0]==ink and (ob.location.y<1.51 or ob.location.z<1):ob.data.materials[0]=oak
show(fixtures,False)
def drawer(d):
 global curr
 curr=gr
 box((-1.12,1.175-d,.619),(.821,.039,.175),cold,.009)
 for x in [-1.521,-.719]:box((x,1.396-d,.606),(.018,.429,.158),cold)
 box((-1.12,1.396-d,.535),(.803,.429,.014),cold)
 for j in range(5):
  for k in range(3):
   x=-1.44+.153*j;y=1.275-d+.122*k
   orb((x,y,.625),(.072,.061,.071),red);line([(x,y,.679),(x+.011,y,.711)],.004,oak)
door(theta);drawer(.15);light((-1.444,.993,.735),(0,0,0),2,'FF2504',.07,kind='POINT')
snap('stuck',(-.48,.341,1.056),(-1.23,1.053,.674),36)
drop(gr)
door(rad(105));shift(-.25)
snap('moved',(1.15,-2.72,3.98),(-.406,.47,.74),46)
shift(.25);show(west,False)
drawer(.503)
snap('open',(-.136,-.97,2.29),(-1.22,.749,.745),44)
snap('apple',(-.935,-.234,1.095),(-1.145,.79,.682),59,dof=1.09,fstop=3.1)
show(fixtures,True)
snap('final',(-2.59,-4.11,2.42),(-.396,.663,1.041),37)

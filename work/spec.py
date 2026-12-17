# Technical cutaway
s.cycles.samples=6;s.render.resolution_x=960;s.render.resolution_y=540
s.cycles.max_bounces=2
show(fixtures+shell+stools,False)
world.inputs[0].default_value=color('0D1826');world.inputs[1].default_value=.65
curr=gr
ice=mat('86DFFF',.27,.3,.83);grid=mat('304457',.32,.3,.42);edge=mat('51728B',.35,.4,.57)
hot=mat('FF7138',.3,.21,2.7);blue=mat('15BBFF',.31,.25,2.45);el=mat('FFCB45',.35,.2,2.46)
tube=mat('C2CFDF',.42,.14,.57)
light((-2,-2,5),(0,0,.5),180,'80BEFE',5)
light((2,2,3),(0,0,.5),110,'5AEFFF',4)
light((-3,3,2),(0,0,.5),68,'FFCB88',3)
def rect(x1,x2,y1,y2,z,ma=edge,r=.002):line([(x1,y1,z),(x2,y1,z),(x2,y2,z),(x1,y2,z),(x1,y1,z)],r,ma)
def prism(x1,x2,y1,y2,z1,z2,ma=edge,r=.002):
 for z in [z1,z2]:rect(x1,x2,y1,y2,z,ma,r)
 for x in [x1,x2]:
  for y in [y1,y2]:line([(x,y,z1),(x,y,z2)],r,ma)
def base(z):
 box((0,.04,z-.074),(6.54,4.23,.14),dark,.017)
 rect(-3.27,3.27,-2.075,2.155,z,edge,.005)
 for j in range(-18,19):line([(j*.18,-2.05,z),(j*.18,2.14,z)],.00185,grid)
 for j in range(-11,12):line([(-3.26,j*.18,z),(3.26,j*.18,z)],.00185,grid)
def pipe(pts,d,ma):
 # bent centreline, double collars at terminations
 P=[Vector(p) for p in pts];verts=[P[0]]
 for a,v,e in zip(P,P[1:],P[2:]):
  rd=min((a-v).length*.41,(e-v).length*.41,d*3.36)
  x=v+(a-v).normalized()*rd;y=v+(e-v).normalized()*rd
  verts.extend([x*(1-t/10)**2+v*2*t/10*(1-t/10)+y*(t/10)**2 for t in range(11)])
 verts+=[P[-1]];line(verts,d,ma)
 for a,v in zip(P,P[1:]):
  if (a-v).length<.28:continue
  for t in [0.16,.83]:
   point=a.lerp(v,t);u=(v-a).normalized()*d
   line([point-u,point+u],d*1.27,ghost)
   line([point-.35*u,point+.35*u],d*1.31,ma)
def tech(objs):
 for o in objs:
  if hasattr(o.data,'materials') and len(o.data.materials)>0:
   if o.data.materials[0] not in [white,warm,red]:o.data.materials[0]=ghost if o.data.materials[0] in [steel,stone,cold] else dark
   else:o.data.materials[0]=ice
  elif o.type=='LIGHT':o.hide_render=True
door(theta);tech(room+isle+west+gear+doorparts)
floorgrid=[];curr=floorgrid;base(0)
curr=gr
for xx in [-3.10,-1.603,-.636,-.126,2.252,3.16]:line([(xx,1.222,.108),(xx,1.222,2.915)],.0035,edge)
prism(-3.12,3.16,1.226,1.95,.088,2.93,edge,.0035)
prism(-.147,2.257,1.199,1.928,.935,1.698,edge,.0045)
def drawdoor(a,ma):
 x=hx+wid*cos(a);y=hy-wid*sin(a)
 for z in [.046,2.227]:
  line([(hx,hy,z),(x,y,z)],.008,ma)
 line([(x,y,.046),(x,y,2.227)],.008,ma)
 line([(hx,hy,.046),(hx,hy,2.227)],.005,ma)
def arc(a,z,ma):
 line([(hx+wid*cos(a*j/60),hy-wid*sin(a*j/60),z) for j in range(61)],.009,ma)
high=[];curr=high
prism(-1.60,1.60,-.68,.3,.09,.946,edge,.0045)
drawdoor(theta,alarm);arc(theta,2.227,gold)
line([(hx,hy,2.227),(hx+wid,hy,2.227)],.004,gold)
hit();orb((hx+wid*cos(theta),.30,.94),(.038,)*3,alarm)
snap('scan',(-4.6,-5.6,7.2),(-.25,.46,.98),ortho=7.28)
snap('radius',(-1.265,.64,6),(-1.265,.641,.1),ortho=3.97)
show(high+doorparts,False)
shift(-.25);door(rad(105));tech(doorparts)
ok=[];curr=ok
prism(-1.60,1.60,-.93,.05,.09,.946,ice,.004)
drawdoor(rad(105),teal);arc(rad(105),2.227,teal)
rect(-1.6,1.6,-.68,.3,.05,gold,.006)
snap('shift',(-.27,.49,6),(-.27,.491,.1),ortho=5.51)
show(ok+doorparts+floorgrid+isle+west,False)
# Service layer anchored in the floor
temp=[];curr=temp;base(-.68)
prism(-3.23,-3.15,-1.97,1.96,-.025,2.92,grid,.004)
prism(-3.25,3.25,1.968,2.023,-.68,2.94,grid,.004)
for z in [0,.13,.965,1.68,2.92]:line([(-3.26,1.988,z),(3.26,1.988,z)],.0025,edge)
for i in range(3):
 for j in range(9):
  line([(-3.048+i*.108,1.92,.34+j*.244),(-2.977+i*.108,1.92,.34+j*.244)],.004,edge)
# water feed and waste
pipe([(.4,.14,.32),(.4,.14,-.233),(1.45,.14,-.295),(1.88,.57,-.33),(1.88,1.65,-.396),(3.04,1.65,-.45),(3.04,1.65,-.65)],.061,tube)
for i,ma in enumerate([hot,blue]):
 y=.139-.104*i;x=.591+.127*i
 pipe([(2.66+i*.127,1.52,2.565),(2.66+i*.127,1.52,-.064),(2.66+i*.127,y,-.064),(x,y,-.064),(x,y,.31)],.024,ma)
 for q in [2.18,1.16,.22]:
  cyl((2.66+i*.127,1.52,q),.036,.059,ghost)
 cyl((x,y,.305),.036,.092,ghost);cyl((x,y,.352),.029,.012,ma)
# separate electrical track
for i in range(3):
 x=-2.93+.109*i
 pipe([(x,1.41,1.58),(x,1.41,-.137),(x,-.31-.091*i,-.137),(-.48-.117*i,-.31-.091*i,-.137),(-.48-.117*i,-.31-.091*i,.567)],.015,el)
 box((-.48-.117*i,-.31-.091*i,.542),(.087,.061,.119),ghost)
for i in range(3):
 pipe([(-2.87+i*.121,1.23,1.29),(-2.87+i*.121,1.23,-.468+i*.067),(-1.63+i*.65,1.23,-.468+i*.067),(-1.63+i*.65,1.23,.502)],.014,el)
cyl((.4,.14,.317),.076,.086,tube);cyl((.4,.14,.363),.052,.008,ink)
curr=gr
def island(g,dy,z,l=-1.6):
 global curr
 curr=g
 prism(l,1.6,-.68+dy,.30+dy,z+.09,z+.947,edge,.004)
 prism(l,1.6,-.68+dy,.30+dy,z+.875,z+.947,ice,.003)
 for i in range(4):prism(-1+.65*i,-1+.65*(i+1),-.636+dy,.267+dy,z+.124,z+.845,edge,.002)
 prism(.05,.75,-.41+dy,.03+dy,z+.714,z+.949,ice,.004)
 line([(.4,.125+dy,.932+z),(.4,.125+dy,1.219+z)]+[(.4,.015+.11*cos(k*pi/24)+dy,1.219+.11*sin(k*pi/24)+z) for k in range(25)]+[(.4,-.095+dy,1.163+z)],.013,ice)
under=[];island(under,-.25,.33)
rect(-1.60,1.60,-.93,.05,.006,gold,.009)
for x,y in [(-1.60,-.93),(1.60,.05),(1.60,-.93),(-1.6,.05)]:
 for j in range(6):line([(x,y,j*.071),(x,y,j*.071+.034)],.004,edge)
light((.4,.14,.49),(0,0,0),7,'FF3511',.066,kind='POINT')
cyl((.4,.14,.36),.078,.019,alarm)
snap('xray',(3.98,-7.66,4.45),(0,.41,.69),ortho=6.75)
snap('pipe',(2.48,-3.24,2.56),(.207,.231,.081),ortho=4.86)
show(gr+room+gear,False)
snap('network',(0,.23,6),(0,.231,0),ortho=6.91)
show(under,False)
alert=[];curr=alert
line([(-1.61,.05,.02),(1.61,.05,.02)],.009,gold)
light((.4,.14,.48),(0,0,0),5,'FF200B',.031,kind='POINT')
cyl((.4,.14,.36),.077,.017,alarm)
snap('detail',(.963,.983,1.165),(.428,.102,.164),42)
show(alert,False)
island(alert,0,.105,-1)
rect(-1,1.60,-.68,.30,.006,teal,.009)
snap('fixedpipes',(2.41,-3.42,4.011),(.24,-.024,.381),ortho=4.47)

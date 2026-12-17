import bpy as b, math as m, sys, random,os
from mathutils import Vector
from math import cos,sin,pi,radians as rad
s=b.context.scene
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
root='/workspace/work/frames/'
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.max_bounces=4
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=2
s.cycles.use_denoising=False
s.render.resolution_x=960;s.render.resolution_y=540;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('world');s.world.use_nodes=True
world=s.world.node_tree.nodes.get('Background')
world.inputs[0].default_value=(.24,.31,.45,1);world.inputs[1].default_value=.38
def color(h):
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1.,)
def mat(h,r=.42,met=0,emit=0,pattern='',t=''):
 a=b.data.materials.new(h);a.use_nodes=True;n=a.node_tree.nodes;l=a.node_tree.links.new
 p=n.get("Principled BSDF");i=p.inputs
 i['Base Color'].default_value=color(h);i['Metallic'].default_value=met;i['Roughness'].default_value=r
 if emit:
  i['Emission Color'].default_value=color(h);i['Emission Strength'].default_value=emit
 if pattern:
  f=n.new('ShaderNodeTexNoise');f.inputs['Detail'].default_value=4;f.inputs['Roughness'].default_value=.63
  v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY'
  xyz=n.new('ShaderNodeTexCoord')
  v.inputs[1].default_value={'oak':(12,12,.84),'stone':(1,1.5,1.1),'metal':(1,1,130),'cement':(1,1,1)}[pattern]
  l(xyz.outputs['Object'],v.inputs[0]);l(v.outputs[0],f.inputs[0])
  f.inputs['Scale'].default_value={'oak':3.2,'stone':2.35,'metal':1.7,'cement':14}[pattern]
  c=n.new('ShaderNodeValToRGB')
  c.color_ramp.elements[0].position=.24;c.color_ramp.elements[1].position=.76
  c.color_ramp.elements[0].color=color(t);c.color_ramp.elements[1].color=color(h)
  if pattern=='stone':
   c.color_ramp.elements[0].position=.405;c.color_ramp.elements[1].position=.46
   c.color_ramp.elements.new(.381).color=color(h)
  l(f.outputs[0],c.inputs[0]);l(c.outputs[0],i['Base Color'])
  bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.15;bump.inputs['Distance'].default_value=.003
  l(f.outputs[0],bump.inputs['Height']);l(bump.outputs[0],i['Normal'])
 return a
oak=mat('9D6642',.39,0,0,'oak','3E241A');pale=mat('F5DBAE',.36,0,0,'oak','BB8057')
stone=mat('DDD5C6',.26,.03,0,'stone','9F8E80');grey=mat('5C666D',.31,.05,0,'stone','2C3438')
wall=mat('D5D0C7',.65,0,0,'cement','AFA496');floor=mat('A79D90',.43,0,0,'cement','938579')
brass=mat('DEAC6E',.25,.84);steel=mat('A3ACAE',.35,.84,0,'metal','717575')
black=mat('171B1E',.28,.34);ink=mat('252D31',.35,.18);cream=mat('F4E2C7');red=mat('DB411D',.23);leaf=mat('6F8342')
warm=mat('FFBE70',.4,0,7);white=mat('CEEDFF',.4,0,3);cold=mat('9BBCD0',.22,.15,.16)
alarm=mat('FF380D',.2,.25,5);teal=mat('31FCE2',.2,.25,3);gold=mat('FFBA47',.2,.2,2)
ghost=mat('385164',.42,.28);dark=mat('142331');pvc=mat('BECEDA',.32,.34)
gr=[];isle=[];west=[];room=[];shell=[];fixtures=[];gear=[];stools=[]
curr=room
def add(o,pos,mt,rot=(0,0,0),group=None):
 s.collection.objects.link(o);o.location=pos;o.rotation_euler=rot
 if mt:o.data.materials.append(mt)
 (curr if group==None else group).append(o)
 return o
def box(pos,sz,mt,be=.004,rot=(0,0,0),group=None):
 mesh=b.data.meshes.new('cuboid')
 x,y,z=[a*.5 for a in sz];mesh.from_pydata([(a*x,d*y,e*z) for e in (-1,1) for d in (-1,1) for a in (-1,1)],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)])
 o=add(b.data.objects.new('',mesh),pos,mt,rot,group)
 if be:
  v=o.modifiers.new('edge','BEVEL');v.width=be;v.segments=3;v.harden_normals=True;v.limit_method='ANGLE'
 return o
def line(pts,d,mt,group=None):
 a=b.data.curves.new('path','CURVE');a.dimensions='3D';a.bevel_depth=d;a.bevel_resolution=3;a.use_fill_caps=True
 sp=a.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,xyz in zip(sp.points,pts):p.co=(*xyz,1)
 return add(b.data.objects.new('',a),(0,0,0),mt,group=group)
def cyl(pos,r,h,mt,rot=(0,0,0),group=None):
 x,y,z=pos;d=Vector((0,0,h*.5));from mathutils import Euler
 d.rotate(Euler(rot));return line([Vector(pos)-d,Vector(pos)+d],r,mt,group)
def orb(pos,sz,mt,rot=(0,0,0)):
 import bmesh
 mesh=b.data.meshes.new('round');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=1);bm.to_mesh(mesh);bm.free()
 for f in mesh.polygons:f.use_smooth=True
 o=add(b.data.objects.new('',mesh),pos,mt,rot);o.scale=sz;return o
def light(pos,tgt,w,tint,sz,ratio=1,kind='AREA',group=None):
 a=b.data.lights.new('','AREA' if kind=='AREA' else kind);a.energy=w;a.color=color(tint)[:3]
 if kind=='AREA':a.shape='RECTANGLE';a.size=sz;a.size_y=sz*ratio
 elif kind=='SUN':a.angle=.033
 else:a.shadow_soft_size=sz
 ob=add(b.data.objects.new('',a),pos,None,(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(),group)
 return ob
def show(objs,flag):
 for o in objs:o.hide_render=not flag
def switch(objs,mt,new):
 for o in objs:
  if hasattr(o.data,'materials') and len(o.data.materials)>0 and o.data.materials[0]==mt:o.data.materials[0]=new
cam=b.data.cameras.new('lens');eye=b.data.objects.new('',cam);s.collection.objects.link(eye);s.camera=eye
def snap(name,pos,at,lens=42,ortho=0,dof=0,fstop=3.2):
 cam.type='ORTHO' if ortho else 'PERSP'
 if ortho:cam.ortho_scale=ortho
 cam.lens=lens;eye.location=pos;eye.rotation_euler=(Vector(at)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 cam.dof.use_dof=bool(dof);cam.dof.focus_distance=dof;cam.dof.aperture_fstop=fstop
 s.render.filepath=root+name+'.png';print('RENDER',name,flush=True);b.ops.render.render(write_still=True)
def drop(objs):
 for o in objs:b.data.objects.remove(o,do_unlink=True)
 objs.clear()
# Kitchen. West window light and thin mullion shadows
curr=shell
box((0,-.75,-.068),(7.2,6.0,.11),ink)
for j in range(6):
 for i in range(5):box(((i-2)*1.42,1.52-j*1.04,-.008),(1.418,1.038,.016),floor,.001)
box((0,1.99,1.65),(7.3,.08,3.30),wall)
box((3.4,-.85,1.65),(.10,5.7,3.30),wall)
box((-3.30,-.85,.31),(.15,5.7,.62),wall)
for z in [.62,3.16]:box((-3.3,-.85,z),(.18,5.7,.08),black)
for x in range(7):box((-3.32,1.83-x*.85,1.9),(.075,.06,2.54),ink)
for j in range(21):box((-3.38,-.85,.68+.12*j),(.068,5.7,.012),pale,.002,(0,.3,0))
box((0,-.65,3.25),(7.2,6,.1),wall,group=fixtures)
light((-4,-2.5,4),(0,.2,1),7.5,'FFD396',1,kind='SUN')
light((-3.08,-.43,2.1),(0,.3,1),225,'FFF5DD',3,.72)
light((.3,-3.4,2.62),(-1,.3,1),125,'DBECFF',3,.65)
curr=room
# Tall cabinets, integrated refrigerator at x[-1.55,-.69]
for x,w in [(-2.36,1.50),(-.39,.525),(2.71,.91)]:
 box((x,1.61,1.51),(w,.61,2.82),black)
 for j in range(2):
  for z,h in [(1.16,2.11),(2.57,.69)]:box((x+(.25 if j else -.25)*w,1.265,z),(w/2-.006,.07,h),oak)
  if w>.6:box((x+(.024 if j else -.024),1.22,1.11),(.013,.025,.53),brass)
box((-1.12,1.55,2.575),(.977,.59,.68),oak)
box((-1.12,1.212,2.575),(.967,.09,.681),oak)
# cooktop
box((1.056,1.61,.466),(2.35,.6,.78),black)
for i in range(4):
 for z in [.225,.51,.79]:
  box((.175+i*.59,1.275,z),(.582,.085,.263),oak)
box((1.056,1.58,.943),(2.39,.731,.053),stone)
box((1.056,1.915,1.345),(2.39,.059,.76),stone)
box((1.06,1.53,.983),(.857,.465,.023),black)
for x in [.83,1.27]:
 for y in [1.423,1.634]:cyl((x,y,.998),.089,.01,ink)
for i in range(5):box((.093+.48*i,1.694,2.304),(.475,.50,1.23),ink)
box((1.06,1.73,1.677),(2.365,.038,.015),warm)
light((1.06,1.7,1.66),(1.06,1.89,1.12),38,'FFBE7E',2.32,.047)
for x,h in [(.06,.19),(.18,.25),(2,.31)]:
 cyl((x,1.62,.975+h/2),.054,h,ink);cyl((x,1.62,.99+h),.024,.036,brass)
for i in range(3):box((1.71+.058*i,1.82,1.13),(.238,.022,.28+i*.05),pale,.01,(rad(-8),0,rad(-13+i*12)))
# fridge interior
curr=gear
box((-1.12,1.665,1.124),(.963,.54,2.195),steel)
for x in [-1.584,-.656]:
 box((x,1.512,1.123),(.067,.703,2.199),steel)
 box((x+(.042 if x<-1 else -.042),1.26,1.15),(.012,.024,1.95),white)
for z in [.075,2.17]:box((-1.12,1.558,z),(.88,.79,.113),steel)
box((-1.12,1.376,1.12),(.86,.05,2.03),cold)
light((-1.1,1.23,2.08),(-1.1,1.16,.2),12,'B0E7FF',.69,.14)
for k in range(6):
 z=.18+k*.313
 box((-1.12,1.26,z),(.848,.18,.019),cold)
 for j in range(5):
  x=-1.4+j*.132
  if k<2:
   orb((x,1.248,z+.079),(.059,.061,.06),red);continue
  if (k+j)%8==0:continue
  h=.126+(.062 if j%3 else 0);cyl((x,1.249,z+.012+h/2),.046,h,[cream,cold,leaf][(k+j//2)%3]);cyl((x,1.249,z+.023+h),.048,.02,brass)
 if k<2:box((-1.12,1.18,z+.078),(.82,.032,.119),cold)
doorparts=[]
hx=-1.55;hy=1.1;wid=.86;theta=m.asin(.8/wid)
def door(a):
 global curr
 curr=doorparts;drop(doorparts)
 def slab(x,y,z,X,Y,Z,ma,be=.004):box((hx+x*cos(a)+y*sin(a),hy-x*sin(a)+y*cos(a),z),(X,Y,Z),ma,be,(0,0,-a))
 slab(.43,.032,1.123,.86,.064,2.19,steel,.011)
 slab(.43,.067,1.123,.827,.011,2.15,ink)
 slab(.43,.075,1.123,.786,.012,2.105,cold)
 for z in [.58,1.04,1.52]:slab(.41,.111,z,.65,.065,.072,cream)
 for z in [.806,1.48]:slab(.79,-.016,z,.019,.04,.021,black)
 slab(.79,-.042,1.143,.021,.023,.708,black,.009)
 slab(.73,-.002,1.87,.044,.004,.009,white)
# island extends x -1.60 to 1.6 y -.68 to .30
for a,l0 in [(west,-1.6),(isle,-1)]:
 curr=a;r=-1 if a==west else 1.6;x=(l0+r)*.5;w=r-l0
 box((x,-.19,.476),(w-.012,.888,.766),oak)
 box((x,-.19,.071),(w-.13,.76,.135),ink)
 box((x,-.622,.122),(w-.045,.012,.02),warm)
 for i in range(round(w/.04)):box((l0+.02+i*.04,-.641,.49),(.028,.029,.727),oak,.004)
 for i in range(round(w/.6)):
  for j in range(3):box((l0+(i+.5)*w/round(w/.6),.253,.235+.248*j),(w/round(w/.6)-.006,.033,.238),oak)
 if a==west:box((x,-.19,.898),(w,.98,.082),stone)
 else:
  for x0,x1,y0,y1 in [(-1,.05,-.68,.3),(.75,1.6,-.68,.3),(.05,.75,-.68,-.41),(.05,.75,.03,.30)]:box(((x0+x1)/2,(y0+y1)/2,.898),(x1-x0,y1-y0,.082),stone,.001)
  box((.4,-.19,.859),(.702,.442,.016),ink)
  box((1.576,-.191,.45),(.05,.978,.897),stone)
  # bridge tap
  line([(.4,.125,.932),(.4,.125,1.219)]+[(.4,.015+.11*cos(k*pi/24),1.219+.11*sin(k*pi/24)) for k in range(25)]+[(.4,-.095,1.163)],.014,brass)
  cyl((.4,.125,1),.028,.119,brass);cyl((.4,-.095,1.156),.018,.054,brass)
  cyl((.505,.125,.98),.019,.111,brass)
  cyl((1.153,-.244,.968),.23,.041,pale)
  for j in range(6):
   v=pi*j/3;orb((1.153+.121*cos(v),-.244+.121*sin(v),1.044),(.065,.066,.062),red);line([(1.153+.121*cos(v),-.244+.121*sin(v),1.085),(1.163+.121*cos(v),-.244+.121*sin(v),1.122)],.004,oak)
  orb((1.16,-.257,1.107),(.071,.068,.066),red)
  cyl((1.373,.044,1.086),.088,.308,ink)
  random.seed(37)
  for j in range(12):
   end=Vector((1.373+random.uniform(-.25,.25),.04+random.uniform(-.14,.12),1.5+random.uniform(-.08,.33)))
   base=Vector((1.37,.04,1.18));line([base,end],.003,oak)
   for k in range(5):
    orb(base.lerp(end,.3+k*.155),(.045,.011,.083),leaf,(random.random(),random.uniform(-1.6,1.6),j))
curr=stools
for x in [-.65,.14]:
 cyl((x,-1.027,.665),.205,.055,oak)
 for i in [-1,1]:
  for j in [-1,1]:line([(x+i*.156,-1.027+j*.156,.005),(x+i*.104,-1.027+j*.104,.65)],.016,black)
  line([(x+i*.14,-1.17,.224),(x-i*.14,-1.17,.224)],.009,brass)
curr=fixtures
for x in [-.56,.76]:line([(x,-.18,3.25),(x,-.18,2.154)],.004,black)
box((.1,-.18,2.125),(2.09,.058,.055),brass);box((.1,-.18,2.097),(2.04,.05,.012),warm)
light((.1,-.18,2.063),(.1,-.18,.94),49,'FFDCA1',2,.12)
def shift(d):
 for o in isle+west+stools:o.location.y+=d
def hit():
 light((-1.18,.33,.967),(0,0,0),3,'FF2704',.043,kind='POINT',group=gr)
def wide(name):snap(name,(2.32,-5.45,2.22),(-.12,.43,1.24),39)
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

exec(open('/workspace/work/film/base.py').read())
from mathutils import Euler
s.render.film_transparent=True
s.render.resolution_x=1280;s.render.resolution_y=720;s.cycles.samples=6
door(0);show([fixtures[0]],False)
for o in shell:
 if o.type=='LIGHT':
  if o.data.type=='SUN':o.data.energy=1.77
  else:o.data.energy*=.75
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.205
living=[];aperture=[];body=[];fill=[];curr=living
dune=mat('EADCC5',.76,0,0,'cement','BEAF9B');flax=mat('E7B374',.8);foam=mat('FCE5BB',.48);sage=mat('305A56',.64);rust=mat('C95B2D');coal=mat('142026');wool=mat('BCA693',.89,0,0,'cement','7C6A58')
box((6.29,-.817,-.067),(5.67,5.71,.13),ink)
for k in range(26):box((6.29,1.93-k*.22,-.012),(5.67,.218,.029),pale,.001)
box((6.28,1.99,1.65),(5.72,.08,3.3),wall)
box((9.07,-.825,.239),(.11,5.7,.48),oak)
for k in range(6):box((9.06,1.96-k*1.112,1.804),(.084,.06,2.74),ink)
for z in [.48,3.16]:box((9.06,-.83,z),(.1,5.71,.09),black)
for k in range(20):box((8.884,1.983-.036*k,1.609),(.084,.053,3.192),dune,.024,(0,0,k*.345))
for x in [4.09,8.044]:
 box((x,1.91,1.56),(.66,.15,3.12),oak)
 for k in range(11):box((x-.3+k*.06,1.817,1.56),(.03,.04,3.11),oak)
box((6.02,1.82,1.862),(2.46,.08,1.40),oak)
box((6.02,1.77,1.862),(2.386,.038,1.326),foam)
cyl((6.46,1.73,2.035),.397,.026,rust,(pi/2,0,0))
for i in range(24):box((5.09+i*.034,1.72,1.87),(.011,.016,.989),ink)
box((6.045,1.69,1.579),(1.30,.05,.331),sage)
# low upholstered sofa
box((6.135,1.014,.225),(3.509,1.178,.334),oak,.08)
for i in range(3):
 x=5.05+i*1.09;box((x,.952,.405),(1.084,1.048,.269),dune,.115)
 box((x,1.461,.802),(1.08,.312,.826),dune,.15,(rad(-10),0,0))
for x in [4.37,7.894]:box((x,.96,.531),(.35,1.187,.587),dune,.153)
for x,z,a,m0 in [(4.861,.842,.27,sage),(5.21,.736,-.15,flax),(7.28,.826,-.28,rust)]:box((x,1.087,z),(.6,.248,.594),m0,.12,(rad(-16),a,a))
# rug
box((6.03,-.81,.013),(4.01,3.19,.026),wool,.013)
for k in range(4):
 r=1.93-k*.033;v=1.52-k*.033
 line([(6.03+x*r,-.81+y*v,.032) for x,y in [(1,1),(-1,1),(-1,-1),(1,-1),(1,1)]],.006,foam)
# table and books
for x,y,r,z,mt in [(7.34,-.71,.583,.424,oak),(6.865,-1.18,.396,.325,grey)]:
 cyl((x,y,z),r,.056,mt);cyl((x,y,z*.5),r*.52,z-.03,mt)
for i,ma in enumerate([flax,ink,cream]):box((7.38,-.721,.48+i*.047),(.32,.46,.042),ma,.005,(0,0,rad(11-6*i)))
cyl((7.03,-.78,.56),.081,.189,foam)
# floor lamp
cyl((4.004,1.11,.062),.241,.085,ink);cyl((4.004,1.11,.869),.019,1.68,brass)
orb((4.004,1.11,1.685),(.235,)*3,warm);light((4.004,1.11,1.514),(0,0,0),25,'FFBC7A',.22,kind='POINT')
light((6.1,1.01,2.81),(6.1,1.78,1.71),53,'FFDA9C',2.4,.1)
light((8.69,-1.61,2.38),(5.58,-.64,.65),161,'FFCE86',2.93,.79)
light((5.73,-3.83,4.2),(5.94,1,1),77,'C1EFFF',4)
# planter
def fern(x,y,k):
 cyl((x,y,.318),.255,.59,stone);cyl((x,y,.621),.225,.026,ink)
 random.seed(9211)
 for j in range(26):
  v=j*2.395;r=random.uniform(.26,.571);pt=(x+r*cos(v),y+r*sin(v),.95+random.random()*k);line([(x,y,.608),pt],.01,leaf);orb(pt,(.128,.061,.303),leaf if j%3 else sage,(0,.8,v))
fern(8.405,-1.883,1.31);fern(-2.698,-2.718,.814)
# arch and pocket opening
for y,dy in [(1.365,1.31),(-1.996,.798)]:box((3.4,y,1.65),(.179,dy,3.3),wall)
for z,h in [(.419,.838),(2.804,.991)]:box((3.4,-.448,z),(.18,2.32,h),wall)
for z in [.84,2.316]:box((3.4,-.446,z),(.27,2.38,.058),oak)
for y in [.699,-1.594]:box((3.4,y,1.58),(.243,.044,1.482),oak)
box((3.4,-.447,1.581),(.19,2.32,1.554),wall,group=fill)
# Miniature family
curr=body
caramel=mat('C27840');face=mat('F1B879',.55);hair=mat('392218');shirt=mat('FEBC45',.8);jeans=mat('174F5B');sock=mat('FFDFAC')
def ell(p,q,r,mt,w=1):
 v=Vector(q)-Vector(p)
 return orb((Vector(p)+Vector(q))*.5,(r,r*w,v.length*.50+r*.55),mt,v.to_track_quat('Z','Y').to_euler())
def head(x,y,z,d,r):
 orb((x,y,z),(r*.936,r*.91,r*1.03),face)
 orb((x-.038*d,y,z+r*.31),(r*.995,r*.972,r*.857),hair)
 orb((x-.068*d,y,z-.025),(r*.717,r*.928,r*.864),hair)
 orb((x+.914*r*d,y,z-.035),(r*.156,r*.156,r*.169),face)
 orb((x+.652*r*d,y-.61*r,z-.02),(r*.072,r*.072,r*.079),hair)
 orb((x,y-r*.937,z-.033),(r*.168,r*.113,r*.199),face)
head(1.731,.512,1.598,1,.151)
orb((1.566,.533,1.734),(.1,)*3,hair);cyl((1.693,.522,1.415),.075,.135,face)
ell((1.64,.523,.847),(1.671,.516,1.337),.194,shirt,1.172)
for f in [-1,1]:
 y=.503+f*.119
 ell((1.624,y,.908),(1.649+f*.087,y,.488),.111,jeans)
 ell((1.649+f*.087,y,.498),(1.625+f*.165,y,.133),.086,jeans)
 orb((1.691+f*.165,y,.066),(.165,.082,.066),sock)
 ell((1.67,.516+.169*f,1.32),(1.754,.47+.19*f,1.093),.072,shirt)
 ell((1.754,.47+.19*f,1.093),(1.867,.148+.069*f,1.002),.055,face)
 orb((1.867,.148+.069*f,1.002),(.055,.06,.068),face)
orb((1.88,.118,1.008),(.076,.075,.081),red)
head(5.848,-1.064,.834,-1,.162)
ell((5.876,-1.064,.368),(5.892,-1.062,.598),.137,sage,1.03)
orb((5.9,-1.064,.269),(.16,.176,.134),jeans)
for f in [-1,1]:
 y=-1.065+f*.146
 ell((5.89,y,.244),(5.629,y+.062*f,.195),.088,jeans)
 ell((5.616,y+.062*f,.174),(5.792,y+.065*f,.103),.081,jeans)
 orb((5.933,y+.056*f,.089),(.138,.083,.059),sock)
 end=(5.505,y,.687 if f==-1 else .422)
 ell((5.872,y,.61),(5.702,y,.49),.052,sage);ell((5.711,y,.49),end,.046,face);orb(end,(.057,)*3,face)
box((5.445,-1.211,.724),(.121,.127,.131),rust,.012,(0,.24,0))
for i in range(4):box((5.228,-1.08,.112+.154*i),(.159,.159,.153),[rust,flax,sage,rust][i],.012,(0,0,.064*i))
for k in range(13):
 x=4.672+random.random()*1.039;y=-1.34+random.uniform(-.6,.09)
 box((x,y,.116),(.166,.157,.159),[sage,rust,flax,cream][k%4],.012,(0,0,k))
# bake individual key cameras
show(fill,False)
def whole(n):snap(n,(7.54,-16.82,12.607),(2.862,-.707,1.021),ortho=16.71)
def close(n):snap(n,(3.25,-8.8,4.629),(3.789,-.23,1.152),44)
def save(name):
 b.context.view_layer.update();b.ops.wm.save_as_mainfile(filepath='/workspace/work/film/'+name+'.blend',compress=True)
def aim(n):
 from bpy_extras.object_utils import world_to_camera_view
 b.context.view_layer.update()
 print('VIEWS',n,[(round(p.x*1280),round((1-p.y)*720)) for p in [world_to_camera_view(s,eye,Vector(v)) for v in [(1.846,.455,1.576),(3.40,-.112,1.278),(5.741,-1.149,.832)]]],flush=True)
save('home')
show(body,False);show(fill,True)
whole('home')
show(body,True);close('before');aim('before')
show(fill,False);close('after')
show(west,False);door(rad(103))
for o in shell+living:
 if o.type=='LIGHT':o.data.energy*=.395
curr=aperture
light((1.68,-.18,2.82),(1.71,.51,1.05),58,'FFA340',1.8)
light((5.756,-1.32,2.438),(5.64,-1,.54),54,'FFB950',1.633)
whole('dusk');aim('dusk')
snap('parent',(.20,-.291,1.798),(4.255,-.656,1.112),39)

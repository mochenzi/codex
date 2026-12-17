exec(open('/workspace/work/film/base.py').read())
show(room+isle+west+fixtures+gear+stools+shell,False)
s.render.film_transparent=True
s.render.resolution_x=1200;s.render.resolution_y=666;s.cycles.samples=6
concrete=mat('8C9EA4',.56,.1,0,'cement','485060')
sil=mat('BED1D4',.31,.64);char=mat('101C2E',.3,.36);metal=mat('38968C',.26,.48);cyan=mat('42FFF2',.22,.27,.96)
ice=mat('27ACFF',.19,.3,1.19);sky=mat('386DBB',.23,.47,.5);amb=mat('FFAE3C',.36,.25,1.31)
light((-.9,-4.1,5.23),(-1,0,0),472,'C1DEF6',4.1)
light((5.5,.76,2.06),(1,0,0),161,'FFB67A',2.42)
light((-5.3,2.7,1.7),(-3,0,0),220,'D0EFFF',3.4)
light((2.3,4.1,3.1),(1,0,.2),259,'B6FFE2',3.7)
world.inputs[0].default_value=(.29,.47,.66,1)
def take(n):snap(n,(5,-16,6.29),(0,0,0),ortho=14.74)
def rim(x,y,z,w,h,col,r=.01):
 line([(x+u*w*.5,y+v*h*.5,z) for u,v in [(1,1),(-1,1),(-1,-1),(1,-1),(1,1)]],r,col)
def pipe(pts,d,ma):
 P=[Vector(p) for p in pts];verts=[P[0]]
 for a,v,e in zip(P,P[1:],P[2:]):
  rd=min((a-v).length*.41,(e-v).length*.41,d*4.95)
  x=v+(a-v).normalized()*rd;y=v+(e-v).normalized()*rd
  verts.extend([x*(1-t/10)**2+v*2*t/10*(1-t/10)+y*(t/10)**2 for t in range(11)])
 verts+=[P[-1]];line(verts,d,ma)
 for a,v in zip(P,P[1:]):
  if (a-v).length<.36:continue
  for t in [.21,.81]:
   point=a.lerp(v,t);u=(v-a).normalized()*d
   line([point-u,point+u],d*1.27,char)
   line([point-.35*u,point+.35*u],d*1.31,sil)
structure=[];vent=[];pipes=[];power=[];lamp=[]
curr=structure
for y in [-2.65,2.65]:
 box((0,y,.03),(12.51,.28,.393),concrete,.015)
 for x in [-6,0,6]:box((x,y,-.293),(.382,.353,.351),concrete)
for x in [-6.085,-2.88,.2,3.17,6.085]:
 box((x,0,0),(.279,5.28,.45),concrete)
 for y in [-2,-.5,1.45]:box((x,y,.231),(.26,.067,.02),sil)
for i in range(9):box((i*1.344-5.375,1.884,.183),(1.33,1.18,.101),concrete)
take('arch');show(structure,False)
curr=vent
def duct(x,y,w,h,z=0):
 box((x,y,z),(w,h,.294),metal,.024)
 long=w>h
 n=max(1,round(max(w,h)/.746))
 for k in range(n+1):
  a=x+(k/n-.5)*w if long else x;d=y if long else y+(k/n-.5)*h
  box((a,d,z),(.047 if long else w+.031,h+.03 if long else .044,.326),sil,.009)
  if k%2==0:
   for sign in [-1,1]:
    cyl((a if long else a+sign*(w/2+.033),d+sign*(h/2+.034) if long else d,z+.196),.008,.726,sil)
 line([(x-w/2,y-h/2-.006,z+.055),(x+w/2,y-h/2-.006,z+.055)],.009,cyan)
duct(-.346,.477,10.06,.549);duct(4.967,-.426,.56,2.352)
for i,x in enumerate([-4.892,-2.486,1.124,3.006]):
 if i%2:duct(x,1.453,.373,1.452);y=2.065
 else:duct(x,-.663,.375,1.781);y=-1.682
 box((x,y,0),(1.317,.502,.317),sil)
 for j in range(6):box((x,y-.243+j*.079,.168),(1.249,.046,.034),metal)
 box((x,y-.26,-.016),(1.218,.014,.087),cyan)
box((4.966,-1.822,-.012),(1.77,.852,.505),sil,.038)
for x in [4.582,5.365]:
 cyl((x,-1.822,.25),.305,.044,char)
 for i in range(12):box((x,-1.822,.279),(.571,.027,.021),metal,.005,(0,0,i*pi/12))
 cyl((x,-1.822,.294),.071,.032,sil)
take('hvac');show(vent,False)
curr=pipes
for i in range(4):
 z=.014+.057*i;x=-5.89+i*.221;y=1.98-.204*i
 pipe([(x,-2.192,-.337),(x,-2.192,z),(x,y,z),(5.32-i*.73,y,z),(5.32-i*.73,.15-i*.596,z),(4.07-i*.765,.15-i*.596,z),(4.07-i*.765,.15-i*.596,-.408)],.05 if i else .082,[ice,sky,ice,sky][i])
for i,x in enumerate([-4.295,-2.172,.682]):
 for j in range(2):
  xx=x+.187*j;yy=-1.878+.272*i+.196*j
  pipe([(xx,1.98-.204*j,.012+.057*j),(xx,yy,.022),(xx+1.064,yy,.02),(xx+1.064,yy,-.527)],.054,[ice,sky][j])
pipe([(-5.88,-2.31,-.136),(-1.8,-2.31,-.136),(-.939,-1.468,-.136),(1.367,-1.468,-.136),(2.22,-.61,-.136),(5.61,-.61,-.136),(5.61,2.24,-.136)],.077,sil)
take('water');show(pipes,False)
curr=power
for k in range(9):
 y=1.02-k*.128;x=5.23-.982*k;yy=(-1 if k%2 else 1)*(1.676+.11*(k%4))
 pipe([(-5.74,-2.21,0),(-5.74+.096*k,-2.08,0),(-5.74+.096*k,y,0),(x,y,0),(x,yy,0),(x+.43,yy,0)],.022,amb)
 box((x+.43,yy,0),(.176,.16,.14),brass)
 for i in [0,1]:
  pipe([(x,yy,0),(x-.28,yy,.014),(x-.28,yy,.276+.053*i)],.017,amb)
box((-5.364,-2.157,0),(1.349,.617,.397),char)
for i in range(10):box((-5.878+.117*i,-2.157,.224),(.091,.436,.063),amb)
take('power');show(power,False)
curr=lamp
for k,y in enumerate([-2.035,1.02]):
 box((0,y,.021),(11.81,.099,.094),sil)
 for j in range(7):
  x=-5.16+j*1.662
  cyl((x,y,-.093),.132,.23,char);cyl((x,y,-.213),.114,.023,warm)
  orb((x,y,-.219),(.11,.11,.049),warm)
  light((x,y,-.228),(0,0,0),1.24,'FFCD6C',.105,kind='POINT')
for x in [-5.994,-1.242,1.756,5.85]:box((x,-.5,.098),(.073,4.553,.075),sil)
rim(0,0,.047,12.055,4.86,warm,.022)
take('lamp');show(lamp,False)
# close ups of the intersection
show(structure+vent,True)
snap('clash',(1.517,-2.312,1.17),(.19,.452,.089),41)
show(structure+vent,False)
show(lamp,True);curr=pipes
pipe([(-5,-1.631,0),(-2.057,-1.631,0),(-.25,-2.035,0),(1.07,-2.035,0),(1.8,-1.442,0),(5,-1.442,0)],.108,ice)
snap('clash2',(.574,-3.363,-.86),(-.161,-2.035,-.049),41)
b.ops.wm.save_as_mainfile(filepath=root+'../services.blend',compress=True)

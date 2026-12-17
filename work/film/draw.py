import sys,os,math,random,functools as ft,subprocess as sp,time
sys.path.insert(0,'../libs')
from math import pi,sin,cos
import skia as s,numpy as np
from captions import cues
W,H=1280,720
surf=s.Surface(W,H);c=surf.getCanvas()
F=['/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']
faces=[s.Typeface.MakeFromFile(f,2 if i!=2 else 0) for i,f in enumerate(F)]
gold='FFD08B';amber='FFA84B';mint='69E7C3';red='FF6453';paper='FFF7E7';blue='75CCFF';light='C1D5DE';sub='91A8B4';ink='08111B'
def sat(v):return min(1.,max(0.,v))
def ease(x):
 u=sat(x);return u*u*(3-2*u)
def E(a,b):return ease((t-a)/(b-a))
def L(a,b):return sat((t-a)/(b-a))
def cut(a,b,f=.24):return E(a,a+f)*(1-E(b-f,b))
def mix(a,b,u):return a+(b-a)*u
def C(h,a=1):return int(h,16)+round(255*sat(a))*16777216
def paint(h,a=1,w=0):
 p=s.Paint(Color=C(h,a),AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(s.Paint.kRound_Cap)
 return p
def rect(x,y,w,h,k,a=1,r=0,b=0):
 p=paint(k,a,b);q=s.Rect.MakeXYWH(x,y,w,h)
 if r:c.drawRoundRect(q,r,r,p)
 else:c.drawRect(q,p)
def circ(x,y,r,k=paper,a=1,w=0):c.drawCircle(x,y,r,paint(k,a,w))
def line(x1,y1,x2,y2,k=paper,a=1,w=1):c.drawLine(x1,y1,x2,y2,paint(k,a,w))
def arc(x,y,r,st,sp,k,a=1,w=1):c.drawArc(s.Rect.MakeLTRB(x-r,y-r,x+r,y+r),st,sp,False,paint(k,a,w))
def lightspot(x,y,r,k,a):
 if a<=.001:return
 p=s.Paint(Shader=s.GradientShader.MakeRadial((x,y),r,[C(k,a),C(k,a*.23),C(k,0)],[0,.35,1]));c.drawCircle(x,y,r,p)
def dot(x,y,k=gold,r=5,a=1):
 lightspot(x,y,r*6,k,a*.6);circ(x,y,r,k,a);circ(x,y,r*.51,paper,a)
def target(x,y,k,v,a=1,r=30):
 lightspot(x,y,r*3.7,k,a*.63);circ(x,y,r,k,a,1.6);circ(x,y,r*(1+v),k,a*(1-v),1.3);dot(x,y,k,5,a)
 for d in [0,90,180,270]:arc(x,y,r+9,d+v*30,27,k,a,2)
@ft.lru_cache(None)
def font(sz,id):
 f=s.Font(faces[id],sz);f.setSubpixel(True);f.setEdging(s.Font.Edging.kAntiAlias);return f
def txt(text,x,y,sz=32,k=paper,a=1,id=0,align=0,glow=0):
 if a<.003:return
 f=font(round(sz,1),id);width=f.measureText(text);left=x-width*(align+1)*.5
 if glow:
  p=paint(k,a*.55);p.setMaskFilter(s.MaskFilter.MakeBlur(s.kNormal_BlurStyle,glow));c.drawString(text,left,y,f,p)
 c.drawString(text,left,y,f,paint(k,a))
def rule(x,y,w,k=gold):
 line(x,y,x+w,y,k,.76,1.2);circ(x,y,2.7,k)
@ft.lru_cache(None)
def img(k):
 p='plates/'+k+'.png' if '/' not in k else k
 return s.Image.open(p).makeRasterImage()
sam=s.SamplingOptions(s.FilterMode.kLinear)
def raw(p,x,y,w,a=1,height=None):
 if a<.003:return
 h=height if height else w*p.height()/p.width()
 c.drawImageRect(p,s.Rect.MakeXYWH(x-w*.5,y-h*.5,w,h),sam,s.Paint(Alphaf=sat(a)))
def pic(k,x=640,y=360,w=1280,a=1,h=None):raw(img(k),x,y,w,a,h)
def zoom(x,y,z,xx=640,yy=360):
 c.save();c.translate(xx,yy);c.scale(z,z);c.translate(-x,-y)
def grad(x,y,u,v,k,a,b,w=1280,h=720):
 p=s.Paint(Shader=s.GradientShader.MakeLinear([(x,y),(u,v)],[C(k,a),C(k,b)]));c.drawRect(s.Rect.MakeWH(w,h),p)
def grid(a=.11):
 for i in range(0,1280,48):line(i,0,i,720,sub,a)
 for j in range(0,720,48):line(0,j,1280,j,sub,a)
c.clear(C('050A11'));lightspot(624,304,732,'244256',.71);lightspot(270,600,478,'0B394B',.34);grid(.047)
random.seed(821)
for i in range(680):circ(random.random()*1280,random.random()*720,random.random()*1.04,light,random.random()*.28)
back=surf.makeImageSnapshot()
def bg():
 c.drawImage(back,0,0)
 for i in range(39):
  x=(i*167.5+t*4)%1290;y=(i*83.9-t*(3+i%6))%733
  circ(x,y,1.05 if i%5 else 1.76,gold if i%2 else blue,.21+.14*sin(i+t))
def lower():
 grad(0,520,0,720,'02070E',0,.94)
def subtext():
 for a,b,v in cues:
  if a<=t<b:
   if a==26.4 or a==80.6:return
   k=min(L(a,a+.085),1-L(b-.065,b))
   if a==0:k=1
   pieces=v.split('|');f=font(35,0);x=640-sum(f.measureText(q) for q in pieces)/2
   for i,u in enumerate(pieces):
    txt(u,x,655+6*(1-k),35,gold if i%2 else paper,k,0,-1,5);x+=f.measureText(u)
   break
def head():
 if t>=100.4 or 14.95<t<19 or 26.35<t<28 or 80.55<t<83.7:return
 sections=[(0,'开门'),(7,'当画图变得廉价'),(19,'需求的真相'),(39,'图纸之外'),(58,'判断与取舍'),(74,'淘汰与进化'),(93,'回到最初')]
 j=max(i for i,x in enumerate(sections) if x[0]<=t)
 grad(0,0,0,137,'040A11',.79,0)
 txt(f'{j+1:02d}',58,58,19,gold,.97,2,-1);line(97,42,97,59,gold,.5,1)
 txt(sections[j][1],117,58,18,paper,.89,1,-1)
 for i in range(7):line(1058+i*24,52,1074+i*24,52,gold if i<=j else paper,1 if i<=j else .3,2.5)
def plate(k,at,dur=2):
 pic(k,640,360,1280+144*L(at,at+dur))
def swing(prefix,idx):
 i=int(idx)
 def name(j):return ('d' if j>13 else prefix)+str(j)
 pic(name(i))
 if idx-i>.002:pic(name(i+1),640,360,1280,idx-i)
def opening():
 if t<.87:
  q=E(.13,1.03)
  zoom(640-244*q,360-132*q,.975+2.28*q);pic('home');c.restore()
 elif t<4.75:
  movement=L(.89,1.88);p=min(13,13*(1-math.cos(movement*1.7))/1.1288)
  if 1.89<t<2.22:p=13-1.6*sin((t-1.89)*pi/.33)
  dt=max(t-1.87,0);dx=sin(dt*66)*21*math.exp(-9*dt)
  zoom(640-80*E(2,4.9),360+44*E(2,4.9),1.03+dx/1000+.147*E(2,4.9),640+dx)
  swing('d',p)
  q=E(1.86,2.08)
  rect(0,0,1280,720,ink,q*.22)
  target(518,453,red,dt%1,q,32);line(540,425,700,274,red,q*E(2,2.4),1.7);line(700,274,913,274,red,q*E(2,2.4),1.7)
  txt('开门受阻',806,256,32,paper,E(2.25,2.53),0,0,5)
  c.restore()
 else:
  u=E(4.7,5.75);pic('../raw/scan.jpg',640,330,1670-390*u)
  target(640-124*(1670-390*u)/1280,330+84*(1670-390*u)/1280,red,(t*.93)%1,1,22)
  grad(611,0,1132,0,ink,0,.72)
  txt('冰箱门',942,303,43,paper,E(4.77,5.1));txt('打不开。',956,406,79,gold,E(5.44,5.61),0,0,11)
keys=['home','alt0','alt1','alt2','alt3','alt4']
def tiles(x0,y0,spacing,fac,alpha=1,small=False):
 h=spacing*.604
 for j in range(-7,8):
  for i in range(-8,9):
   x=x0+i*spacing;y=y0+j*h
   if x<-spacing*.5 or x>1280+spacing*.5 or y<-h*.5 or y>720+h*.5:continue
   k=keys[(i+3*j+j*j+int(t*1.33))%6]
   if small:pic(k,x,y,spacing*.99,alpha)
   else:pic(k,x,y,spacing*.99,alpha*(1-fac if abs(i)+abs(j)>0 else 1))
def ai():
 if t<11:
  u=L(7,11);i=max(0,sum(t>k for k in [7.94,8.75,9.49,10.08,10.61]))
  pic(keys[i],640,340,1080+85*sin(u*pi))
  txt(['胡桃木','自然原木','深色极简','暖白侘寂','复古绿','现代东方'][i],638,581,24,gold,.96,0,0,6)
  for h in range(6):circ(590+h*20,605,3,gold,1 if h==i else .22)
 elif t<15.3:
  p=E(11,14.78);tiles(640,345,1080*pow(.134,p),E(14.26,15.28))
 else:
  q=E(15.3,16.04);pic('home',640,337,146+896*q,.91-.56*q)
  rect(0,0,1280,720,ink,.26)
  rule(567,237,146)
  txt('AI时代，',651,302,45,mint,q)
  txt('我们装房还需要设计师吗？',647,414+19*(1-q),74,paper,q,0,0,8)
  txt('THE FUTURE OF INTERIOR DESIGN',640,472,18,gold,E(15.75,16.33),2)
def plan():
 z=E(21.82,24.37);alpha=1-E(25.6,26.64)
 zoom(640,348,.87+.10*E(19,21.43),640,337)
 x=831+107*z
 rect(155,124,970,439,'192B37',.9)
 rect(509,124,x-509,439,'236455',.65)
 for a in range(164,1125,18):line(a,125,a,562,light,.09)
 for a in range(133,560,53):line(155,a,1125,a,light,.09)
 def b(x,y,w,h,col='93ACB7',r=4):
  rect(x,y,w,h,col,.15,r);rect(x,y,w,h,col,.72,r,1.5)
 b(161,130,342,68);b(162,198,63,164);b(239,132,65,64);b(268,277,157,66);b(337,285,65,42)
 for xx in [267,313,359]:circ(xx,369,16,sub,.92,1.5)
 for a in [350,379]:
  for y in [151,175]:circ(a,y,10,sub,.9,1.2)
 for i in range(3):b(564+i*69,138,65,85,'93E3C0',12)
 b(543,131,242,103,'AAC9C1',10);b(566,239,201,134);b(626,276,112,51,light,19)
 b(561,526,224,29);b(605,536,149,6)
 b(972,179,144,193);b(990,189,50,36);b(1047,189,50,36);b(977,236,134,131);b(x+9,498,1108-x,55)
 rect(155,124,970,439,light,.94,0,8)
 for u in [508,x]:
  line(u,124,u,406,paper,.94,8);line(u,500,u,563,paper,.9,8)
  arc(u,406,82,0,90,light,.74,1.4);line(u,406,u+82,406,light,.71,2)
 txt('厨房',333,476,25,light);txt('卧室',1065,431,25,light)
 txt('客厅',671+52*z,414,28,paper)
 txt(f'{18.6+6.2*z:.1f} m²',671+52*z,472,43,mint,1,2,0,7)
 line(508,94,x,94,mint,.7,1.2)
 for i in [508,x]:line(i,85,i,110,mint,.9,1.4)
 if z>0:
  for j in range(22):line(831,130+j*19,831,138+j*19,mint,z*.75)
  for i in range(3):
   v=827+(23*i+55*t)%82
   for d in [-1,1]:line(v,277,v-11,277+d*11,gold,z*.94,2.5)
 c.restore()
 if alpha<1:rect(0,0,1280,720,'050A11',1-alpha)
 if t>26.25:
  q=E(26.27,26.71);lightspot(640,342,231,amber,.081*q)
  txt('为什么？',657,385,98+7*L(26,28),gold,q,0,0,12)
def ray(x0,y0,x1,y1,v,a=1,shimmer=1):
 x=mix(x0,x1,v);y=mix(y0,y1,v)
 for w,opa in [(22,.063),(10,.19),(4,.33),(1.7,.997)]:line(x0,y0,x,y,gold,a*opa,w)
 dot(x0,y0,gold,4,a);dot(x,y,gold,6,a)
 for g in range(5):
  u=(t*.52+g*.2)%1;circ(mix(x0,x,u),mix(y0,y,u),1.65,paper,shimmer*a)
def family():
 if t<29.63:
  pic('before',640,355,1368-88*E(28,29.63))
  rect(0,0,1280,720,'0F141B',1-E(28,28.42));return
 if t>36.86:
  pic('parent',610,351,1351+139*L(36.87,39))
  lightspot(686,362,311,gold,.136)
  return
 zoom(640,362,1.02+.084*L(29.65,36.9))
 pic('again');p=E(33.42,34.73);q=E(34.08,35.69);a=E(29.72,30.2)
 pic('clear',640,360,1280,p)
 rect(0,0,1280,720,'0C1522',(.38-.24*q)*a)
 v=E(30.1,31.49)
 ray(345,244,569,341,v,a)
 if t>31.47:target(569,341,red,(t-.47)%1,1-p,17)
 if p>0:ray(569,341,948,511,q,p)
 if q>.86:lightspot(950,511,155,gold,.21*E(35.2,36))
 c.restore()
systems=['arch','hvac','water','power','lamp']
names=['建筑结构','空调风管','给排水','电气线路','吊顶灯具']
colors=[light,mint,blue,gold,paper]
def exploded():
 q=E(39,40.26);split=E(40.1,43.86)*(1-E(47.51,49.33))
 if t<40.36:pic('home',640,336,1030-125*q,1-q)
 z=E(47.59,49.57);x=640+31*split;focus=E(43.85,47.4)
 w=1042-191*split+388*z+32*focus*split
 for j in [4,3,2,1,0]:
  y=340+(j-2)*(17+86*split)
  vis=E(39.23+.375*j,40.28+.375*j)
  col=colors[j];accent=cut(41.58+1.22*j,43.66+1.22*j,.54)
  lightspot(x,y,209,col,.145*vis*accent)
  pic(systems[j],x,y,w,vis*(.90+.10*accent))
  if split>.1:
   h=(j-2)*103+328
   xx=297+47*sin(.92*j+1.05)
   txt(names[j],170,h+8,24,col,split,1,1)
   line(189,h,224,h,col,split*.69)
   line(224,h,xx,y-25,col,split*.67)
   dot(xx,y-25,col,3.34,split)
   if accent>.01:
    u=L(41.58+1.22*j,43.66+1.22*j)
    line(312+640*u,y-33,378+640*u,y-20,col,accent,2.35)
    dot(378+640*u,y-20,col,4,accent)
 for j,(x,y) in enumerate([(633,310),(911,389),(367,346)]):
  if t>48.55+.16*j:target(x,y,red,(t-.13*j)%1,E(48.5+.17*j,48.87+.17*j))
def clash():
 j=0 if t<51.19 else 1 if t<52.96 else 2
 x,y=[(632,361),(674,348),(817,279)][j];a=[49.33,51.19,52.96][j];q=E(a,a+.43)
 zoom(x,y,1.09+L(a,a+1.76)*.1,x,y)
 pic(['clash','clash2','switch'][j],640,360,1300,1,733)
 rect(0,0,1280,720,ink,.34)
 if j==2:
  rect(767,204,125,147,'243447',.8,8);rect(767,204,125,147,red,.88,8,2)
  rect(781,219,97,119,paper,.68,3,1.4);line(810,236,848,236,paper,.8,2)
 target(x,y,red,(t-a)%1,q,52)
 c.restore()
 g=['风管 × 结构梁','灯具 × 给水管','柜门 × 开关'][j]
 grad(48,0,605,0,'030714',.92,0)
 txt('0'+str(j+1)+'   /   03',96,293,23,red,q,2,-1)
 txt(g,93,364,46,paper,q,0,-1)
 line(97,394,97+201*q,394,red,.82,2)
def clearall():
 p=E(54.8,56.55)
 for j in [4,3,2,1,0]:
  pic(systems[j],640,337+(j-2)*(58-43*p),924+56*p,1-E(56.21,57.29))
 for j,(x,y) in enumerate([(466,281),(786,355),(551,417)]):
  ok=t>55.2+j*.39;target(x,y,mint if ok else red,(t-.37*j)%1,1-E(56.8,57.5),19)
 pic('home',640,334,1015-156*E(56.72,58),E(56.22,57.45))
def design():
 if t<49.33:exploded()
 elif t<54.8:clash()
 else:clearall()
def scene(t0):
 global t
 t=t0;bg()
 if t<7:opening()
 elif t<19:ai()
 elif t<28:plan()
 elif t<39:family()
 elif t<58:design()
 elif t<74:network()
 elif t<93:evolve()
 else:ending()
 lower();head();subtext()
 return surf.makeImageSnapshot()
def orbit(x,y,rx,ry,k,a=1,w=1):
 c.drawOval(s.Rect.MakeXYWH(x-rx,y-ry,rx*2,ry*2),paint(k,a,w))
def route(x,y,u,v,m,n,k,a,r=1,dt=0):
 if a<.006:return
 g=s.Path();g.moveTo(x,y);g.quadTo(u,v,m,n)
 c.drawPath(g,paint(k,a*.49,r))
 for b in [0,.5]:
  q=(t*.54+dt+b)%1
  dot((1-q)**2*x+2*q*(1-q)*u+q*q*m,(1-q)**2*y+2*q*(1-q)*v+q*q*n,k,2.25+r*.5,a*.91)
def network():
 q=E(58,59.51);p=E(66.9,69.5);z=E(72.98,74.12)
 u=E(60.38,61.33)*(1-p)
 points=[(408,140),(856,140),(1082,334),(856,525),(408,525),(198,334)]
 names=['业主','预算','施工','商家','工期','品质'];cols=[gold,gold,blue,mint,amber,light]
 A=[E(58.5+j*.18,59.18+j*.18)*(1-z) for j in range(6)]
 for i in range(3):orbit(640,333,440+i*10,216+i*6,light,(.235-i*.07)*q*(1-z))
 for j in range(60):
  v=j*pi/30
  line(640+464*cos(v),333+233*sin(v),640+472*cos(v),333+238*sin(v),light,.36*q*(1-z))
 for i,(x,y) in enumerate(points):
  if i<5:
   for j in range(i+1,6):
    m,n=points[j];a=E(59.95+.36*(j+i*2),60.53+.36*(j+i*2))*(1-p)
    r=((i*33+j*2)%8-4)*22
    route(x,y,(m+x)/2+r,(n+y)/2+r,m,n,red if j%2 else gold,a*.92,1.23,j*.13)
  q1=A[i]
  route(x,y,mix(x,640,.55),mix(y,326,.55),640,326,gold if p>.5 else cols[i],q1*(1-.74*u),1.5+p*.56,i*.23)
 if t<68.9:
  pic('home',640,333,858-329*q-133*p,(1-.77*u)*(1-p))
 else:
  lightspot(640,333,260,gold,.126*p)
 pic('dusk',640,326,535+735*z,p)
 for i,(x,y) in enumerate(points):
  a=A[i];col=cols[i] if p<.5 else gold
  start=[60.02,60.02,61.62,63.2,64.88,66.48][i];end=[61.59,61.59,63.16,64.87,66.47,67.64][i]
  v=cut(start,end,.35);k=46+v*6
  lightspot(x,y,100,col,(.29+.36*v)*a)
  circ(x,y,k,ink,a*.98);circ(x,y,k,col,a*(.6+.36*v),1.5)
  arc(x,y,k+6,t*43+i*66,54+37*v,col,a,2.43)
  if v>.001:circ(x,y,k+34*((t-start)%1),col,v*.38*(1-((t-start)%1)),1)
  txt(names[i],x,y+10,26,col,a)
 if t>67:
  h=E(67.17,67.99)*(1-z);xx=333+108*E(68.25,69.45)
  rect(517,xx-42,246,76,ink,h*.9,38)
  line(547,xx,576,xx,gold,h);line(704,xx,733,xx,gold,h)
  txt('设计师',640,xx+12,36,gold,h,0,0,9)
def croppic(k,x,y,w,h,scale=1,dx=0,dy=0,a=1):
 if w<1 or h<1:return
 c.save();c.clipRect(s.Rect.MakeXYWH(x,y,w,h))
 pic(k,x+w/2+dx,y+h/2+dy,max(h*16/9,w)*scale,a)
 c.restore()
def evolve():
 if t<78.42:
  i=0 if t<76.26 else 1 if t<77.34 else 2
  a=[74,76.26,77.34][i];b=[76.26,77.34,78.42][i]
  q=L(a,b);r=E(a,a+.3)
  u=E(74,74.83)
  if not i:pic('dusk',640,326,1270,1-u)
  x=422-33*q
  if i<2:
   c.save();c.clipRect(s.Rect.MakeXYWH(71,117,692,411))
   pic(['clear','clash'][i],x,320,753+41*q,r)
   if i==0:ray(225-39*q,251,580-28*q,409,E(74.54,75.89),u)
   if i==1:target(389,323,red,q,r)
   c.restore()
  else:pic('alt3',411,321,775+49*q,r)
  for z in [0,1]:
   for d in [0,1]:
    x=71+692*z;y=117+411*d
    line(x,y,x+22*(1-2*z),y,light,.84*u,2);line(x,y,x,y+22*(1-2*d),light,.84*u,2)
  x=71+692*q;lightspot(x,300,140,mint,.22);line(x,116,x,529,mint,.8,2);dot(x,117,mint)
  txt('AI',901,202,50,mint,u,2,-1,6)
  for j,label in enumerate(['理解需求','识别冲突','优化方案']):
   y=277+91*j;h=1 if i>=j else .24
   circ(912,y-13,5,mint,u*h);txt(label,948,y,37,paper,h*u,0,-1)
   line(906,y+27,1135,y+27,light,.26*u)
   if i==j:line(906,y+27,906+229*q,y+27,mint,u,2)
 elif t<83.72:
  q=E(78.42,80.56);v=E(80.55,81.24)
  tiles(640,321,294-150*q+45*v,0,.57-.35*v,True)
  grad(120,0,630,0,'07101C',.25,.75)
  grad(1160,0,650,0,'061020',.09,.5)
  if t<80.6:
   txt('？',656,447,293,gold,E(78.5,79.26),0,0,26)
  else:
   g=1-E(83.23,83.72)
   line(532,185,748,185,gold,.66*g)
   txt('那些',640,260,43,paper,v*g)
   txt('只会画图',640,394+22*(1-v),112,gold,v*g,0,0,18)
   txt('的设计师。',659,486,55,paper,E(80.89,81.46)*g)
 else:
  q=E(83.7,84.66);u=E(84.98,87.64);v=E(87.85,88.65)
  h=136+7*L(84,93)
  for y,label in [(180,'传统绘图'),(326,'AI 辅助')]:
   first=y==180
   txt(label,80,y-18,24,gold if not first else light,q,1,-1)
   ww=1114*q*(1 if first else 1-.84*u)
   for i,part in enumerate(['建模','绘图','渲染']):
    x=80+i*ww/3
    rect(x,y,max(0,ww/3-3),67,'304452' if first else '3CC8A5',q*(.85-i*.09),3)
    if first or u<.966:txt(part,x+ww/6,y+43,23,paper if first else ink,q*(1 if first else 1-E(86.6,87.14)),1)
   if not first:
    rect(80,y,178,67,'38AB90',E(87.06,87.83),3)
    txt('AI 出图',166,y+44,25,ink,E(87.15,87.65),3)
  line(80,410,1190,410,mint,.32*q);dot(1190-936*u,410,mint,3.9,q)
  for j,(name,k) in enumerate(zip(['需求理解','专业判断','施工统筹','交付负责'],['clear','clash','power','dusk'])):
   start=[87.25,88.11,89.04,89.97][j];v=E(start,start+.68);y=330+32*(1-v);x=268+234*j
   if v<=.01:continue
   rect(x,y,221,236,'132436',v,2)
   if j==2:
    for h1,m in enumerate(systems):pic(m,x+111,y+36+27*h1,246,v)
   else:croppic(k,x,y,221,165,1.13+L(start,start+4)*.15,65 if j==0 else 0,0,v)
   txt(name,x+110,y+212,26,gold,v,0,0,5)
   line(x,y,x+221*v,y,mint,v,2.5)
  if t>92.57:rect(0,0,1280,720,ink,E(92.57,93))
def ending():
 if t<97.36:
  u=E(93,93.38);a=E(94.35,95.24);v=E(95.39,97.08)
  zoom(565+75*v,402-42*v,1.17-.17*v)
  if t<95.4:
   rev=13*(1-E(93.51,94.34))
   swing('d',rev)
  if t>93.91:
   if t<95.39:pic('f0',640,360,1280,a)
   else:swing('f',20*v)
  rect(0,0,1280,720,ink,.19*(1-v))
  if t<95.7:
   target(518,453,red if a<.78 else mint,(t-.1)%1,u*(1-E(95.31,95.67)),34)
   h=cut(93.86,95.67,.31)
   for x in [427,518]:line(x,368,x,501,light,h,1.45)
   line(427,389,518,389,gold,h,1.6)
   for x in [427,518]:line(x-6,395,x+6,383,gold,h,2)
  c.restore()
  rect(0,0,1280,720,ink,1-u)
 else:
  q=E(97.34,98.87)
  pic('dusk',641,333,1366-277*q-129*L(99,105),1)
  g=cut(97.52,100.76,.62)
  if g>.005:
   w=(1366-277*q-129*L(99,105))/1280
   ray(641-50*w,333-96*w,641+202*w,333+65*w,E(97.69,98.83),g*.76)
  v=E(100.01,101.45)
  if v>0:
   rect(0,0,1280,720,'040C15',.71*v)
   lightspot(640,273,440,'77472A',.17*v)
   txt('AI 能代替设计，',654,263,55,paper,v,0,0,7)
   txt('却代替不了真正的设计师。',667,365,71,gold,E(100.55,101.7),0,0,10)
   k=E(101.32,102.21)
   line(640-95*k,423,640+95*k,423,gold,k*.78)
   txt('而只会画图的设计师，终将被淘汰。',648,496,32,paper,E(101.99,102.61))
  rect(0,0,1280,720,'010409',E(104.57,105.07))

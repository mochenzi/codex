s.cycles.samples=8
s.render.resolution_x=880;s.render.resolution_y=495
show(fixtures,False)
door(0);shift(-.25)
curr=gr
for x,ma in [(.591,hot if 'hot' in globals() else red),(.719,cold)]:
 cyl((x,.14,.068),.018,.14,steel);cyl((x,.14,.137),.023,.047,ma)
cyl((.4,.14,.038),.061,.076,pvc);cyl((.4,.14,.079),.071,.035,pvc);cyl((.4,.14,.097),.054,.001,ink)
snap('outlet',(-.23,.872,.435),(.404,.131,.083),48,dof=1.038,fstop=4)
drop(gr);shift(.25)
door(theta);drawer(.151)
light((-1.396,.933,.74),(0,0,0),.85,'FF3405',.033,kind='POINT')
snap('blocked',(-.62,.336,1.063),(-1.225,1.013,.691),40)
drop(gr)
door(rad(105));show(west,False)
drawer(.46)
snap('released',(-.62,.336,1.063),(-1.225,.816,.663),37)
drop(gr)
# Alternative
show(shell,False);show(stools,False)
curr=gr
light((-2,-2,5),(0,0,.5),370,'FFEFD2',4)
light((3,-2,3),(0,0,.5),190,'CEF0FF',3)
light((-3,2,2),(0,0,.5),130,'FFCF84',3)
world.inputs[0].default_value=color('0D1D2C');world.inputs[1].default_value=.75
box((0,.39,-.038),(6.55,3.22,.073),dark)
def view(n):snap(n,(-3.62,-5.16,5.9),(-.18,.61,1.02),ortho=7.41)
view('less')
for obj in west:obj.location.x-=.467
show(west,True)
for y in [-.665,.288]:
 for j in range(6):line([(-1.467+.079*j,y,.929),(-1.414+.079*j,y,.929)],.006,gold)
view('split')
drop(doorparts)
for obj in west:obj.location.x+=.467
for k in [-1,1]:
 a=k*rad(75);hx2=-1.12+k*.43
 def part(t,z,X,Z,Y,mt,dy=.032):box((hx2-t*k*cos(a)-dy*sin(a),hy-t*k*sin(a)+dy*cos(a),z),(X,Y,Z),mt,.006,(0,0,a))
 part(.215,1.123,.427,2.19,.064,steel)
 part(.215,1.123,.397,2.13,.014,cold,.067)
 part(.389,1.143,.021,.708,.023,black,-.042)
view('double')

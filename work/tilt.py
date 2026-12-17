s.cycles.samples=8
s.render.resolution_x=880;s.render.resolution_y=495
show(fixtures,False)
# Alternative
show(shell,False);show(stools,False)
curr=gr
light((-2,-2,5),(0,0,.5),370,'FFEFD2',4)
light((3,-2,3),(0,0,.5),190,'CEF0FF',3)
light((-3,2,2),(0,0,.5),130,'FFCF84',3)
world.inputs[0].default_value=color('0D1D2C');world.inputs[1].default_value=.75
box((0,.39,-.038),(6.55,3.22,.073),dark)
def view(n):snap(n,(-3.62,-5.16,5.9),(-.18,.61,1.02),ortho=7.41)
for obj in west:obj.location.x-=.467
show(west,True)
for y in [-.665,.288]:
 for j in range(6):line([(-1.467+.079*j,y,.929),(-1.414+.079*j,y,.929)],.006,gold)
drop(doorparts)
for obj in west:obj.location.x+=.467
curr=doorparts
for k in [-1,1]:
 a=k*rad(75);hx2=-1.12+k*.43
 def part(t,z,X,Z,Y,mt,dy=.032):box((hx2-t*k*cos(a)-dy*sin(a),hy-t*k*sin(a)+dy*cos(a),z),(X,Y,Z),mt,.006,(0,0,a))
 part(.215,1.123,.427,2.19,.064,steel)
 part(.215,1.123,.397,2.13,.014,cold,.067)
 part(.389,1.143,.021,.708,.023,black,-.042)

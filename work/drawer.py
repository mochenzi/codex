def drawer(d):
 global curr
 curr=gr
 box((-1.12,1.175-d,.619),(.600,.039,.175),cold,.009)
 for x in [-1.411,-.829]:box((x,1.396-d,.606),(.018,.429,.158),cold)
 box((-1.12,1.396-d,.535),(.586,.429,.014),cold)
 for j in range(4):
  for k in range(3):
   x=-1.332+.141*j;y=1.275-d+.122*k
   orb((x,y,.625),(.064,.056,.071),red);line([(x,y,.679),(x+.011,y,.711)],.004,oak)

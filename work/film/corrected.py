exec(open('/workspace/work/film/base.py').read())
show(fixtures,False)
light((-.95,.73,2.6),(-1.14,1.2,.65),15,'81DFFF',.63)
for i in list(range(14)):
 if os.path.exists(root+f'f{i}.png'):continue
 a=theta*(i/13)
 door(a)
 show(west,False)
 snap(f'f{i}',(.205,-1.238,1.928),(-1.135,.446,1.051),49)

exec(open('draw.py').read())
for t in [.04,1.5,3.2,6.4,8.2,16.5,23.9]:
 bg()
 if t<7:opening()
 elif t<19:ai()
 else:plan()
 lower();head();subtext();surf.makeImageSnapshot().save(str(t)+'.jpg',s.kJPEG,88)

import sys, os
os.chdir('/workspace/work/film')
exec(open('../scene.py').read().replace("box((3.4,-.85,1.65),(.10,5.7,3.30),wall)","").replace('7.5,\'FFD396\'','4.4,\'FFD396\'').replace('225,\'FFF5DD\'','115,\'FFEDD3\'').replace('125,\'DBECFF\'','59,\'DBECFF\''))
root='/workspace/work/film/renders/'
s.cycles.samples=5;s.cycles.glossy_bounces=1;s.cycles.diffuse_bounces=1;s.cycles.max_bounces=2;s.render.resolution_x=960;s.render.resolution_y=540
s.view_settings.look='AgX - High Contrast'

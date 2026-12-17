import os
os.chdir('/workspace/work/film')
def bundle(name,items,anim=False):
 cl=b.data.collections.new(name);s.collection.children.link(cl)
 if anim:
  obj=b.data.objects.new(name,None)
  cl.objects.link(obj)
  obj.empty_display_type='CIRCLE';obj.empty_display_size=.6
 else:obj=None
 for el in set(items):
  cl.objects.link(el)
  if el in list(s.collection.objects):s.collection.objects.unlink(el)
  if el.hide_render:el.hide_viewport=True
  if anim:el.parent=obj
 return obj
def output(name):
 s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=32;s.cycles.use_denoising=True
 s.render.fps=30;s.render.filepath='//frames/'+name+'-'
 for scr in b.data.screens:
  for a in scr.areas:
   if a.type=='VIEW_3D':
    v=a.spaces.active
    v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=3
    v.shading.color_type='MATERIAL';v.shading.show_cavity=True
    v.overlay.show_overlays=False
 b.context.view_layer.update()
 b.ops.wm.save_as_mainfile(filepath='/workspace/work/film/out/'+name+'.blend',compress=True)
def aimcam(name,loc,target,lens=0,ortho=0):
 eye.name=name;eye.location=loc;eye.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 if ortho:cam.type='ORTHO';cam.ortho_scale=ortho
 else:cam.type='PERSP';cam.lens=lens
exec(open('home.py').read().split("save('home')")[0])
show(west,False)
aimcam('住宅全景',(7.54,-16.82,12.607),(2.862,-.707,1.021),ortho=16.71)
for name,loc,look,lens in [('家庭视线',(5.23,-9.67,5.467),(3.76,-.288,1.238),47),('厨房看向客厅',(.20,-.291,1.798),(4.255,-.656,1.112),39),('开门近景',(.205,-1.238,1.928),(-1.135,.446,1.051),49)]:
 camera=b.data.cameras.new(name);camera.lens=lens
 obj=b.data.objects.new(name,camera);s.collection.objects.link(obj)
 obj.location=loc;obj.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
for name,objs in [('01 / 住宅',shell),('02 / 厨房',room+gear+stools+fixtures),('03 / 岛台',isle),('04 / 原岛台延伸段',west),('05 / 客厅',living+aperture),('06 / 隔墙',fill),('07 / 人物和积木',body)]:bundle(name,objs)
ob=bundle('08 / 冰箱门',doorparts,True);ob.location=(hx,hy,0)
for e in doorparts:e.location-=Vector((hx,hy,0))
for frame,theta1 in [(1,0),(13,0),(58,103),(90,103)]:
 ob.rotation_euler[2]=rad(-theta1);ob.keyframe_insert(data_path='rotation_euler',frame=frame)
s.frame_end=90;s.frame_set(61)
output('Home')
exec(open('mep.py').read().split("take('lamp');")[0].replace("def take(n):snap(n,(5,-16,6.29),(0,0,0),ortho=14.74)","def take(n):pass"))
for obj in list(s.collection.objects):
 if obj not in structure+vent+pipes+power+lamp+[eye] and (obj.type!='LIGHT' or obj.hide_render):b.data.objects.remove(obj,do_unlink=True)
aimcam('系统分解',(5,-16,6.29),(0,0,0),ortho=19.56)
for i,(name,obs) in enumerate([('01 / 建筑结构',structure),('02 / 空调风管',vent),('03 / 给排水',pipes),('04 / 电气线路',power),('05 / 吊顶灯具',lamp)]):
 show(obs,True);ob=bundle(name,obs,True)
 for frame,h in [(1,.3),(29,.3),(145,1.92),(252,1.92),(308,.3)]:
  ob.location.z=(2-i)*h;ob.keyframe_insert(data_path='location',frame=frame)
s.frame_end=308;s.frame_set(175)
output('Systems')

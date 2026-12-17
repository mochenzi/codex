import draw as d,subprocess as sp,time
t=time.time()
p=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size','1280x720','-framerate','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','15','-pix_fmt','yuv420p','-g','60','draft.mp4'],stdin=sp.PIPE)
for i in range(3150):
 snap=d.scene(i/30)
 p.stdin.write(snap.tobytes())
 if i%150==0:print(i/30, time.time()-t,flush=True)
p.stdin.close()
assert p.wait()==0

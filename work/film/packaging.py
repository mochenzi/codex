from pathlib import Path
import zipfile
import draw as d,skia as s
from captions import cues
from math import floor
out=Path('../../output')
sub=Path('out/design.srt')
# Each time is the first frame of an index entry, not a chapter boundary.
clips=[(5.96,'冰箱门撞停'),(13.97,'AI 批量出图'),(36.58,'家长与孩子的视线'),(45.1,'五层系统分解'),(72.17,'设计师的取舍'),(99.56,'回到同一个家')]
w=1544;h=1594
x=s.Surface(w,h);q=x.getCanvas();q.clear(d.C('071019'))
def put(t,x,y,sz,col,face=1):
 q.drawString(t,x,y,d.font(sz,face),d.paint(col))
put('AI时代，我们装房还需要设计师吗？',43,87,54,d.paper,0)
put('动态分镜    /    01:45',1210,81,25,d.gold)
q.drawLine(44,126,1498,126,d.paint('465363',.96,1))
for i,(t,name) in enumerate(clips):
 a=44+i%2*738;b=165+i//2*474
 f=d.scene(round(t*30)/30)
 q.drawImageRect(f,s.Rect.MakeXYWH(a,b,716,402.75),d.sam)
 q.drawRect(s.Rect.MakeXYWH(a,b,716,402.75),d.paint('385163',.7,1))
 put('%02d:%02d'%(t//60,t%60),a,b+442,24,d.mint,2)
 put(name,a+103,b+442,25,d.paper)
x.makeImageSnapshot().save(str(out/'AI-Design-Preview.jpg'),s.kJPEG,94)
x.makeImageSnapshot().resize(760,785).save('out/poster.jpg',s.kJPEG,88)
src=Path("out/说明.txt")
src.write_text('''《AI时代，我们装房还需要设计师吗？》
动态分镜样片 · 105 秒 · 16∶9 · 30 帧/秒 · 1280 × 720

审片
01-Frames 保存 28 张关键帧。文件名顺序为分、秒、帧，最后一项以 30 帧为一秒。
02-Edit 包含全片文字的 SRT、配乐和动作音效。两个 WAV 文件均为 48 kHz 立体声，从时间线 0 秒对齐。音乐与音效为独立的混音前分轨，未加人声。
样片已经包含字幕。SRT 用于修改文案和重排时间，直接叠在样片上会出现双字幕。

三维场景
03-Blender 内的两个文件以 Blender 4.3.2 制作，使用 Cycles。它们是动画合成使用的主体模型，镜头与分层动画可分别调整。
Home.blend 含住宅、人物、厨房和客厅。当前为住宅全景，冰箱门绕轴打开。另有家庭视线、厨房看向客厅和开门近景三个摄像机。
Systems.blend 含建筑结构、空调风管、给排水、电气线路和吊顶灯具五组构件。时间线从合拢到分层再合拢，默认停在分层全景。
空间关系、户型面积、管线和时间对比用于说明片中的假设案例，未采用实测工程数据。

重新合成
04-Code 提供本轮样片的动画合成代码和已渲染图层，可直接调整文案、配色、节奏与声音。合成使用单独的静帧和门扇姿态序列，修改 Blender 文件后需另行导出并替换对应图层。
在 Linux 中安装 Python 3.12、FFmpeg（含 libx264）、Noto Serif CJK、Noto Sans CJK、DejaVu Sans Mono 字体。
进入 04-Code 目录，依次运行以下命令。

python -m pip install -r requirements.txt
python captions.py
python encode.py
python soundtrack.py
sh mux.sh

默认字体路径在 draw.py 开头的 F 列表中。运行后得到 AI-Design-105s.mp4。
单独运行 python check.py 3.1 36.58 45.1 72.17 即可在 out 目录预览对应秒数的关键帧。
''')
with zipfile.ZipFile(out/'AI-Design-Project.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 z.write(src,src.name)
 for f in sorted(Path("out/stills").glob("*.jpg")):z.write(f,'01-Frames/'+f.name)
 z.write(sub,'02-Edit/AI-Design.srt')
 for f in ['music.wav','effects.wav']:z.write(f,'02-Edit/'+f)
 for f in ['Home.blend','Systems.blend']:z.write('out/'+f,'03-Blender/'+f)
 for f in ['draw.py','check.py','encode.py','soundtrack.py','captions.py','mux.sh']:
  code=Path(f).read_text().replace('../raw/scan.jpg','plates/scan.jpg').replace('../../output/AI-Design-105s.mp4','AI-Design-105s.mp4').replace("sys.path.insert(0,'../libs')",'')
  if f in ('check.py','captions.py'):code="import os\nos.makedirs('out',exist_ok=True)\n"+code
  z.writestr('04-Code/'+f,code)
 z.writestr('04-Code/requirements.txt','skia-python==144.1\nnumpy==2.3.5\nscipy==1.17.0\n')
 z.write('../raw/scan.jpg','04-Code/plates/scan.jpg')
 for f in Path('plates').glob('*.png'):
  if f.stem not in ['after','wall','window']:z.write(f,'04-Code/'+str(f))
print('Archive created')

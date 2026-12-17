import draw as d
from pathlib import Path
from base64 import b64encode
import os
from playwright.sync_api import sync_playwright
import fitz
OUTPUT=Path('../../output')
folder=Path('out/stills');folder.mkdir(exist_ok=True)
parts=[
('00:00','00:07','这么漂亮的厨房，哪里出了错？','冰箱门在第 1.87 秒撞停。门架上的瓶罐发出轻响，回弹声过后，音乐短暂让开。',[
(.2,'全景先交代户型，沿厨房方向快速推进。'),
(1.53,'切到冰箱近景，门往岛台方向打开。'),
(3.1,'门沿撞停，画面轻震，红点标出受阻位置。'),
(5.96,'转成透视线稿，门扇的运动轨迹一目了然。')]),
('00:07','00:19','效果图越来越便宜，钱花在哪儿？','每换一套材质，切换声就快一点。整片方案缩回一套房，低音落在片名上。',[
(7.53,'锁住机位、家具和房间的比例。'),
(10.29,'连续换六套配色，构图保持一致。'),
(13.97,'镜头拉远，一套房分裂成几十个版本。'),
(17.3,'四周收暗，所有方案汇回最初的问题。')]),
('00:19','00:39','想要大客厅，还是想看见孩子？','“为什么？”前后抽掉节拍。玩具声先从客厅传来，视线穿过内窗时，琴音接上。',[
(24.18,'隔墙向右移动，客厅面积随之增加。'),
(27.15,'抽掉户型和数字，留下设计师的追问。'),
(36.58,'金线越过原本挡住视线的墙，连起两个人。'),
(37.85,'转到家长的视角，孩子刚好在窗框里。')]),
('00:39','00:58','每张图都对，合起来呢？','金属、气流、水滴、电流和亮灯声分别对应五层系统。叠合后，三次短促的撞击对应三处冲突。',[
(45.1,'构件沿竖向分离，保留每一层的走向。'),
(48.99,'五层同步合拢，冲突点接连亮起。'),
(50.28,'推近交叉处，看见风管穿入结构梁。'),
(52.17,'从下方看向灯具，再切到柜门与开关。')]),
('00:58','01:14','预算、工期和品质，谁来取舍？','六个节点用短促的点音出现。工期逼近时，滴答声变响，做出取舍后回到主旋律。',[
(60.86,'房子退到中央，业主和预算同时被点亮。'),
(65.83,'不同诉求越连越密，工期还在推进。'),
(68.15,'设计师介入，交叉的线开始收束。'),
(72.17,'暖光回到房间里，画面重心重新落在家庭。')]),
('01:14','01:33','谁会先被淘汰？','扫描声随三个动作起落。问号出现后先留白，再让低音落在“只会画图”四个字上。',[
(76.79,'承认 AI 也能参与理解需求、识别冲突。'),
(79.69,'成排的方案隐到暗处，留下一个问号。'),
(82.08,'“只会画图”放大，点明真正受到冲击的人。'),
(91.86,'绘图用时缩短，四项工作占据空出的时间。')]),
('01:33','01:45','谁为住进去以后的结果负责？','开头的旋律再响一次，门顺利打开。预期中的撞击声没有出现，远处传来两声积木轻响。',[
(93.43,'用同一机位重现开头撞停的那一刻。'),
(96.98,'尺寸调整后，门自由通过原来的碰撞点。'),
(99.56,'拉回整套住宅，冰箱、家长和孩子同时在场。'),
(103.66,'房间退入暗部，核心判断留到最后。')])]
def stamp(t):
 q=round(30*t);return f'{q//1800:02}:{q//30%60:02}:{q%30:02}'
def jpg(t):
 name=folder/(stamp(t).replace(':','-')+'.jpg')
 if not name.exists():d.scene(round(t*30)/30).save(str(name),d.s.kJPEG,96)
 return name
def uri(t):return 'data:image/jpeg;base64,'+b64encode(jpg(t).read_bytes()).decode()
text="""<!doctype html><html lang="zh"><meta charset="utf-8"><title>AI时代，我们装房还需要设计师吗？｜关键帧审看</title><style>
@page{size:1400px 1140px;margin:0}
*{box-sizing:border-box;print-color-adjust:exact;-webkit-print-color-adjust:exact}
body{margin:0;font-family:"Noto Sans CJK SC";color:#f2ede2;background:#070f17}
section{width:1400px;height:1140px;padding:43px 66px 0;break-after:page;position:relative;background:linear-gradient(127deg,#122230,#08121d 48%,#080e16)}
section:last-child{break-after:avoid}
header,footer,figcaption{display:flex;align-items:center;justify-content:space-between}
header{font-size:19px;letter-spacing:.5px;color:#bdcad0;height:31px}
header b{font-weight:500;color:#edc68a} em{font:20px "DejaVu Sans Mono";color:#e7bf82;}
h1{font:700 46px/1.4 "Noto Serif CJK SC";margin:16px 0 27px}
h1 span{font:30px "DejaVu Sans Mono";color:#eec583;display:inline-block;padding-right:26px;margin-right:24px;border-right:1px solid #b4925e;vertical-align:4px}
article{display:grid;grid-template-columns:1fr 1fr;gap:18px 28px}
figure{margin:0}
img{width:100%;display:block;box-shadow:0 0 0 1px #283642}
figcaption{justify-content:flex-start;height:58px;color:#e2e6e3;font-size:21px;line-height:1.5}
figcaption em{font-size:18px;margin-right:19px;color:#88d5c8;letter-spacing:.4px}
footer{position:absolute;bottom:29px;left:66px;right:66px;border-top:1px solid #34414c;padding-top:18px;color:#cbd4d7;justify-content:flex-start;font-size:20px;line-height:1.65;}
footer b{font-weight:500;color:#efc989;padding-right:25px;letter-spacing:3px;}
</style><body>"""
for i,(start,end,title,fx,panels) in enumerate(parts,1):
 text+=f'<section><header><span>AI时代，我们装房还需要设计师吗？　 <b>关键帧审看</b></span><em>{start} — {end}　 /　30 FPS</em></header><h1><span>0{i}</span>{title}</h1><article>'
 for t,note in panels:
  text+=f'<figure><img src="{uri(t)}"><figcaption><em>{stamp(t)}</em>{note}</figcaption></figure>'
 text+=f'</article><footer><b>声音</b>{fx}</footer></section>'
text+='</body></html>'
Path('out/boards.html').write_text(text)
with sync_playwright() as pl:
 browser=pl.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':1400,'height':1140})
 page.set_content(text);page.emulate_media(media='print');page.evaluate("document.fonts.ready")
 print(page.evaluate("""[...document.querySelectorAll("section")].map(x=>[Math.round(x.querySelector('footer').getBoundingClientRect().top-x.querySelector('article').getBoundingClientRect().bottom),x.querySelector('h1').offsetHeight])"""))
 page.pdf(path=str(OUTPUT/'AI-Design-Frames.pdf'),prefer_css_page_size=True,print_background=True)
 browser.close()
pdf=fitz.open(OUTPUT/'AI-Design-Frames.pdf');assert len(pdf)==7
for j,p in enumerate(pdf):
 assert len(p.get_images())>=4
 p.get_pixmap(matrix=fitz.Matrix(.76,.76)).save('out/ch'+str(j+1)+'.png')

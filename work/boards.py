from story import *
from pathlib import Path
from base64 import b64encode
import html,os
def img(k):
 return 'data:image/jpeg;base64,'+b64encode(Path('raw/'+k+'.jpg').read_bytes()).decode()
def im(k,s=''):return f'<img alt="{k}" src="{img(k)}" style="{s}">'
red='#ff7860';mint='#7cf7d4';gold='#ffce87';fog='#f4f5eb';navy='#08151f'
def txt(x,y,w,size,c=fog,a='middle',font='sans',wt=700):
 return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{a}" font-weight="{wt}" class="{font}">{w}</text>'
def path(d,c=fog,width=2,dash='',fill='none'):
 return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>'
def dot(x,y,c=red,r=22):
 return f'<circle cx="{x}" cy="{y}" r="{r*2.3}" fill="{c}" opacity=".14"/><circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" fill="none" stroke-width="3"/><circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
def tag(x,y,w,c=mint,size=32):
 width=sum(1 if ord(i)>128 else .61 for i in w)*size+42
 return f'<rect x="{x-width/2}" y="{y-size-8}" width="{width}" height="{size+24}" rx="5" fill="{navy}" fill-opacity=".93"/>'+txt(x,y,w,size,c)
def time(x):return f'{x//60:02}:{x%60:02}'
def frame(i,key):
 v='';images=im(key);fx=''
 if i==1:
  v=dot(493,344)+path('M513 333L620 233H685',red,3)+tag(765,244,'撞上了',red,38)
  fx='background:linear-gradient(0deg,#000a,transparent 45%)'
  v+=txt(480,471,'这张 AI 效果图，你敢照着装吗？',41,fog,'middle','serif')
 if i==2:
  fx='background:linear-gradient(90deg,transparent 22%,#030c12ab 50%,#06141ede)'
  v=txt(487,202,'AI时代，',49,fog,'start','serif')+txt(487,277,'我们装房',59,fog,'start','serif')+txt(487,353,'还需要设计师吗？',55,gold,'start','serif')
 if i==3:v=tag(480,471,'你会选哪一种？',fog,36)
 if i==4:
  images+=im('hero','clip-path:inset(0 0 0 50%)')
  v=path('M480 0V540',fog,3)+tag(230,459,'A   浅木色',fog)+tag(728,459,'B   胡桃木',gold)
 if i==5:v=path('M510 226V321l-14 -19m14 19l14 -19',gold,5)+tag(683,360,'拉开试试',gold)
 if i==6:v=dot(338,212)+path('M348 233L420 356H510',red,3)+tag(605,367,'卡住了',red,37)
 if i==7:v=dot(411,159,gold,14)+path('M412 159L276 91H226',gold,3)+tag(161,100,'门轴',gold)
 if i==8:
  v=path('M411 159H316M396 352H316M327 159V352M317 166L337 152M317 359L337 345',mint,2)
  v+=txt(219,265,'净距 80 cm',32,mint)+txt(517,125,'门宽 86 cm',32,gold)
  v+=path('M487 352 A208 208 0 0 1 411 367',red,3,'6 5')+dot(487,352)+path('M509 360L598 415H647',red,3)+tag(740,431,'≈ 68°',red,50)
 if i==9:v=path('M698 303V346l-10 -14m10 14l10 -14',gold,4)+tag(797,252,'外移 25 cm',gold,33)+txt(460,214,'通过',35,mint)
 if i==10:v=path('M588 251V362l-15 -19m15 19l15 -19',gold,4)+tag(580,425,'往下看',gold,32)
 if i==11:
  for x,k,col in [(145,'供电',gold),(342,'冷水','#7fdcff'),(543,'热水','#ff9a7b'),(743,'排水','#e1e8f6')]:v+=tag(x,490,k,col,30)
 if i==12:v=dot(536,282)+path('M530 262L469 194H416',red,3)+tag(331,203,'排水口',red,35)+txt(479,491,'移动后的岛台边线',31,gold)
 if i==13:v=dot(480,258,red,27)+path('M508 245L629 148H678',red,3)+tag(768,160,'柜子外面',red,37)
 if i==14:v=path('M504 239L610 135H676',gold,3)+tag(763,144,'已铺砖',gold,36)
 if i==15:
  images=im('newdoors','object-fit:cover;width:49.8%;object-position:50% center')+im('short','object-fit:cover;width:49.8%;left:50.2%;object-position:50% center')
  v=tag(232,467,'A   换冰箱',gold,37)+tag(722,467,'B   缩岛台',mint,37)
 if i==16:v=path('M341 241L212 153H166',mint,3)+tag(160,127,'留冰箱',mint,36)
 if i==17:v=path('M319 412L205 446H156',gold,3)+tag(166,457,'−60 cm',gold,40)+path('M553 279L708 138H759',mint,3)+tag(804,149,'水槽不动',mint,31)
 if i==18:v=dot(527,272,mint,21)+path('M546 253L674 152H726',mint,3)+tag(773,163,'柜内',mint,34)
 if i==19:v=tag(476,465,'试配色，先用 AI',gold,36)
 if i==20:v=tag(479,467,'做定制、动水电，请人到现场',fog,33)
 if i==21:
  fx='background:linear-gradient(0deg,#040f1df2,transparent 66%)'
  v=txt(480,400,'哪儿容易卡？',43,fog,'middle','serif')+txt(480,472,'你打算怎么改？',57,gold,'middle','serif')
 return f'<div class="frame" role="button" tabindex="0" data-n="{i}" aria-label="查看第{i}镜">{images}<div style="{fx}"></div><svg width="100%" height="100%" viewBox="0 0 960 540">{v}</svg></div>'
def tiny(k,at,line):
 return f'<div><div class="small">{im(k)}</div><div class="at">{at} s</div><div class="tiny">{line}</div></div>'
def footer(n,txt):
 return f'<footer><span>{txt}</span><span class="mono">V.01　 /　 0{n} — 08</span></footer>'
def cover():
 return f'''<section class="page title">
 <div class="kicker"><span>分镜审阅稿　 /　 知识短片</span><span class="mono">01:45　 ·　 21 SHOTS　 ·　 16:9</span></div>
 <div class="lead">{im('scan')}<div class="shade"></div>
 <h1>AI时代，<br>我们装房<br><em>还需要设计师吗？</em></h1>
 <div class="sub">一扇开不全的冰箱门，<br>牵出岛台底下的水管和电线。</div></div>
 <div class="pitch"><strong>开场三秒</strong><b>这张 AI 效果图，你敢照着装吗？</b></div>
 <div class="three">{tiny("start","0.00","门已推开，直冲台沿。")}{tiny('test','0.47','门撞石台，音乐立刻停。')}{tiny('blocked','1.60','抽屉也卡住，留到正片解开。')}</div>
 <div class="key"><div><b>画面</b><p>沿用 Vibe 知识大赏的悬念节奏和 Opus 代码动画的几何演示。窗影、金属和木纹交代生活感，暗场只留下能解释问题的线。</p></div>
 <div><b>声音</b><p>以 120 BPM 为底，每两秒一个小节。两次停顿留给撞击和管口。开场的滑轨声只响一半，最后一镜把它放完。</p></div></div>
 {footer(1,"三维分镜示意　 /　 拟用旁白与同步字幕，静帧只示意重点字。")}
 </section>'''
def part(j):
 start=shots[3*j-1][0] if j else 0;end=shots[3*j+2][0]
 a,b=chapters[j]
 out=f'''<section class="page part" id="c{j}"><div class="kicker"><span>0{j+1}　/　07　　{a}</span><span class="mono">{time(start)} — {time(end)}</span></div>
 <div class="intro">{b}</div><div class="bar"><i style="left:{100*start/105}%;width:{100*(end-start)/105}%"></i></div>'''
 for k in range(3*j,3*j+3):
  e,t,key,v,m,z=shots[k];n=k+1
  out+=f'''<article id="s{n}"><div class="strip"><strong class="mono">{n:02d}</strong><b>{t}</b><span class="mono">{time(start)} – {time(e)}　 /　 {e-start} s</span></div>
  <div class="row">{frame(n,key)}<div class="desc"><div class="voice">{v}</div>
  <div class="line"><label>画面</label><div>{m}</div></div><div class="line audio"><label>声音</label><div>{z}</div></div></div></div>
  <div class="review"><textarea placeholder="第 {n:02d} 镜的修改意见" rows="2" data-no="{n}"></textarea></div></article>'''
  start=e
 foot=['开场　 /　 先出现冲突，片名在第 3 秒进入。','连续性　 /　 第 06、21 镜用同一机位，方便对比抽屉行程。','模型演示　 /　 以 80 ÷ 86 的反正弦估算开角。初稿的 32° 按新几何改为约 68°。','管线示意　 /　 蓝为冷水，橙为热水，金为电路，白为排水。走向与层高仅供叙事。','情境设定　 /　 冰箱已购买，水电已预留，地砖已铺，橱柜尚未下单。','尺寸示例　 /　 岛台从 3.2 米缩至 2.6 米。实际要核对家电型号、开门净距及现场条件。','收尾　 /　 正片止于 01:45，不再追加片尾或关注引导。'][j]
 return out+footer(j+2,foot)+'</section>'
def generate():
 h=f'''<!DOCTYPE html><html lang="zh-CN"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · 分镜审阅稿</title><style>{Path('style.css').read_text()}</style><body>
 <nav><b>分镜审阅　/　V.01</b><select aria-label="跳转章节" onchange="jump(this.value)"><option value="cover">开场三秒</option>'''+''.join(f'<option value="c{j}">{j+1:02d}　{c[0]}</option>' for j,c in enumerate(chapters))+'''</select><button id="read">只读文案</button><button id="note">逐镜批注</button><button id="save" hidden>导出意见</button></nav>
 <main id="cover">'''+cover()+''.join(part(j) for j in range(7))+'''</main>
 <dialog><div class="viewer"></div><div class="dinfo"></div><div class="control"><button onclick="show(n-1)">上一镜</button><button onclick="show(n+1)">下一镜</button><button onclick="document.querySelector('dialog').close()">关闭</button></div></dialog>
 <script>'''+Path("js").read_text()+'''</script></body></html>'''
 Path('../output/Storyboard-105s.html').write_text(h)
if __name__=='__main__': generate()

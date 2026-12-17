f='draw.py'
s=open(f).read().replace('  if t<95.4:pic(\'d13\')','''  if t<95.4:
   rev=13*(1-E(93.51,94.34))
   swing('d',rev)''')
s=s.replace("""   if t<95.39:key='f13'
   else:key='d'+str(max(14,round(13+7*v))) if v>.071 else 'f13'
   pic(key,640,360,1280,a)""","""   if t<95.39:pic('f0',640,360,1280,a)
   else:swing('f',20*v)""")
s=s.replace('def opening():',"""def swing(prefix,idx):
 i=int(idx)
 def name(j):return ('d' if j>13 else prefix)+str(j)
 pic(name(i))
 if idx-i>.002:pic(name(i+1),640,360,1280,idx-i)
def opening():""").replace('p=min(13,round(13*(1-math.cos(movement*1.7))/1.1288))','p=min(13,13*(1-math.cos(movement*1.7))/1.1288)').replace("pic('d'+str(p))","swing('d',p)").replace('p=13-round(1.6*sin((t-1.89)*pi/.33))','p=13-1.6*sin((t-1.89)*pi/.33)')
s=s.replace('h=cut(93.86,95.68,.38)','h=cut(93.86,95.67,.31)').replace('a=E(93.92,95.34)','a=E(94.35,95.24)')
s=s.replace("w=1042-191*split+388*z","w=1042-191*split+388*z+32*focus*split")
s=s.replace("rect(x,y,ww/3-3,67,", "rect(x,y,max(0,ww/3-3),67,").replace('if not first:txt(\'AI 出图\',166,y+44,25,ink,E(87.15,87.65),3)',"""if not first:
    rect(80,y,178,67,'38AB90',E(87.06,87.83),3)
    txt('AI 出图',166,y+44,25,ink,E(87.15,87.65),3)""").replace('u=E(85.06,87.97)','u=E(84.98,87.64)').replace('[86.15,87.2,88.54,89.88]','[87.25,88.11,89.04,89.97]')
s=s.replace('if u<.84:', 'if u<.84:').replace('if first or u<.84:', 'if first or u<.966:').replace('1-E(87,87.32)','1-E(86.6,87.14)')
s=s.replace('245,246,602,417','225-39*q,251,580-28*q,409')
open(f,'w').write(s)
p='captions.py'
s=open(p).read()
for a,b in [(60.44,59.96),(60.5,60.02),(62.32,61.57),(62.39,61.62),(64.02,63.13),(64.08,63.2),(65.95,64.81),(66,64.88),(67.73,66.47),(67.79,66.53),(70,68.98),(70.05,69.04),(71.52,70.81),(71.56,70.87)]:
 s=s.replace('('+str(a)+',','('+str(b)+',').replace(','+str(a)+',',','+str(b)+',')
open(p,'w').write(s)
s=open('draw.py').read().replace('[60.5,60.5,62.22,63.94,65.65,66.83]','[60.02,60.02,61.62,63.2,64.88,66.48]').replace('[62.41,62.41,64.13,65.91,67.44,68.26]','[61.59,61.59,63.16,64.87,66.47,67.64]').replace('E(67.22,69.65)','E(66.9,69.5)').replace('E(60.42+.38*(j+i*2),61.33+.38*(j+i*2))','E(59.95+.36*(j+i*2),60.53+.36*(j+i*2))')
open('draw.py','w').write(s)

import subprocess, http.client, hashlib
from playwright.sync_api import sync_playwright
from pathlib import Path
ip=subprocess.check_output(['hostname','-I']).decode().split()[0]
base='http://'+ip+':3000'
def sha(buf):return hashlib.sha256(buf).hexdigest()
conn=http.client.HTTPConnection(ip,3000)
for f in ('/','/01-core.zip','/02-scenes.zip','/03-motion.zip','/04-music.zip','/05-effects.zip','/AI-Design-Project.zip','/server.py','/../'):
 conn.request('GET',f);res=conn.getresponse();buf=res.read()
 if f=='/':assert b'01-core.zip' in buf
 elif f.endswith('.zip'):assert res.status==200 and sha(buf)==sha((Path('../../output')/f[1:]).read_bytes())
 else:assert res.status==404
 print(f,res.status,len(buf),flush=True)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 p=b.new_page(accept_downloads=True)
 p.goto('http://localhost:3000/')
 for dim in [(375,815),(1280,960)]:
  p.set_viewport_size(dict(zip(['width','height'],dim)))
  print(dim,p.evaluate('document.body.scrollWidth'),p.evaluate('document.body.scrollHeight'))
  p.screenshot(path='check'+str(dim[0])+'.png',full_page=True)
 for link in ['#all','#retry']:
  with p.expect_download(timeout=40000) as d:p.locator(link).click()
  target=d.value.path()
  assert sha(target.read_bytes())==sha(Path('../../output/AI-Design-Project.zip').read_bytes())
  print(link, d.value.suggested_filename,'sha256 matched',flush=True)
 b.close()

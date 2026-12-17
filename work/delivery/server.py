from pathlib import Path
import shutil, re, hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
here=Path(__file__).resolve().parent
out=here.parents[1]/'output'
keys=['AI-Design-Project','01-core','02-scenes','03-motion','04-music','05-effects']
paths={'/'+n+'.zip':out/(n+'.zip') for n in keys}
paths['/home.png']=here.parent/'film/plates/dusk.png'
paths['/AI-Design-105s.mp4']=out/'AI-Design-105s.mp4'
digest=hashlib.sha256(paths['/AI-Design-Project.zip'].read_bytes()).hexdigest()
class Handler(BaseHTTPRequestHandler):
 def do_HEAD(self):self.send_content(False)
 def do_GET(self):self.send_content(True)
 def send_content(self,body):
  name=urlsplit(self.path).path
  if name=='/':
   buf=(here/'index.html').read_bytes().replace(b'DIGEST_HERE',digest.encode()).replace(b'ZIP_SIZE_HERE',str(paths['/AI-Design-Project.zip'].stat().st_size).encode())
   self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(buf)))
   self.send_header('Cache-Control','private, no-store');self.send_header('Referrer-Policy','no-referrer')
   self.end_headers()
   if body:self.wfile.write(buf)
   return
  block=re.fullmatch('/chunk/([0-9]{1,3})',name)
  if block:name='/AI-Design-Project.zip'
  if name not in paths:return self.send_error(404)
  path=paths[name];size=path.stat().st_size;last=size-1
  start,end=0,last
  ask=self.headers.get('Range')
  req=re.fullmatch('bytes=([0-9]*)-([0-9]*)',ask or '')
  if block:
   start=int(block[1])*1048576;end=min(start+1048575,last)
  elif req:
   if req[1]:
    start=int(req[1]);end=min(int(req[2]) if req[2] else last,last)
   elif req[2]:start=max(0,size-int(req[2]))
  if start>end:return self.send_error(416)
  self.send_response(206 if req and not block else 200)
  if block:self.send_header('Content-Type','application/octet-stream')
  elif name.endswith(('.zip','.mp4')):
   self.send_header('Content-Type','video/mp4' if name.endswith('.mp4') else 'application/zip')
   self.send_header('Content-Disposition',f'attachment; filename="{path.name}"')
  else:self.send_header('Content-Type','image/png')
  if not block:self.send_header('Accept-Ranges','bytes')
  if req and not block:self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
  self.send_header('Cache-Control','private, no-store, no-transform')
  self.send_header('Content-Length',str(end-start+1))
  self.end_headers()
  if body:
   try:
    with path.open('rb') as fd:
     fd.seek(start)
     n=end-start+1
     while n>0:
      data=fd.read(min(n,131072))
      if not data:break
      self.wfile.write(data);n-=len(data)
   except (ConnectionResetError,BrokenPipeError):pass
ThreadingHTTPServer(('0.0.0.0',3000),Handler).serve_forever()

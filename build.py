# Arma la app lista para publicar.  Uso:  python3 build.py [carpeta_de_salida]
# Por defecto crea la carpeta "public" (la que usa Firebase). Para GitHub Pages: python3 build.py docs
import sys, os
OUT=(sys.argv[1] if len(sys.argv)>1 else 'public').rstrip('/')+'/'
os.makedirs(OUT,exist_ok=True)
s=open('src/crm-estudio.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)

# Los PDF se guardan en el dispositivo (IndexedDB) y las descargas son normales
shim='''<script>
/* Versión independiente: PDF en IndexedDB, datos en localStorage */
const abrirBD=()=>new Promise((ok,no)=>{const r=indexedDB.open('campus',1);r.onupgradeneeded=()=>r.result.createObjectStore('pdfs');r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});
const operar=async(modo,fn)=>{const bd=await abrirBD();return new Promise((ok,no)=>{const t=bd.transaction('pdfs',modo),r=fn(t.objectStore('pdfs'));t.oncomplete=()=>{bd.close();ok(r.result)};t.onerror=t.onabort=()=>{bd.close();no(t.error)}})};
const local_assets={
  async upload(f){const id=Date.now().toString(36)+Math.random().toString(36).slice(2);await operar('readwrite',a=>a.put(f,id));navigator.storage?.persist?.();return {id,url:'idb:'+id}},
  async delete(id){await operar('readwrite',a=>a.delete(id))}
};
const local_downloads={async save({filename,data}){const u=URL.createObjectURL(data instanceof Blob?data:new Blob([data])),a=document.createElement('a');a.href=u;a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),10000)}};
window.PWA=true;window.claude={use:async n=>n==='assets'?local_assets:n==='downloads'?local_downloads:null};
async function bytesDe(p){const b=await operar('readonly',a=>a.get(p.assetId));if(!b)throw new Error('sin archivo');return b.arrayBuffer()}
</script>
<script>
const $=(s,r=document)=>'''
rep("<script>\nconst $=(s,r=document)=>",shim)
rep("await (await fetch(p.url)).arrayBuffer()","await bytesDe(p)",2)
rep('En esta vista no hay almacenamiento en la nube: los datos quedan en este navegador y los PDF solo duran mientras la página esté abierta.','Tus datos y PDF se guardan solo en este dispositivo.<span class="largo"> No borres los datos del navegador o los perderás.</span>')
rep('<span class="small muted">Los apuntes y la traducción con Claude aparecen al abrir la página publicada con tu cuenta.</span>','')
rep('<p class="muted small" style="margin:0">Para crearlas','<p>',0) if False else None

head,body=s.split('<div class="app">',1)
doc='<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+head+'<style>body{margin:0}[hidden]{display:none!important}.app{min-height:100vh}</style>\n</head>\n<body>\n<div class="app">'+body+'\n</body>\n</html>\n'
open(OUT+'index.html','w').write(doc)

# ---------- versión instalable y sin internet ----------
import os, shutil, json
from PIL import Image, ImageDraw
P=OUT
for d in ('lib','fonts','icons'): os.makedirs(P+d,exist_ok=True)
nm='node_modules/'
for src,dst in [('pdfjs-dist/build/pdf.min.js','pdf.min.js'),('pdfjs-dist/build/pdf.worker.min.js','pdf.worker.min.js'),('pdf-lib/dist/pdf-lib.min.js','pdf-lib.min.js'),('sql.js/dist/sql-asm.js','sql-asm.js')]:
    shutil.copy(nm+src,P+'lib/'+dst)
fb=nm+'@fontsource-variable/bricolage-grotesque/files/'; ff=nm+'@fontsource/figtree/files/'
css=''
for sub,rng in [('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215'),('latin-ext','U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113')]:
    n=f'bricolage-{sub}.woff2'; shutil.copy(fb+f'bricolage-grotesque-{sub}-wght-normal.woff2',P+'fonts/'+n)
    css+=f"@font-face{{font-family:'Bricolage Grotesque';font-weight:200 800;font-display:swap;src:url({n}) format('woff2');unicode-range:{rng}}}\n"
for w in (400,500,600,700):
    n=f'figtree-{w}.woff2'; shutil.copy(ff+f'figtree-latin-{w}-normal.woff2',P+'fonts/'+n)
    css+=f"@font-face{{font-family:'Figtree';font-weight:{w};font-display:swap;src:url({n}) format('woff2')}}\n"
open(P+'fonts/fonts.css','w').write(css)

h=open(P+'index.html').read()
def r2(a,b,n=1):
    global h
    assert h.count(a)==n,(a,h.count(a)); h=h.replace(a,b)
r2('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Figtree:wght@400;500;600;700&display=swap','fonts/fonts.css')
r2('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js','lib/pdf.min.js')
r2('https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js','lib/pdf-lib.min.js')
r2('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js','lib/pdf.worker.min.js')
r2('https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.10.3/sql-asm.js','lib/sql-asm.js')
r2('<meta name="claude:viewport-fit-sides" content="cover">','<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="theme-color" content="#0b1220">\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icons/icon-192.png">\n<link rel="apple-touch-icon" href="icons/icon-192.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Mi campus">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">')
r2('</body>',"<script>if('serviceWorker' in navigator&&location.protocol!=='file:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>\n</body>")
open(P+'index.html','w').write(h)

def icono(n,seguro):
    S=n*4; im=Image.new('RGB',(S,S),'#0b1220'); d=ImageDraw.Draw(im)
    pad=S*(0.22 if seguro else 0.14); w=S-2*pad
    cols=['#3ee6c4','#ffc857','#ff7d66']; alt=[.5,.8,.64]
    bw=w/3.6
    for i,c in enumerate(cols):
        x=pad+i*(bw*1.3); hh=w*alt[i]; y=S-pad-hh
        d.rounded_rectangle([x,y,x+bw,S-pad],radius=bw*.28,fill=c)
    return im.resize((n,n),Image.LANCZOS)
for n,seg,name in [(192,False,'icon-192'),(512,False,'icon-512'),(512,True,'icon-maskable-512')]:
    icono(n,seg).save(P+f'icons/{name}.png')
json.dump({"name":"Mi campus de estudio","short_name":"Mi campus","description":"Clases, tareas, PDF, pomodoro y programación. Funciona sin internet.","lang":"es","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#0b1220","theme_color":"#0b1220","icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(P+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)

import hashlib
arch=['./','index.html','manifest.webmanifest']+[f'{d}/{f}' for d in ('lib','fonts','icons') for f in sorted(os.listdir(P+d))]
ver=hashlib.md5(b''.join(open(P+f,'rb').read() for f in arch if f!='./')).hexdigest()[:10]
open(P+'sw.js','w').write(open('src/sw.template.js').read().replace('__VER__',ver).replace('__ARCH__',json.dumps(arch)))
print('sw',ver,len(arch),'archivos')

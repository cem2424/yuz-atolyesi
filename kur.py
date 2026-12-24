"""Claude'daki Yuz Atolyesi dosyalarindan herkese acik siteyi kurar.  python kur.py <dosya klasoru> [simge resmi]"""
import sys,os,re,hashlib,json,shutil
S=sys.argv[1];O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'docs');os.makedirs(O,exist_ok=True)
s=open(os.path.join(S,'index.html'),encoding='utf8',newline='').read()
if len(sys.argv)>2:
    from PIL import Image
    a=Image.open(sys.argv[2]).convert('RGB');w,h=a.size;k=min(w,h);a=a.crop(((w-k)//2,(h-k)//2,(w+k)//2,(h+k)//2))
    for n in(180,192,512):a.resize((n,n),3).save(os.path.join(O,f'simge-{n}.png'))
    a.resize((600,600),3).save(os.path.join(O,'onizleme.jpg'),quality=86)
for f in os.listdir(O):
    if f.endswith('.js') or f=='giris-son.jpg':os.remove(os.path.join(O,f))
H={}
for f in os.listdir(S):
    if f=='index.html':continue
    shutil.copy(os.path.join(S,f),O);H[f]=hashlib.sha256(open(os.path.join(S,f),'rb').read()).hexdigest()[:8]
G=hashlib.sha256(''.join(H[f] for f in sorted(H) if re.match(r'giris-\d',f)).encode()).hexdigest()[:8]
used=[]
for f,h in H.items():
    if re.match(r'giris-\d\.js',f):used.append(f'{f}?v={G}');continue
    n=len(re.findall(r'''(?<=["'`])'''+re.escape(f)+r'''(?=["'`])''',s))
    if not n:os.remove(os.path.join(O,f));print('kullanilmiyor, konmadi:',f);continue
    s=re.sub(r'''(?<=["'`])'''+re.escape(f)+r'''(?=["'`])''',f'{f}?v={h}',s);used.append(f'{f}?v={h}')
if 'giris-${k}.js' in s:s=s.replace('giris-${k}.js','giris-${k}.js?v='+G)
s=re.sub(r'<meta name="claude:[^>]*>\n?','',s)
SHIM='''<script>
/* Bu sitede her sey ziyaretcinin kendi cihazinda kalir: saklanan filtreler tarayicida, fotograflar hicbir yere gitmez. */
{const K='yuz-atolyesi-filtreler',oku=()=>{try{return JSON.parse(localStorage.getItem(K))||{}}catch{return{}}};let dinle=null;
const haber=()=>dinle&&dinle({docs:Object.entries(oku()).map(([id,d])=>({id,data:()=>d}))}),yaz=o=>{localStorage.setItem(K,JSON.stringify(o));haber()};
const db={collection:()=>({doc:id=>({set:async d=>{const o=oku();o[id]=d;yaz(o)},delete:async()=>{const o=oku();delete o[id];yaz(o)}}),onSnapshot:f=>{dinle=f;haber();return()=>{dinle=null}}})};
const downloads={save:async({filename,data})=>{const f=new File([data],filename,{type:data.type||'image/jpeg'});
  if(matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});return}catch(e){if(e.name=='AbortError')throw{code:'declined'}}}
  const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000)}};
window.claude={use:async n=>({db,downloads,user:{id:async()=>'ben'}})[n]||null}}
if('serviceWorker'in navigator&&location.protocol=='https:')addEventListener('load',()=>{navigator.serviceWorker.register('sw.js').catch(()=>{});navigator.serviceWorker.onmessage=e=>{if(e.data=='saklandi')window.SAKLANDI=1};const sakla=()=>setTimeout(()=>navigator.serviceWorker.ready.then(r=>r.active&&r.active.postMessage('sakla')),4000);addEventListener('girisacildi',sakla,{once:true});
/* Yeni surum: uygulamaya donunce bakilir; kendi fotografi acik degilse ve ekrana dokunulmadiysa sayfa kendini yeniler. */
let foto=0,dok=0,eski=!!navigator.serviceWorker.controller,yeni=0;const f=e=>{if(e.target&&e.target.type=='file')foto=1},yenile=()=>{if(yeni&&!foto&&!document.hidden)setTimeout(()=>{if(!foto&&!document.hidden&&Date.now()-dok>1400)location.reload()},1500)};
for(const t of['click','change'])document.addEventListener(t,f,true);for(const t of['drop','paste'])document.addEventListener(t,()=>{foto=1},true);const d=document.getElementById('dev');d&&d.addEventListener('click',()=>{foto=1},true);document.addEventListener('pointerdown',()=>{dok=Date.now()},true);
navigator.serviceWorker.addEventListener('controllerchange',()=>{if(eski){yeni=1;yenile()}eski=true});
document.addEventListener('visibilitychange',()=>{if(!document.hidden){navigator.serviceWorker.ready.then(r=>r.update()).catch(()=>{});yenile()}})});
</script>
'''
U='https://cem2424.github.io/yuz-atolyesi/'
HEAD=f'''<meta name="description" content="Yüzünü düzenle, filtre ekle, kırp. Fotoğrafın telefonundan çıkmaz.">
<meta name="robots" content="noindex"><meta name="theme-color" content="#000000">
<meta property="og:title" content="Yüz Atölyesi"><meta property="og:description" content="Yüzünü düzenle, filtre ekle, kırp. Fotoğrafın telefonundan çıkmaz."><meta property="og:image" content="{U}onizleme.jpg"><meta property="og:url" content="{U}"><meta property="og:type" content="website">
<link rel="icon" href="simge-192.png"><link rel="apple-touch-icon" href="simge-180.png"><link rel="manifest" href="uygulama.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Yüz Atölyesi"><meta name="apple-mobile-web-app-status-bar-style" content="black">
'''
assert s.count('<title>Yüz Atölyesi</title>')==1
s=s.replace('<title>Yüz Atölyesi</title>','<title>Yüz Atölyesi</title>\n'+HEAD+SHIM).replace('<!doctype html><html>','<!doctype html><html lang="tr">',1)
i=s.index('</head><body>');j=s.index('<link rel="stylesheet"');k=s.index('\n',j)  # baslik bilgileri gercekten head icinde olsun
t=s.index('<title>');s=s[:i]+s[t:k]+'\n</head><body>'+s[i+13:t]+s[k:]
open(os.path.join(O,'index.html'),'w',encoding='utf8',newline='').write(s)
json.dump({'name':'Yüz Atölyesi','short_name':'Yüz Atölyesi','lang':'tr','start_url':'./','scope':'./','display':'standalone','orientation':'portrait','background_color':'#000000','theme_color':'#000000','icons':[{'src':f'simge-{n}.png','sizes':f'{n}x{n}','type':'image/png','purpose':'any'} for n in(192,512)]},open(os.path.join(O,'uygulama.webmanifest'),'w',encoding='utf8'),ensure_ascii=False)
L=['./','uygulama.webmanifest','simge-192.png']+used;V=hashlib.sha256((s+''.join(used)).encode()).hexdigest()[:10]
open(os.path.join(O,'sw.js'),'w',encoding='utf8').write(f'''// surum {V}
const C='yuz-atolyesi',L={json.dumps(L)};
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{{await clients.claim();const c=await caches.open(C),ok=new Set(L.map(u=>new URL(u,registration.scope).href));for(const r of await c.keys())if(new URL(r.url).origin==location.origin&&!ok.has(r.url))await c.delete(r);}})()));
self.addEventListener('message',e=>{{if(e.data=='sakla')e.waitUntil((async()=>{{const c=await caches.open(C);for(const u of L)if(!await c.match(u))await c.add(u).catch(()=>{{}});e.source&&e.source.postMessage('saklandi')}})())}});
self.addEventListener('fetch',e=>{{const r=e.request,u=new URL(r.url);if(r.method!='GET')return;
  if(r.mode=='navigate'){{e.respondWith(fetch(r,{{cache:'no-cache'}}).then(x=>{{if(x.ok){{const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put('./',y)))}}return x}}).catch(()=>caches.match('./')));return}}
  if(u.origin==location.origin&&u.search.startsWith('?v=')||/fonts\\.(googleapis|gstatic)\\.com/.test(u.host))e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{{if(x.ok){{const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r,y)))}}return x}})));
}});
''')
open(os.path.join(O,'.nojekyll'),'w').close()
print('kuruldu',V,sum(os.path.getsize(os.path.join(O,f)) for f in os.listdir(O))//1024,'KB',used)

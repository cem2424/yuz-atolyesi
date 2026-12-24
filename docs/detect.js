/* Yuz bulma: Human (MIT) + sayfayla gelen model dosyalari. Hicbir sey disari gonderilmez. */
(()=>{
 const real=window.fetch.bind(window),M=window.YUZ_MODELS;
 window.fetch=(u,o)=>{
  const s=String(u&&u.url||u),m=s.match(/yuzmodel\/(blazeface|facemesh|selfie)\.(json|bin)/);
  if(!m)return real(u,o);
  const d=M[m[1]+'.'+m[2]];
  if(m[2]=='json')return Promise.resolve(new Response(d,{headers:{'Content-Type':'application/json'}}));
  const b=atob(d),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);
  return Promise.resolve(new Response(a,{headers:{'Content-Type':'application/octet-stream'}}));
 };
 let h;
 const make=b=>new Human.Human({backend:b,modelBasePath:location.origin+'/yuzmodel/',cacheModels:false,cacheSensitivity:0,debug:false,async:false,warmup:'none',filter:{enabled:false},
  face:{enabled:true,detector:{modelPath:'blazeface.json',rotation:true,maxDetected:5,minConfidence:.25,return:false},mesh:{enabled:true,modelPath:'facemesh.json'},iris:{enabled:false},attention:{enabled:false},emotion:{enabled:false},description:{enabled:false},antispoof:{enabled:false},liveness:{enabled:false},gear:{enabled:false}},
  body:{enabled:false},hand:{enabled:false},object:{enabled:false},gesture:{enabled:false},segmentation:{enabled:false}});
 window.findFaces=async c=>{
  for(const b of ['webgl','cpu']){
   try{
    h=h&&h.b==b?h:Object.assign(make(b),{b});
    const r=await h.detect(c);
    if(r.error)throw r.error;
    return r.face.filter(f=>f.mesh&&f.mesh.length>=468).map(f=>f.mesh.map(p=>[p[0],p[1]]));
   }catch(e){console.warn('yuz',b,e);h=null}
  }
  return [];
 };
 // kisi maskesi: 0..255, tuval boyutunda; bulunamazsa null
 window.findPerson=async c=>{
  if(!h)h=Object.assign(make('webgl'),{b:'webgl'});
  const o=await h.segmentation(c,{segmentation:{enabled:true,modelPath:'selfie.json',mode:'alpha'}});if(!o)return null;
  const d=await o.data(),k=d.length/(c.width*c.height),a=new Uint8Array(c.width*c.height);for(let i=0;i<a.length;i++)a[i]=Math.max(0,Math.min(255,d[i*k+k-1]));
  o.dispose&&o.dispose();return a;
 };
})();

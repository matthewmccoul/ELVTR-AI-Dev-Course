// Usage: NODE_PATH=$(npm root -g) node render3d.js <model.glb|gltf|obj|fbx> <outdir> [size=512]
// Renders front/side/back/three-quarter + contact sheet with three.js in headless Chromium. Three.js is served from ./lib/node_modules (local, no CDN needed).
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [model, outdir, sz] = [process.argv[2], process.argv[3], +(process.argv[4]||512)];
const root = path.resolve(__dirname); const modelAbs = path.resolve(model); const mdir = path.dirname(modelAbs); const base = encodeURIComponent(path.basename(modelAbs)); const ext = path.extname(modelAbs).slice(1).toLowerCase(); fs.mkdirSync(outdir,{recursive:true});
const html = `<!doctype html><body style="margin:0"><script type="importmap">{"imports":{"three":"/lib/node_modules/three/build/three.module.js","three/addons/":"/lib/node_modules/three/examples/jsm/"}}</script>
<canvas id=c width=${sz} height=${sz}></canvas><script type=module>
import * as THREE from 'three'; import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'; import {OBJLoader} from 'three/addons/loaders/OBJLoader.js'; import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
const r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true}); r.setSize(${sz},${sz},false);
const s=new THREE.Scene(); s.background=new THREE.Color(0xd8dde6);
s.add(new THREE.HemisphereLight(0xffffff,0x555566,1.6)); const d=new THREE.DirectionalLight(0xffffff,2); d.position.set(3,5,4); s.add(d);
const ext='${ext}'; let obj; if(ext==='obj'){obj=await new OBJLoader().loadAsync('/m/${base}');} else if(ext==='fbx'){obj=await new FBXLoader().loadAsync('/m/${base}');} else {obj=(await new GLTFLoader().loadAsync('/m/${base}')).scene;} const g={scene:obj}; s.add(g.scene);
const box=new THREE.Box3().setFromObject(g.scene), ctr=box.getCenter(new THREE.Vector3()), size=box.getSize(new THREE.Vector3()), R=size.length();
const cam=new THREE.PerspectiveCamera(35,1,R/100,R*10);
window.shot=(az,el)=>{const a=az*Math.PI/180,e=el*Math.PI/180,D=R*1.3;cam.position.set(ctr.x+D*Math.sin(a)*Math.cos(e),ctr.y+D*Math.sin(e),ctr.z+D*Math.cos(a)*Math.cos(e));cam.lookAt(ctr);r.render(s,cam);return 1;};
window.info={size:size.toArray(),meshes:(()=>{let n=0,t=0;g.scene.traverse(o=>{if(o.isMesh){n++;t+=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3}});return {meshes:n,tris:t}})()};
window.ready=true;</script>`;
const srv = http.createServer((q,res)=>{ let u=q.url.split('?')[0];
  if(u==='/') {res.setHeader('content-type','text/html');return res.end(html);}
  const f = u.startsWith('/m/')?path.join(mdir,decodeURIComponent(u.slice(3))):path.join(root,u); if(!f.startsWith(root)&&!f.startsWith(mdir+path.sep)){res.statusCode=403;return res.end();}
  fs.readFile(f,(e,b)=>{ if(e){res.statusCode=404;return res.end();} res.setHeader('content-type',f.endsWith('.js')?'text/javascript':'application/octet-stream'); res.end(b);});
}).listen(0, async()=>{
  const b = await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p = await b.newPage({viewport:{width:sz,height:sz},deviceScaleFactor:1});
  p.on('console',m=>console.log('[page]',m.text())); p.on('pageerror',e=>console.log('[pageerror]',e.message));
  await p.goto('http://localhost:'+srv.address().port+'/'); await p.waitForFunction('window.ready',null,{timeout:60000});
  console.log('model info', JSON.stringify(await p.evaluate('window.info')));
  const views={front:[0,10],side:[90,10],back:[180,10],threequarter:[35,22]}; const files=[];
  for (const [n,[az,el]] of Object.entries(views)) { await p.evaluate(`window.shot(${az},${el})`); const f=path.join(outdir,n+'.png'); await p.locator('#c').screenshot({path:f}); files.push(f); }
  // turntable contact sheet: 8 azimuths
  const N=8, t=Math.floor(sz/2); const imgs=[]; for(let i=0;i<N;i++){await p.evaluate(`window.shot(${i*45},15)`); imgs.push((await p.locator('#c').screenshot()).toString('base64'));}
  await p.setViewportSize({width:t*4,height:t*2});
  await p.setContent(`<body style="margin:0;background:#222">${imgs.map((x,i)=>`<img src="data:image/png;base64,${x}" width=${t} height=${t} style="display:block;position:absolute;left:${(i%4)*t}px;top:${Math.floor(i/4)*t}px">`).join('')}`);
  await p.screenshot({path:path.join(outdir,'turntable_contact_sheet.png')}); console.log('wrote', files.concat('turntable_contact_sheet.png'));
  await b.close(); srv.close();
});

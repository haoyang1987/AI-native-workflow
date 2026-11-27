import http from 'node:http';
import {readdir, readFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {join,relative,extname,sep} from 'node:path';
const root=fileURLToPath(new URL('.',import.meta.url));
const types={'.html':'text/html; charset=utf-8','.js':'application/javascript','.mjs':'application/javascript',
  '.json':'application/json','.css':'text/css; charset=utf-8','.glb':'model/gltf-binary'};
const files=new Map([['/index.html',join(root,'index.html')],['/config.json',join(root,'config.json')]]);
for(const dir of ['src','vendor','assets/k2']){
  for(const file of await readdir(join(root,dir),{withFileTypes:true})){
    if(!file.isFile()||!types[extname(file.name)])continue;
    const full=join(root,dir,file.name);
    files.set('/'+relative(root,full).split(sep).join('/'),full);
  }
}
const server=http.createServer(async(req,res)=>{
  try {
    const path=(req.url||'/').split('?')[0],file=files.get(path==='/'?'/index.html':path);
    if(!file||!['GET','HEAD'].includes(req.method)){res.writeHead(404).end();return;}
    const data=await readFile(file);
    res.writeHead(200,{'Content-Type':types[extname(file)],'Content-Length':data.length,'Cache-Control':'no-cache'});
    res.end(req.method==='HEAD'?undefined:data);
  }catch{res.writeHead(500).end();}
});
server.listen(Number(process.env.PORT||4176),'127.0.0.1',()=>{
  console.log('裂巷救援 · http://127.0.0.1:'+server.address().port+'/');
});


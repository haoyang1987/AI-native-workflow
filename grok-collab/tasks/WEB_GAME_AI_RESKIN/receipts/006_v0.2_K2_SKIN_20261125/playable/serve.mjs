import http from 'node:http';
import { readFile } from 'node:fs/promises';

const root = new URL('./', import.meta.url);
const port = Number(process.env.PORT || 4176);
const server = http.createServer(async (req, res) => {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.writeHead(405, {Allow: 'GET, HEAD'}).end();
    return;
  }
  const pathname = (req.url || '/').split('?')[0];
  const index = pathname === '/' || pathname === '/index.html';
  if (!index && !/^\/assets\/k2\/[A-Za-z0-9_-]+\.glb$/.test(pathname)) {
    res.writeHead(404).end();
    return;
  }
  try {
    const data = await readFile(new URL(index ? 'index.html' : pathname.slice(1), root));
    res.writeHead(200, {
      'Content-Type': index ? 'text/html; charset=utf-8' : 'model/gltf-binary',
      'Content-Length': data.length, 'Cache-Control': 'no-store',
      'X-Content-Type-Options': 'nosniff'
    });
    res.end(req.method === 'HEAD' ? undefined : data);
  } catch (error) {
    res.writeHead(error.code === 'ENOENT' ? 404 : 500).end();
  }
});
server.on('error', error => { console.error(error.message); process.exitCode = 1; });
server.listen(port, '127.0.0.1', () => {
  console.log('本机试玩 http://127.0.0.1:' + server.address().port);
});

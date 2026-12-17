const http=require('http'),fs=require('fs'),path=require('path');const root=process.argv[2];
http.createServer((q,r)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html':'application/octet-stream'});r.end(d)})}).listen(8731,'127.0.0.1',()=>console.log('up'));

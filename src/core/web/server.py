from aiohttp import web
from core.engine.pkt import encodePkt

async def handle_info_refs(request: web.Request) -> web.Response:
    repo_name = request.match_info.get('repo')
    service = request.query.get('service')
    
    if service != 'git-upload-pack' and service != 'git-receive-pack':
        return web.Response(status=400, text="Only Smart HTTP protocol is supported!")
        
    headers = {
        "Content-Type": f"application/x-{service}-advertisement",
        "Cache-Control": "no-cache"
    }
    
    body = bytearray()
    body.extend(encodePkt(f"# service={service}\n".encode('utf-8')))
    body.extend(encodePkt(None))
    body.extend(encodePkt(None))
    
    print(f"[PurrGit] Request info/refs for repo '{repo_name}' handled!")
    return web.Response(body=bytes(body), headers=headers)
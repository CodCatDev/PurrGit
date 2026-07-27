from aiohttp import web

from core.web.server import handle_info_refs


def init_app():
    app = web.Application()
    app.router.add_get('/{repo:[a-zA-Z0-9_-]+.git}/info/refs', handle_info_refs)
    return app

def run():
    app = init_app()
    print("[PurrGit] GIT Server running on: http://127.0.0.1:8080/")
    web.run_app(app, host='127.0.0.1', port=8080)

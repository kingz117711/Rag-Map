"""Local source-reference catalog. No game/account services."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path,PurePosixPath
from urllib.parse import urlsplit,unquote
import threading,webbrowser,sys
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
    extensions_map={**SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript','.json':'application/json','.webp':'image/webp','.md':'text/plain; charset=utf-8'}
    def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT),**kw)
    def do_GET(self):
        name=unquote(urlsplit(self.path).path)
        if name=='/':self.path='/viewer/index.html';name=self.path
        parts=PurePosixPath(name).parts[1:]
        if any(p.startswith('.') for p in parts) or not parts or parts[0] not in ['viewer','catalog','briefs','regions','source-assets','packages','tasks','docs']:
            self.send_error(403);return
        super().do_GET()
    def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
    def do_HEAD(self):self.send_error(405)
class Server(ThreadingHTTPServer):allow_reuse_address=False
if __name__=='__main__':
    try:server=Server(('127.0.0.1',8780),Handler)
    except OSError as e:sys.exit('Port 8780 is already in use; close the old catalog and retry. '+str(e))
    print('Asset catalog: http://127.0.0.1:8780/ — keep this window open',flush=True)
    if '--open' in sys.argv:threading.Timer(.6,lambda:webbrowser.open('http://127.0.0.1:8780/')).start()
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()

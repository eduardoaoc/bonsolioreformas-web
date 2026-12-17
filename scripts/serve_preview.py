#!/usr/bin/env python3
"""Local static preview with actual 301/404 behavior matching the content registry.
Not a production application server. Use your hosting provider's equivalents.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path
from urllib.parse import urlsplit
import argparse
from build_seo import ROOT, SeoManager

class PreviewHandler(SimpleHTTPRequestHandler):
    redirects={}

    def send_head(self):
        path=urlsplit(self.path).path
        if path in self.redirects:
            self.send_response(301);self.send_header('Location',self.redirects[path]);self.end_headers();return None
        # No directory listings or blanket SPA response; unknown URLs return 404.
        local=Path(self.translate_path(path))
        if local.is_dir() and not (local/'index.html').is_file():
            self.send_error(404);return None
        return super().send_head()

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('directory',type=Path);p.add_argument('--port',type=int,default=8000);args=p.parse_args()
    manager=SeoManager();PreviewHandler.redirects={r['source']:r['destination'] for r in manager.redirects}
    ThreadingHTTPServer(('127.0.0.1',args.port),partial(PreviewHandler,directory=str(args.directory))).serve_forever()

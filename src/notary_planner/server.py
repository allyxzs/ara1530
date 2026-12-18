import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo_data
from .web import PAGE
class Handler(BaseHTTPRequestHandler):
    def _json(self,code,obj):
        body=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(code)
        self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path=="/api/health": self._json(200,{"ok":True,"agente":"ara1530","porta":15300})
        elif self.path=="/api/demo": self._json(200,analyze(demo_data()))
        elif self.path in ("/","/index.html"):
            body=PAGE.encode(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
        else: self._json(404,{"error":"not found"})
    def do_POST(self):
        if self.path!="/api/plan": self._json(404,{"error":"not found"}); return
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self._json(200,analyze(data))
        except Exception as e: self._json(400,{"error":str(e)})
    def log_message(self,*args): pass
def serve():
    print("ARA 1530 Notary Document Planner at http://127.0.0.1:15300")
    HTTPServer(("127.0.0.1",15300),Handler).serve_forever()

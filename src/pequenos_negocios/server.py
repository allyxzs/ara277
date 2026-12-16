
import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .core import analisar,demo
from .web import PAGINA
def criar_servidor(porta=2770):
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def _envia(self,codigo,corpo,tipo="application/json; charset=utf-8"):
            dados=corpo.encode() if isinstance(corpo,str) else corpo
            self.send_response(codigo);self.send_header("Content-Type",tipo)
            self.send_header("Content-Length",str(len(dados)));self.end_headers();self.wfile.write(dados)
        def do_GET(self):
            if self.path=="/api/health": self._envia(200,json.dumps({"ok":True,"agente":"ara277","porta":2770}))
            elif self.path=="/api/demo": self._envia(200,json.dumps(demo(),ensure_ascii=False))
            elif self.path in ("/","/index.html"): self._envia(200,PAGINA,"text/html; charset=utf-8")
            else: self._envia(404,json.dumps({"erro":"rota não encontrada"},ensure_ascii=False))
        def do_POST(self):
            if self.path!="/api/parcerias":
                self._envia(404,json.dumps({"erro":"rota não encontrada"},ensure_ascii=False));return
            try:
                corpo=self.rfile.read(int(self.headers.get("Content-Length",0)))
                self._envia(200,json.dumps(analisar(json.loads(corpo or b"{}")),ensure_ascii=False))
            except Exception as e: self._envia(400,json.dumps({"erro":str(e)},ensure_ascii=False))
    return ThreadingHTTPServer(("127.0.0.1",porta),H)
def serve(porta=2770):
    srv=criar_servidor(porta);print(f"ARA 277 em http://127.0.0.1:{porta} (Ctrl+C para sair)")
    try: srv.serve_forever()
    except KeyboardInterrupt: pass

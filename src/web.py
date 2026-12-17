"""Servidor local da interface de revisão: python -m src.web"""
from __future__ import annotations

import argparse
import json
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .llm import LLM, ROOT, LLMError
from .parser import ParseError, parse
from .pipeline import MODES, run

MAX_BODY = 200_000


class Handler(SimpleHTTPRequestHandler):
    model = "claude-opus-5-5"
    effort = "low"
    backend = "claude-cli"

    def _json(self, code: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/ping":
            return self._json(200, {"ok": True})
        return super().do_GET()

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        # exigir application/json impede que outra página dispare verificações por formulário
        if self.path != "/api/check" or self.headers.get("Content-Type") != "application/json":
            return self._json(404, {"error": "rota desconhecida"})
        if size > MAX_BODY:
            return self._json(413, {"error": "Script grande demais para esta demonstração."})
        try:
            req = json.loads(self.rfile.read(size))
            mode = req["mode"] if req.get("mode") in MODES else "few_shot"
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "colado.rpy"
                path.write_text(req["source"], encoding="utf-8")
                res = run(path, mode, LLM(self.model, self.effort, self.backend))
                self._json(200, res | {"names": parse(req["source"]).characters})
        except (ParseError, LLMError) as exc:
            self._json(400, {"error": str(exc)})
        except (KeyError, TypeError, json.JSONDecodeError):
            self._json(400, {"error": "pedido inválido"})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--model", default=Handler.model)
    ap.add_argument("--effort", default=Handler.effort)
    ap.add_argument("--backend", choices=["claude-cli", "api"], default=Handler.backend)
    a = ap.parse_args()
    Handler.model, Handler.effort, Handler.backend = a.model, a.effort, a.backend
    print(f"http://localhost:{a.port}/demo.html")
    ThreadingHTTPServer(("127.0.0.1", a.port), partial(Handler, directory=str(ROOT / "docs"))).serve_forever()


if __name__ == "__main__":
    main()

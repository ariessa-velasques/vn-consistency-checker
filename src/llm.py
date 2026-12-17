"""Acesso ao LLM com cache em disco e registro de tokens, custo e latência.

Backends:
- claude-cli: Claude Code em modo não interativo (usa o login da própria pessoa)
- api: SDK oficial da Anthropic (ANTHROPIC_API_KEY)
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "results" / "llm_cache"
# US$ por milhão de tokens (entrada, saída); tabela de 2026-11
PRICES = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.1, 0.5)}


class LLMError(RuntimeError):
    pass


@dataclass
class LLM:
    model: str = "claude-opus-5-5"
    effort: str = "low"
    backend: str = "claude-cli"
    rep: int = 1
    offline: bool = False
    calls: list[dict] = field(default_factory=list)

    def __call__(self, system: str, user: str) -> str:
        key = hashlib.sha256(json.dumps([self.model, self.effort, self.rep, system, user]).encode()).hexdigest()[:24]
        path = CACHE / self.model / f"{key}.json"
        if path.exists():
            rec = json.loads(path.read_text(encoding="utf-8"))
        elif self.offline:
            raise LLMError("resposta ausente do cache e execução em modo offline")
        else:
            t0 = time.perf_counter()
            rec = self._cli(system, user) if self.backend == "claude-cli" else self._api(system, user)
            rec.update(model=self.model, effort=self.effort, backend=self.backend, rep=self.rep,
                       latency_s=round(time.perf_counter() - t0, 2),
                       date=datetime.now(timezone.utc).isoformat(timespec="seconds"))
            pin, pout = PRICES.get(self.model, (0, 0))
            rec["cost_usd"] = (rec["input_tokens"] * pin + rec["output_tokens"] * pout) / 1e6
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        self.calls.append({k: v for k, v in rec.items() if k != "text"})
        return rec["text"]

    def _cli(self, system: str, user: str) -> dict:
        exe = shutil.which("claude")
        if not exe:
            raise LLMError("Claude Code não encontrado; instale-o ou use --backend api")
        cmd = [exe, "-p", "--model", self.model, "--effort", self.effort, "--output-format", "json",
               "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence",
               "--system-prompt", system]
        proc = subprocess.run(cmd, input=user, capture_output=True, text=True, encoding="utf-8",
                              cwd=tempfile.gettempdir(), timeout=600)
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError:
            raise LLMError((proc.stderr or proc.stdout or "sem saída")[:500]) from None
        if data.get("is_error"):
            raise LLMError(data.get("result", "erro desconhecido"))
        u = data["usage"]
        return {"text": data["result"], "output_tokens": u["output_tokens"],
                "input_tokens": u["input_tokens"] + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0),
                "cli_cost_usd": data.get("total_cost_usd"), "models_used": sorted(data.get("modelUsage", {}))}

    def _api(self, system: str, user: str) -> dict:
        import anthropic
        from dotenv import load_dotenv

        load_dotenv(ROOT / ".env")
        if not os.environ.get("ANTHROPIC_API_KEY"):
            os.environ.pop("ANTHROPIC_API_KEY", None)
        r = anthropic.Anthropic().messages.create(
            model=self.model, max_tokens=16000, system=system,
            output_config={"effort": self.effort}, messages=[{"role": "user", "content": user}])
        if r.stop_reason != "end_turn":
            raise LLMError(f"resposta interrompida: {r.stop_reason}")
        return {"text": "".join(b.text for b in r.content if b.type == "text"),
                "input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens,
                "models_used": [r.model]}


def parse_json(text: str) -> dict:
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b < 0:
        raise ValueError("a resposta não contém um objeto JSON")
    return json.loads(text[a : b + 1])

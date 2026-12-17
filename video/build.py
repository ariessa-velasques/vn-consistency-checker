"""Gera docs/video.mp4, as legendas e o pôster: python video/build.py

Narração: voz pt-BR "Microsoft Daniel" do Windows (local). Imagens: video.html
fotografado quadro a quadro no Chrome com Playwright. Montagem: ffmpeg.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TMP, DOCS, FPS = ROOT / ".cache" / "video", ROOT / "docs", 20
TEMPO = 1.12
CENAS = [
    "Você escreveu quarenta cenas. Em uma delas, um personagem que morreu volta para o jantar. Você notaria?",
    "Em uma história com escolhas, cada decisão abre novos caminhos, e quem escreve acaba relendo tudo à mão. Ferramentas que só olham a estrutura não entendem que cobrir o rosto de alguém significa que essa pessoa morreu.",
    "Este projeto testa se um modelo de linguagem percebe isso. Ele lê cada cena e anota quem está presente, quem morreu e quem viajou. Depois, um algoritmo percorre os caminhos e procura contradições.",
    "Aqui, Valter morre no mirante e, logo depois, arrasta um banco na capela. O cartão mostra o caminho e os dois trechos do roteiro. Quem escreve decide: corrige, ou marca que foi proposital.",
    "O teste usou dezoito roteiros com trinta e dois erros. Só a estrutura revelou onze. O grafo com o modelo chegou a vinte e oito. A surpresa foi o modelo lendo o roteiro inteiro de uma vez: achou os trinta e dois, e custou bem menos.",
    "Separar a história em cenas tirou do modelo o contexto que ele precisava. Agora falta levar a ferramenta ao editor do TCC, testar um modelo local e, principalmente, avaliar roteiros escritos por pessoas.",
]


def sh(*cmd) -> str:
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def stamp(t: float) -> str:
    return f"{int(t // 60):02d}:{t % 60:06.3f}"


def main() -> None:
    TMP.mkdir(parents=True, exist_ok=True)
    durs = []
    for i, texto in enumerate(CENAS, 1):
        (TMP / f"n{i}.txt").write_text(texto, encoding="utf-8")
        sh("powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ROOT / "video" / "voz.ps1",
           "-Texto", TMP / f"n{i}.txt", "-Saida", TMP / f"n{i}.wav")
        # corta o silêncio das pontas, acelera um pouco e deixa uma pausa entre cenas
        trim = "silenceremove=start_periods=1:start_threshold=-50dB"
        sh("ffmpeg", "-v", "error", "-y", "-i", TMP / f"n{i}.wav", "-af",
           f"{trim},areverse,{trim},areverse,atempo={TEMPO},adelay=350,apad=pad_dur=0.6,aresample=48000", "-ac", "1", TMP / f"c{i}.wav")
        durs.append(float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", TMP / f"c{i}.wav")))
    print("duração:", round(sum(durs), 1), "s", [round(d, 1) for d in durs])
    if "--audio" in sys.argv:
        return

    index = (ROOT / "src" / "site" / "index.html").read_text(encoding="utf-8")
    s = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    tp = [s[k]["overall"]["Todas"]["tp"] for k in ("structural", "few_shot@claude-opus-5-5", "direct@claude-opus-5-5")]
    page = (ROOT / "video" / "video.html").read_text(encoding="utf-8")
    page = page.replace("{{scene}}", re.search(r'<svg class="scene".*?</svg>', index, re.S)[0])
    page = page.replace("{{tp}}", ",".join(map(str, tp))).replace("{{demo}}", "demo_full.png")
    (TMP / "video.html").write_text(page, encoding="utf-8")

    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        g = b.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=2.5)
        g.goto((DOCS / "demo.html").as_uri())
        g.wait_for_timeout(1000)
        g.screenshot(path=TMP / "demo_full.png", full_page=True)
        g = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        g.goto((TMP / "video.html").as_uri())
        g.wait_for_timeout(1000)
        if "--amostra" in sys.argv:
            for i, d in enumerate(durs, 1):
                for j, f in enumerate((0.5, 0.95)):
                    g.evaluate("([n,t,d])=>seek(n,t,d)", [i, d * f, d])
                    g.screenshot(path=TMP / f"a{i}{j}.jpg", type="jpeg", scale="css")
            b.close()
            return
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", str(TMP / "mudo.mp4")], stdin=subprocess.PIPE)
        for i, d in enumerate(durs, 1):
            for f in range(round(d * FPS)):
                g.evaluate("([n,t,d])=>seek(n,t,d)", [i, f / FPS, d])
                enc.stdin.write(g.screenshot(type="jpeg", quality=92))
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg falhou")
        g.evaluate("seek(1,9,9)")
        g.screenshot(path=DOCS / "poster.jpg", type="jpeg", quality=85, scale="css")
        b.close()

    (TMP / "lista.txt").write_text("".join(f"file 'c{i}.wav'\n" for i in range(1, len(CENAS) + 1)), encoding="utf-8")
    sh("ffmpeg", "-v", "error", "-y", "-i", TMP / "mudo.mp4", "-f", "concat", "-safe", "0", "-i", TMP / "lista.txt",
       "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", DOCS / "video.mp4")

    vtt, t = ["WEBVTT", ""], 0.0
    for texto, d in zip(CENAS, durs):
        frases = re.split(r"(?<=[.?:])\s+", texto)
        fala, ini = d - 0.95, t + 0.35
        for fr in frases:
            fim = ini + fala * len(fr) / sum(map(len, frases))
            vtt += [f"{stamp(ini)} --> {stamp(fim)}", fr, ""]
            ini = fim
        t += d
    (DOCS / "video.vtt").write_text("\n".join(vtt), encoding="utf-8")
    print("docs/video.mp4 pronto")


if __name__ == "__main__":
    main()

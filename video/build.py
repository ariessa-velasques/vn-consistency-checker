"""Gera docs/video.mp4, as legendas e o pôster: python video/build.py

Vozes: "Microsoft Maria" (Mio, Lia e narração) e "Microsoft Daniel" (Marco), do
Windows, sem enviar texto a nenhum serviço. Imagens: video.html com os desenhos de
docs/arte, fotografado quadro a quadro no Chrome com Playwright. Montagem: ffmpeg.

--audio gera só as vozes; --amostra salva dois quadros por fala em .cache/video.
"""
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TMP, DOCS, FPS = ROOT / ".cache" / "video", ROOT / "docs", 20
TEMPO = {"Microsoft Maria": 1.1, "Microsoft Daniel": 1.1}


def fala(quem, texto, fundo, atores, sobre=""):
    return {"quem": quem, "texto": texto, "fundo": fundo, "atores": atores, "sobre": sobre}


D = 1060  # posição da Mio quando há uma janela ao lado
FALAS = [
    fala("Mio", "O morto voltou para o jantar! Oi, eu sou a Mio, e reviso roteiros de visual novels.", "ponte_dia", [["mio_feliz", D]], "titulo"),
    fala("Mio", "Visual novel é um jogo em que você lê uma história e, às vezes, escolhe o que acontece.", "sala", [["mio_normal", 640]]),
    fala("Marco", "A ponte é o caminho mais curto. E aí, vamos por ela?", "ponte_tarde", [["lia_normal", 250], ["marco_feliz", 1030]], "escolha"),
    fala("", "Quem escolhe a ponte vê Marco cair no rio. Horas depois, cobrem o corpo com um lençol.", "ponte_tarde", [["lia_triste", 640]]),
    fala("Marco", "Oba, peixe! Alguém me passa o sal?", "jantar", [["lia_feliz", 330], ["marco_feliz", 950]]),
    fala("Mio", "Espera aí! Ele não tinha morrido? A mesma cena serve aos dois caminhos, e ninguém percebeu.", "jantar", [["mio_surpresa", 330], ["marco_fantasma", 950]]),
    fala("Mio", "Histórias grandes têm caminhos demais para reler à mão. E um programa comum não entende que o lençol significa morte.", "sala", [["mio_seria", D]], "mapa"),
    fala("Mio", "A ideia foi juntar uma IA, que lê cada cena e anota os fatos, com um mapa, que segue os caminhos e procura contradições.", "sala", [["mio_normal", D]], "passos"),
    fala("Mio", "Cada suspeita vira um aviso, com as frases e o caminho até o problema. Quem escreve decide se é erro ou se foi de propósito.", "sala", [], "demo"),
    fala("Mio", "O teste escondeu 32 erros em 18 histórias. Só o mapa achou 11. A IA com o mapa achou 28.", "sala", [["mio_normal", D]], "barras"),
    fala("Mio", "A surpresa: a mesma IA, lendo a história inteira de uma vez, achou todos. E custou bem menos.", "sala", [["mio_surpresa", D]], "barras2"),
    fala("Mio", "Só que essa IA também escreveu as histórias do teste. Falta revisar com pessoas e testar roteiros de verdade.", "sala", [["mio_seria", 640]]),
    fala("Mio", "Agora é a sua vez. Jogue a história de Marco no site e escolha o seu caminho!", "ponte_dia", [["mio_feliz", D]], "fim"),
]
# como a voz deve ler o que a tela mostra abreviado ou em outra língua
LEITURA = {"visual novels": "vísual nóvels", "Visual novel": "Vísual nóvel", " IA": " i á", "Mio": "Mío", "32": "trinta e dois", "18": "dezoito", "11": "onze", "28": "vinte e oito"}


def sh(*cmd) -> str:
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def stamp(t: float) -> str:
    return f"{int(t // 60):02d}:{t % 60:06.3f}"


def main() -> None:
    TMP.mkdir(parents=True, exist_ok=True)
    durs = []
    for i, f in enumerate(FALAS):
        texto, voz = f["texto"], "Microsoft Daniel" if f["quem"] == "Marco" else "Microsoft Maria"
        for a, b in LEITURA.items():
            texto = texto.replace(a, b)
        (TMP / f"n{i}.txt").write_text(texto, encoding="utf-8")
        sh("powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ROOT / "video" / "voz.ps1",
           "-Texto", TMP / f"n{i}.txt", "-Saida", TMP / f"n{i}.wav", "-Voz", voz)
        # corta o silêncio das pontas, acelera um pouco e deixa uma pausa entre as falas
        trim = "silenceremove=start_periods=1:start_threshold=-50dB"
        sh("ffmpeg", "-v", "error", "-y", "-i", TMP / f"n{i}.wav", "-af",
           f"{trim},areverse,{trim},areverse,atempo={TEMPO[voz]},loudnorm=I=-17:TP=-2,adelay=250,apad=pad_dur=0.55,aresample=48000", "-ac", "1", TMP / f"c{i}.wav")
        durs.append(float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", TMP / f"c{i}.wav")))
    print("duração:", round(sum(durs), 1), "s", [round(d, 1) for d in durs])
    if "--audio" in sys.argv:
        return

    s = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    tp = [s[k]["overall"]["Todas"]["tp"] for k in ("structural", "few_shot@claude-opus-5-5", "direct@claude-opus-5-5")]
    assert tp == [11, 28, 32], "a narração cita estes números"
    page = (ROOT / "video" / "video.html").read_text(encoding="utf-8")
    for k, v in {"base": DOCS.as_uri() + "/", "falas": json.dumps(FALAS, ensure_ascii=False), "tp": ",".join(map(str, tp)),
                 "demo": (TMP / "demo_full.png").as_uri()}.items():
        page = page.replace("{{" + k + "}}", v)
    (TMP / "video.html").write_text(page, encoding="utf-8")

    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        g = b.new_page(viewport={"width": 1180, "height": 900}, device_scale_factor=2)
        g.goto((DOCS / "demo.html").as_uri())
        g.wait_for_timeout(2500)
        g.screenshot(path=TMP / "demo_full.png", full_page=True)
        g = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        g.goto((TMP / "video.html").as_uri())
        g.evaluate("pronto")
        g.evaluate("seek(0,9,9,0)")
        g.wait_for_timeout(2500)
        seek = "([n,t,d,g])=>seek(n,t,d,g)"
        if "--amostra" in sys.argv:
            for i, d in enumerate(durs):
                for j, f in enumerate((0.5, 0.95)):
                    g.evaluate(seek, [i, d * f, d, i])
                    g.screenshot(path=TMP / f"a{i:02d}{j}.jpg", type="jpeg", scale="css")
            b.close()
            return
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", str(TMP / "mudo.mp4")], stdin=subprocess.PIPE)
        feitos, total = 0, 0.0
        for i, d in enumerate(durs):
            # conta quadros pelo tempo acumulado, para a imagem não se afastar da voz
            fim = round((total + d) * FPS)
            for q in range(feitos, fim):
                g.evaluate(seek, [i, q / FPS - total, d, q / FPS])
                enc.stdin.write(g.screenshot(type="jpeg", quality=92))
            feitos, total = fim, total + d
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg falhou")
        g.evaluate("seek(0,9,9,0)")
        g.screenshot(path=DOCS / "poster.jpg", type="jpeg", quality=85, scale="css")
        b.close()

    (TMP / "lista.txt").write_text("".join(f"file 'c{i}.wav'\n" for i in range(len(FALAS))), encoding="utf-8")
    sh("ffmpeg", "-v", "error", "-y", "-i", TMP / "mudo.mp4", "-f", "concat", "-safe", "0", "-i", TMP / "lista.txt",
       "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", DOCS / "video.mp4")

    vtt, t = ["WEBVTT", ""], 0.0
    for f, d in zip(FALAS, durs):
        vtt += [f"{stamp(t + 0.25)} --> {stamp(t + d - 0.3)}", (f"{f['quem']}: " if f["quem"] else "") + f["texto"], ""]
        t += d
    (DOCS / "video.vtt").write_text("\n".join(vtt), encoding="utf-8")
    print("docs/video.mp4 pronto")


if __name__ == "__main__":
    main()

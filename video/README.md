# Como o vídeo foi feito

| Etapa | Ferramenta |
|---|---|
| Roteiro, desenhos e código das cenas | Claude Code 2.1.x, `claude-opus-5-5` |
| Vozes | Microsoft Maria e Microsoft Daniel (pt-BR), sintetizador local do Windows 11 |
| Imagens | SVG escrito em código (`src/arte.py`) e HTML (`video.html`), fotografados quadro a quadro com Playwright e Chrome |
| Montagem | FFmpeg |

Nenhum gerador de imagem ou vídeo por IA foi usado, e as vozes não tiveram custo. Para refazer, no Windows: `python video/build.py`.

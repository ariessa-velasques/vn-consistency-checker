# Como o vídeo foi feito

| Etapa | Ferramenta |
|---|---|
| Roteiro da narração e código das cenas | Claude Code 2.1.x, `claude-opus-5-5` |
| Voz | Microsoft Daniel (pt-BR), sintetizador local do Windows 11 |
| Imagens | HTML e SVG (`video.html`), fotografados quadro a quadro com Playwright e Chrome |
| Montagem | FFmpeg |

Nenhum gerador de imagem ou vídeo por IA foi usado, e a voz não teve custo. Para refazer, no Windows: `python video/build.py`.

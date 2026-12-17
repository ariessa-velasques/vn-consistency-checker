# Como o vídeo foi feito

| Etapa | Ferramenta |
|---|---|
| Roteiro, desenhos e código das cenas | Claude Code 2.1.x, `claude-opus-5-5` |
| Vozes | [ElevenLabs](https://elevenlabs.io), modelo Eleven v4: "Hina – cute and friendly" (Mio e narração) e "Victor Pinho - Jovial and Energetic" (Marco). Arquivos em `vozes/` |
| Imagens | SVG escrito em código (`src/arte.py`) e HTML (`video.html`), fotografados quadro a quadro com Playwright e Chrome |
| Montagem | FFmpeg |

Nenhum gerador de imagem ou vídeo por IA foi usado. As vozes são sintéticas e saíram do plano gratuito do ElevenLabs. Para refazer: `python video/build.py`.

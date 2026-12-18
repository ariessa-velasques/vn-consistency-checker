# O morto voltou para o jantar

![Mio, a revisora de roteiros, apresenta o projeto](docs/poster.jpg)

**Visual novel** é um jogo em que se lê uma história com imagens e falas e, às vezes, se escolhe o que acontece. Cada escolha cria outro caminho, e fica fácil deixar passar uma contradição: alguém morre na ponte e, três cenas depois, pede o sal no jantar.

Este projeto é um verificador de consistência narrativa. Ele lê roteiros escritos no formato do Ren'Py (programa gratuito para criar visual novels) e aponta contradições: personagem morto que reaparece, viagem sem volta, objeto que nunca foi obtido, história que para no meio. A ferramenta só avisa; não reescreve.

**[Site, com uma mini visual novel jogável](https://ariessa-velasques.github.io/vn-consistency-checker/)** · **[Demonstração](https://ariessa-velasques.github.io/vn-consistency-checker/demo.html)** · **[Slides](https://ariessa-velasques.github.io/vn-consistency-checker/slides.pdf)**

Projeto de Ariessa para o Laboratório de Inteligência Artificial Aplicada 2026/2 (PPGES/Unipampa, Prof. Diego Kreutz).

## Resultado

18 roteiros, 32 erros inseridos, `claude-opus-5-5` com esforço `low`:

| Sistema | Precisão | Revocação | F1 | US$ por roteiro |
|---|---|---|---|---|
| Baseline estrutural | 1,00 | 0,34 | 0,51 | 0 |
| Grafo + LLM zero-shot | 0,93 | 0,84 | 0,89 | 0,141 |
| Grafo + LLM few-shot | 0,90 | 0,88 | 0,89 | 0,182 |
| LLM direto, roteiro inteiro | 1,00 | 1,00 | 1,00 | 0,021 |

“Baseline estrutural” olha só o mapa de cenas, sem IA. “Grafo + LLM” usa uma IA para ler cena por cena e o mapa para conferir os caminhos. “LLM direto” entrega a história inteira à IA. O F1 resume acertos e alarmes falsos em uma nota de 0 a 1.

A hipótese era que o grafo com extração cena por cena seria melhor. Não foi: dar a história inteira ao modelo funcionou melhor e custou menos.

**Ressalva importante:** o corpus foi escrito por IA, com o mesmo modelo avaliado, e ainda não teve revisão humana. As demais limitações estão no site.

### Teste com histórias de pessoas

Quatro visual novels brasileiras publicadas entre 2020 e 2022 (Entre Gerações, A Day Before, Salty Love e Sombra), com 8 erros escondidos pela autora, sem IA. O código foi fixado antes, na tag `congelado-teste-humano`.

| Sistema | Erros encontrados |
|---|---|
| Baseline estrutural | 0 de 8 |
| Grafo + LLM few-shot | 0 de 8 |
| LLM direto, roteiro inteiro | 3 de 8 (os mesmos em 3 rodadas) |

**Por que 5 escaparam.** Em 3, o modelo percebia a contradição, mas ela não cabia em E1–E10. Em 2, ele aceitava a fala da personagem como prova. Esforço maior e trechos menores não mudaram o resultado (3 de 8). Com o tipo "contradição de fato" e a regra "a fala não é prova", achou 6 de 8 nas 3 rodadas, e manteve 32 de 32 no corpus sintético, com mais avisos nos jogos originais (de 7 para cerca de 12). Essas regras foram escritas depois de ver os erros, por isso houve uma segunda rodada.

**Segunda rodada, com 8 erros inéditos, escritos pela autora sem IA, e regras congeladas antes.** Regras antigas: 1 de 8. Regras novas: 7 de 8 (nas repetições, 0 e 1 contra 8 e 8). Os avisos subiram de 8 para 17. Ressalva: antes de os erros serem escritos, a IA sugeriu exemplos de tipos (idade, horário, escolha esquecida) que combinam com as regras novas, e a nota pode estar otimista. As regras novas ainda são um experimento e não entraram na ferramenta. Os números estão em `results/teste_humano.json`.

O resultado do corpus sintético não se repetiu. Os jogos não têm licença aberta, por isso os textos não estão neste repositório. Para preparar um roteiro real: `python -m src.importar original.rpy simples.rpy`. Detalhes no [site](https://ariessa-velasques.github.io/vn-consistency-checker/#pessoas).

## Instalação

Python 3.11 ou mais recente.

```bash
pip install -r requirements.txt
```

Para chamar o modelo, use o login do Claude Code (`claude auth login`, padrão) ou uma chave de API em `.env` com `--backend api`.

## Uso

```bash
python -m src.cli check corpus/scripts/s14_pedra_funda.rpy --mode structural
python -m src.cli check corpus/scripts/s14_pedra_funda.rpy --mode few_shot
python -m src.cli check corpus/scripts/s14_pedra_funda.rpy --mode direct
python -m src.cli check meu_jogo.vnproj --mode direct
python -m src.web        # interface local, permite abrir um arquivo ou colar um script
```

Além de roteiros do Ren'Py, a ferramenta abre projetos `.vnproj` da [engine no-code do TCC](https://github.com/ariessa-velasques/prototipo-vn-engine). Cada cena vira um nó e cada opção, uma ligação. Quem está no palco sem falar ainda não é considerado. O modo `structural` roda sem IA e sem internet; os outros enviam o texto da história ao modelo. Os números acima são só dos roteiros Ren'Py: com projetos da engine foi feito apenas um teste de funcionamento.

## Reproduzir os números

As respostas do modelo estão em `results/llm_cache`, então nada disto faz chamadas novas:

```bash
python -m src.cli evaluate --all --models claude-opus-5-5 claude-haiku-5-5 --offline
python -m src.scale --offline      # teste com arquivos maiores
python -m src.agreement            # concordância entre as duas anotações
python -m pytest
```

Para gerar de novo as páginas e os slides: `python -m src.arte`, `python -m src.build_site` e `python -m src.build_slides`.

Sem `--offline` e com o cache apagado, os modelos são consultados de novo e os números podem variar.

## Organização

| Pasta | Conteúdo |
|---|---|
| `corpus/` | Diretrizes, roteiros, gabaritos, segunda anotação e prompt de geração |
| `src/` | Parser, verificadores, extrator, avaliação e geradores do site |
| `results/` | Métricas, saídas por roteiro e respostas brutas do modelo |
| `docs/` | Site publicado |
| `video/` | Fontes do vídeo |

## Uso de IA

Código, corpus, site, desenhos, slides e vídeo foram produzidos com Claude Code (`claude-opus-5-5`) a partir da especificação da autora. A segunda anotação do corpus usou um Claude Sonnet. Detalhes do vídeo em [`video/README.md`](video/README.md).

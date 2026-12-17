# Verificador de consistência narrativa para visual novels

Lê roteiros ramificados em um subconjunto do Ren'Py e aponta contradições: personagem morto que reaparece, viagem sem volta, objeto que nunca foi obtido, beco sem saída. A ferramenta só avisa; não reescreve.

**[Site](https://ariessa-velasques.github.io/vn-consistency-checker/)** · **[Demonstração](https://ariessa-velasques.github.io/vn-consistency-checker/demo.html)** · **[Slides](https://ariessa-velasques.github.io/vn-consistency-checker/slides.pdf)**

Projeto de Ariessa para o Laboratório de Inteligência Artificial Aplicada 2026/2 (PPGES/Unipampa, Prof. Diego Kreutz).

## Resultado

18 roteiros, 32 erros inseridos, `claude-opus-5-5` com esforço `low`:

| Sistema | Precisão | Revocação | F1 | US$ por roteiro |
|---|---|---|---|---|
| Baseline estrutural | 1,00 | 0,34 | 0,51 | 0 |
| Grafo + LLM zero-shot | 0,93 | 0,84 | 0,89 | 0,141 |
| Grafo + LLM few-shot | 0,90 | 0,88 | 0,89 | 0,182 |
| LLM direto, roteiro inteiro | 1,00 | 1,00 | 1,00 | 0,021 |

A hipótese era que o grafo com extração cena por cena seria melhor. Não foi: dar a história inteira ao modelo funcionou melhor e custou menos.

**Ressalva importante:** o corpus foi escrito por IA, com o mesmo modelo avaliado, e ainda não teve revisão humana. As demais limitações estão no site.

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
python -m src.web        # interface local, permite colar um script
```

## Reproduzir os números

As respostas do modelo estão em `results/llm_cache`, então nada disto faz chamadas novas:

```bash
python -m src.cli evaluate --all --models claude-opus-5-5 claude-haiku-5-5 --offline
python -m src.scale --offline      # teste com arquivos maiores
python -m src.agreement            # concordância entre as duas anotações
python -m pytest
```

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

Código, corpus, site, slides e vídeo foram produzidos com Claude Code (`claude-opus-5-5`) a partir da especificação da autora. A segunda anotação do corpus usou um Claude Sonnet. Detalhes do vídeo em [`video/README.md`](video/README.md).

# Prompt de geração do corpus

Os scripts (`scripts/`, `dev/`) e os gabaritos (`gold/`, `dev/*.json`) foram **gerados por IA** (Claude, da Anthropic) a partir do prompt abaixo, com base em `DIRETRIZES.md`. O material **ainda depende de revisão humana**: a única conferência feita até aqui foi da própria IA, com um script mecânico (sintaxe, saltos, alcançabilidade, flags, JSON) e uma releitura dos textos contra o gabarito.

## Prompt na íntegra

> Escreva um corpus sintético em português brasileiro de scripts curtos de visual novel (subconjunto do Ren'Py) com erros de consistência inseridos e gabarito JSON. Ele servirá para avaliar um verificador automático de consistência narrativa.
>
> Aguarde até existir e leia primeiro D:\LIAA\vn-consistency-checker\corpus\DIRETRIZES.md (se ainda não existir, espere alguns segundos). É sua única especificação: sintaxe, categorias E1–E10, desempates, formato do gabarito. NÃO leia nada em src/ nem em results/: você precisa trabalhar sem conhecer o verificador, para o corpus não ficar enviesado a favor dele. Edite só dentro de corpus/ (não altere DIRETRIZES.md). Não faça commit.
>
> Produza:
> - corpus/scripts/s01_nome.rpy a s18_nome.rpy, com corpus/gold/s01_nome.json etc. (conjunto de teste)
> - corpus/dev/d01_nome.rpy, d02_nome.rpy e d03_nome.rpy com seus .json ao lado (só para desenvolvimento e exemplos few-shot; histórias, nomes e situações sem semelhança com as do teste; juntos devem cobrir E6, E7, E8, E9, E10 e um caso proposital)
>
> Requisitos do conjunto de teste:
> - 6 a 11 labels por script, ramificação real (menus e convergências), 2 a 5 linhas de prosa por passagem. Texto natural e variado, com diálogo, como uma autora iniciante de VN escreveria; gêneros variados (romance escolar, mistério, fantasia, drama familiar, ficção científica, terror, cotidiano).
> - 0 a 3 erros por script. Cada categoria E1–E10 com pelo menos 2 instâncias e as de prosa (E6–E10) com 3 ou mais. Total em torno de 28 a 32 erros.
> - 3 scripts sem erro algum e sem pegadinha; pelo menos 3 scripts com pegadinhas propositais (morte fingida explicada, flashback/sonho/fantasma, telefonema ou carta de quem viajou, reconciliação narrada), registradas em intentional_non_errors. Pegadinhas podem conviver com erros reais.
> - Os erros de prosa devem variar em dificuldade: alguns explícitos, outros implícitos (morte por eufemismo, viagem sugerida, objeto citado por sinônimo, reaparecimento só por ação e não fala). Nada de escrever o texto para ficar fácil para uma máquina, e nenhum nome de label, comentário ou flag que entregue o erro.
> - Fora os erros anotados, o script tem de estar correto: todo label termina direito, toda flag definida é lida, todo objeto importante usado foi obtido em todos os caminhos, e assim por diante. Confira isso enumerando mentalmente todos os caminhos de cada script; erros não intencionais no corpus arruínam a medição. Se achar um erro acidental, conserte o script (ou anote, se couber).
>
> Para conferir a parte mecânica (indentação, labels inexistentes, inalcançáveis, flags não lidas, JSON válido, "node" existente), escreva um script próprio no diretório temporário do sistema, fora do repositório. Depois releia cada script contra o gabarito uma segunda vez.
>
> Escreva também corpus/PROMPT_GERACAO.md com este prompt na íntegra e a observação de que o texto foi gerado por IA e ainda depende de revisão humana. Não afirme em lugar nenhum que houve revisão humana.
>
> Relatório final, curto: tabela script → erros → pegadinhas, contagem por categoria e qualquer caso que você considere ambíguo.

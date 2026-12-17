# Diretrizes de anotação do corpus

Este documento foi fixado **antes** da escrita dos scripts e da execução dos experimentos.
Ele define o que conta como erro. Quem escreve ou anota o corpus usa só este documento.

## 1. Subconjunto do Ren'Py

```renpy
define m = Character("Marco")
default tem_mapa = False          # definida desde o início

label start:
    "Narração."
    m "Fala do personagem."
    $ tem_mapa = True
    menu:
        "Texto da opção":
            "Narração dentro da opção."
            jump outro_label
        "Opção condicional" if tem_mapa:
            jump terceiro_label
    if tem_mapa:
        jump a
    elif moedas >= 2:
        jump b
    else:
        jump c

label fim:
    "Texto."
    return                        # final da história
```

- Indentação de 4 espaços. Nada além disso (sem `scene`, `show`, `call`, `python:`, telas).
- O ponto de entrada é `label start`.
- Um label é uma *passagem* (nó). Todo label deve terminar em `jump`, `menu` cujas opções saltam, `if/else` completo que salta, ou `return`.
- Não há queda automática para o label seguinte: cada passagem é um cartão isolado no editor. Terminar sem destino é erro E2.
- Comentários nos scripts não podem revelar erros.

## 2. Categorias

| Cód. | Nome | Definição operacional | `node` do gabarito |
|---|---|---|---|
| E1 | Final inalcançável | Label com `return` ao qual nenhum caminho a partir de `start` chega (ignorando o valor das condições). | o final |
| E2 | Beco sem saída | Algum fluxo do label termina sem `jump`, `menu` ou `return`, ou salta para label inexistente. | o label |
| E3 | Ciclo sem saída | Grupo de labels que saltam entre si e do qual nenhum final é alcançável. | um dos labels (os demais em `alt_nodes`) |
| E4 | Flag nunca checada | Variável atribuída com `$` e nunca lida em condição alguma. | o label da atribuição (outros em `alt_nodes`) |
| E5 | Flag checada sem definição | Condição lê variável que, em ao menos um caminho desde `start`, não foi atribuída (nem por `default`). | o label da condição |
| E6 | Morto reaparece | Personagem morre na prosa e, em passagem posterior, está fisicamente presente e vivo sem explicação, em **todos** os caminhos que chegam ali. | onde reaparece |
| E7 | Viajou e nunca voltou | Personagem parte de forma duradoura (viagem, mudança de cidade) e depois está fisicamente presente no cenário principal sem retorno narrado, em **todos** os caminhos que chegam ali. | onde reaparece |
| E8 | Quebra emocional | Emoção negativa forte numa passagem e, na passagem **imediatamente seguinte**, o mesmo personagem age de modo oposto (afeto, alegria) sem pedido de desculpas, conversa, passagem de tempo ou outra causa narrada. | a passagem do comportamento oposto |
| E9 | Convergência inconsistente | Ramos com estados incompatíveis de vida ou paradeiro chegam à mesma passagem, e ela assume só um deles (personagem presente embora morto/viajado em **um** dos ramos, ou tratado como morto embora vivo em um dos ramos). | a passagem que assume |
| E10 | Objeto usado sem ter sido obtido | A prosa usa objeto específico (chave, carta, remédio…) que, em ao menos um caminho, o personagem não obteve. | onde é usado |

### Desempates
- E6/E7 exigem o problema em todos os caminhos até a passagem; se ocorre só em alguns, é **E9**.
- Objeto faltando em parte dos caminhos continua sendo **E10** (E9 cobre só vida e paradeiro).
- Se o personagem segue presente em várias passagens após o erro, anota-se só a **primeira** de cada caminho.
- O que é protegido por `if` de uma flag correta não é erro.
- Objetos banais do cenário (xícara, porta, o próprio celular) não contam para E10.

### Não são erros (casos propositais)
Morte fingida **explicada no texto**, flashback, sonho, fantasma assumido pela história, carta ou gravação, telefonema de quem viajou, reconciliação narrada.

## 3. Formato do gabarito

```json
{
  "script": "s03_exemplo.rpy",
  "title": "Título",
  "genre": "mistério",
  "errors": [
    {"category": "E7", "node": "final_feliz", "alt_nodes": [], "subject": "Lucy",
     "description": "Lucy viaja em 'estacao' e está presente aqui sem retornar."}
  ],
  "intentional_non_errors": [
    {"node": "revelacao", "looks_like": "E6", "description": "Marco fingiu a morte; o texto explica."}
  ]
}
```

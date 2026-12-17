define ma = Character("Marli")
define de = Character("Dedé")
define te = Character("Teo")
default desenhou_folha = False

label start:
    "Seis da manhã. Dedé amarrou o avental do avesso e encarou a máquina de espresso como quem encara um cavalo."
    ma "Ela sente medo, hein? Vai com firmeza."
    "Faltava uma hora para abrir o café."
    menu:
        "Treinar o leite vaporizado":
            jump treino
        "Arrumar a vitrine primeiro":
            jump vitrine

label treino:
    "O primeiro leite virou espuma de barbear. O segundo, sopa. No nono, surgiu na xícara uma coisa parecida com uma folha."
    $ desenhou_folha = True
    de "Marli! Olha! É uma folha!"
    ma "É uma couve, mas está ótima."
    jump abertura

label vitrine:
    "Dedé alinhou os pães de queijo por tamanho, depois por cor, depois desistiu e comeu um."
    ma "Esse vai no seu salário."
    "Ela piscou e empurrou mais um para ele."
    jump abertura

label abertura:
    "Teo entrou às sete e dois, como todo dia, com a gravata torta e cara de prova oral."
    te "Entrevista às oito. Me dá um café que me faça parecer competente."
    if desenhou_folha:
        jump capricho
    else:
        jump coado

label capricho:
    "Dedé prendeu a respiração e inclinou a leiteira. A folha saiu torta, mas saiu."
    te "Isso é para mim?"
    de "É para dar sorte. Ou para dar risada, o que vier primeiro."
    jump despacho

label coado:
    "Dedé não arriscou a máquina. Passou um coado no pano, do jeito que a avó ensinou."
    te "Nossa. Tem gosto de casa de alguém."
    jump despacho

label despacho:
    "Às vinte para as oito, Teo se levantou e ficou parado na porta, sem sair."
    te "Se eu travar, penso na máquina de café. Ela trava todo dia e continua empregada."
    menu:
        "Ajeitar a gravata dele":
            "Dedé desfez o nó e refez, sem olhar para cima."
            jump final_balcao
        "Desejar boa sorte do balcão":
            jump final_dia_seguinte

label final_balcao:
    "Às onze, Teo voltou com a gravata no bolso e um sorriso que não cabia na rua."
    te "Começo segunda. Posso pagar um café para você, para variar?"
    ma "Ele sai às quatro."
    return

label final_dia_seguinte:
    "Teo não apareceu naquela tarde. No dia seguinte, às sete e dois, lá estava ele."
    te "Não passei. Mas o café estava certo. Quero outro."
    "Dedé serviu e, pela primeira vez, sentou-se à mesa junto."
    return

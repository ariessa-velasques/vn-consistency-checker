define ga = Character("Gael")
define nd = Character("Nádia")
define va = Character("Valter")
define to = Character("Tomé")

label start:
    "O acampamento Pedra Funda fechou em 1998, e a placa ainda dizia BEM-VINDOS. Nádia parou o carro embaixo dela."
    "Valter, que tinha sido monitor ali, conhecia cada pedra. Tomé só queria nadar."
    to "Último a chegar no lago lava a louça!"
    menu:
        "Ir com eles ao lago":
            jump lago
        "Chamar todo mundo para a cabana":
            jump cabana

label lago:
    "Tomé mergulhou do trapiche e a água se fechou sem uma onda. Rimos. Depois paramos de rir."
    "Valter o trouxe para a margem quando já escurecia. A pele estava fria, e os olhos, cheios de areia."
    nd "Ele não respira. Gael, ele não respira faz tempo."
    "Nós o deixamos no barracão dos barcos, enrolado num cobertor."
    jump trilha

label cabana:
    "Jogamos truco à luz de vela. Tomé roubava mal e ganhava assim mesmo."
    va "Antigamente a gente ouvia um assobio a esta hora. Os monitores diziam que era a pedra respirando."
    "O assobio veio, como se tivesse esperado a deixa."
    $ ouviu_assobio = True
    jump trilha

label trilha:
    "De manhã o carro não pegou e o celular não tinha sinal. Valter falou em subir até o mirante, onde às vezes dava para ligar."
    "Fomos em fila pela mata. Tomé ia na frente, chutando pedrinhas e conferindo a tela a cada curva."
    nd "Ninguém sai da trilha. Combinado?"
    jump mirante

label mirante:
    "Do mirante se via o lago inteiro, redondo como um olho."
    "O assobio subiu de baixo. Valter deu um passo para ouvir melhor, depois outro, e o segundo não tinha chão."
    $ ouviu_assobio = True
    "Descemos pela encosta até onde ele estava. Nádia tirou o próprio casaco, cobriu o rosto dele e ficou ali, dizendo o nome do filho que ele tinha."
    menu:
        "Tentar o carro de novo":
            jump estrada
        "Procurar abrigo na capela":
            jump capela

label estrada:
    "O motor tossiu quatro vezes e pegou. Nádia dirigiu com os faróis apagados, por pedido meu."
    ga "Se alguém assobiar, não abaixa o vidro."
    "A mesma árvore passou por nós três vezes. Na quarta, havia uma placa."
    menu:
        "Seguir a placa":
            jump final_asfalto
        "Parar e voltar a pé":
            jump capela

label capela:
    "A capela tinha perdido o telhado, mas não as paredes. Entramos correndo."
    "Valter arrastou o banco mais pesado contra a porta e encostou as costas nele, ofegante."
    nd "Silêncio agora. Silêncio."
    "Lá fora o assobio deu uma volta completa em torno de nós, sem pressa nenhuma."
    jump final_amanhecer

label final_asfalto:
    "O asfalto apareceu de repente, com caminhão, buzina e cheiro de borracha."
    "Nádia só parou no posto. Ficamos olhando a bomba de gasolina como se fosse um altar."
    return

label final_amanhecer:
    "Quando clareou, o assobio parou. Na terra em volta da capela não havia pegadas, só um sulco perfeito, em círculo."
    ga "A gente pode ir?"
    "Ninguém respondeu, e eu entendi que a pergunta não tinha sido para nós."
    return

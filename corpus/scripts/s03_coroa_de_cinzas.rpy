define i = Character("Iara")
define br = Character("Bram")
define mo = Character("Moira")

label start:
    "Os tambores do usurpador já se ouviam do vale quando Iara e Bram chegaram ao rio."
    br "São trinta cavaleiros, alteza. Talvez quarenta."
    "De um lado, a velha ponte de cordas. Do outro, a trilha do desfiladeiro, que ninguém usava desde o degelo."
    menu:
        "Cruzar a ponte e cortar as cordas":
            jump ponte
        "Arriscar o desfiladeiro":
            jump desfiladeiro

label ponte:
    "Iara já pisava a outra margem quando percebeu que ele não vinha atrás."
    br "Alguém precisa cortar deste lado."
    "A espada desceu uma vez só. A ponte foi embora com os cavaleiros e com ele."
    "Ao entardecer, o rio o deixou numa curva de areia. Iara empilhou as pedras sozinha, até não se ver mais o manto azul."
    jump acampamento

label desfiladeiro:
    "Passaram de lado, com as costas na rocha, contando os passos para não olhar para baixo."
    "Bram torceu o tornozelo na última curva e xingou três gerações de deuses."
    br "Se a senhora contar isso a alguém, nego até o fim."
    i "Só conto quando for rainha."
    jump acampamento

label acampamento:
    "A noite caiu sem lua. Iara acendeu um fogo pequeno, que desse calor sem dar sinal."
    "Ao norte ficava a torre de Moira, a feiticeira que conhecera a sua mãe. Restava escolher por onde."
    menu:
        "Seguir a estrada velha":
            jump torre
        "Cortar caminho pela mata":
            jump nevoeiro

label nevoeiro:
    "A névoa subiu do chão como leite fervendo. As árvores eram todas a mesma árvore."
    "Uma luzinha piscou à esquerda. À direita, barulho de água."
    menu:
        "Ir até a luz":
            jump clareira
        "Procurar a água":
            jump riacho

label clareira:
    "A luz era só um cogumelo, pálido e contente de si. No musgo, pegadas do tamanho dos pés de Iara."
    i "São iguais às minhas. Será que eu já passei por aqui?"
    "Ela escolheu outra direção e a névoa a engoliu de novo."
    jump nevoeiro

label riacho:
    "O riacho corria para cima, sem pressa, carregando folhas de um outono que ainda não tinha chegado."
    "Iara bebeu um gole, seguiu a margem e saiu entre os mesmos troncos de antes, diante de um clarão fraco."
    jump clareira

label torre:
    "A torre não tinha sentinelas. Bram encostou o ombro no portão e empurrou até a ferrugem ceder."
    mo "Vocês fazem mais barulho do que o exército que os persegue."
    "Moira desceu a escada com uma coroa de cinzas nas mãos."
    mo "Ela devolve o trono. Cobra apenas o nome de quem a usa."
    menu:
        "Aceitar a coroa":
            jump final_pacto
        "Recusar":
            jump final_cinzas

label final_pacto:
    "As cinzas assentaram em seus cabelos como neve morna."
    "Na manhã seguinte o povo aclamou a rainha. Ninguém soube dizer como ela se chamava, nem ela."
    return

label final_cinzas:
    i "Prefiro perder o reino e saber quem perdeu."
    "Moira soprou, e a coroa se desfez sobre a pedra."
    mo "A sua mãe respondeu a mesma coisa. Sente-se, menina. Vamos pensar num jeito mais demorado."
    return

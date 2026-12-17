define zi = Character("Zilá")
define ped = Character("Pedrito")
define don = Character("Dona Mirabel")

label start:
    "O Circo Mirabel armou a lona no terreno baldio da cidade de Ipuã. Pedrito, o palhaço, pintava o rosto em frente ao espelho rachado."
    zi "Hoje faço o salto triplo. Sem rede."
    "Zilá era a trapezista, e ninguém discutia com ela."
    menu:
        "Ajudar dona Mirabel na bilheteria":
            jump bilheteria
        "Limpar a jaula do leão":
            jump jaula

label bilheteria:
    "A fila dava a volta no quarteirão."
    don "Tome, guarde este apito. Era do meu avô domador. O leão só obedece a ele."
    "Pedrito pendurou o apito no suspensório."
    jump picadeiro

label jaula:
    "O leão Sultão bocejou. Tinha quatro dentes e ótima reputação."
    ped "Você e eu, velho. Dois profissionais."
    jump picadeiro

label picadeiro:
    "O tambor rufou. Zilá soltou a barra, girou uma, duas, três vezes, e a mão do parceiro fechou no vazio."
    "O médico da plateia se levantou, se ajoelhou na serragem e balançou a cabeça. Zilá tinha morrido ali mesmo."
    "Cancelaram o espetáculo e velaram a moça sob a lona."
    menu:
        "Cuidar dos bichos durante a noite":
            jump noite
        "Assistir às fitas antigas com dona Mirabel":
            jump trailer

label noite:
    "De madrugada, Sultão arrebentou o trinco e apareceu no meio do picadeiro."
    "Pedrito soprou o apito. O leão se sentou, ofendido."
    ped "Bom menino. Agora volta."
    jump estrada_nova

label trailer:
    "Na televisão do trailer, Zilá acenava para a câmera, com dezesseis anos e um maiô de lantejoulas."
    zi "Olha, Mirabel! Estou voando!"
    "Dona Mirabel rebobinou a fita e assistiu de novo, três vezes."
    jump estrada_nova

label estrada_nova:
    "Um mês depois, o circo estreou em Orlândia. Ainda doía, mas a lona subiu."
    "Na entrada, Zilá rasgava os ingressos e devolvia o canhoto às crianças, uma a uma."
    don "Casa cheia, Pedrito. Faça alguém rir."
    return

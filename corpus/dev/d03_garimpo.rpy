define dm = Character("Damião")
define el = Character("Elza")
define fr = Character("Firmino")

label start:
    "Em 1934, o garimpo do Córrego Fundo tinha mais buraco do que gente. Elza e Damião dividiam um barranco e uma dívida."
    "Firmino, o irmão de Elza, tinha ido tentar a vida em Belém no começo do ano."
    dm "O veio desce mais. Dá para sentir no cheiro."
    menu:
        "Deixar Damião entrar na galeria":
            jump galeria
        "Mandar escorar o túnel antes":
            jump escora

label galeria:
    "As tábuas gemeram ao meio-dia. Primeiro caiu terra, depois caiu o resto."
    "Quando abriram passagem, já era tarde para Damião. Elza lhe pôs o chapéu no peito."
    jump venda

label escora:
    "Passaram o dia serrando tora. Damião reclamou de cada uma."
    dm "Está bonito. Dá até para morar."
    jump venda

label venda:
    "Na venda do povoado havia o único telefone da região, e ele tocou para Elza."
    fr "Mana? É o Firmino, aqui de Belém! Arrumei serviço no porto. Está tudo bem por aí?"
    el "Está como Deus quer, Firmino. Fala logo que é caro."
    jump barranco

label barranco:
    "Na segunda-feira, a água do córrego baixou e deixou o cascalho à mostra."
    "Damião enfiou a bateia na lama, girou devagar e assobiou: no fundo, brilhava uma pepita do tamanho de um feijão."
    menu:
        "Pagar a dívida":
            jump final_quites
        "Comprar passagem para Belém":
            jump final_belem

label final_quites:
    "O dono da venda riscou o nome dela do caderno. Elza pediu para ver o risco de perto."
    el "Faz outro por cima. Para garantir."
    return

label final_belem:
    "O vapor levou nove dias. No porto, Firmino a esperava com um buquê de ervas, porque flor ele achou caro."
    el "Você engordou."
    fr "É o açaí."
    return

define ine = Character("Capitã Inês")
define pi = Character("Pipo")
define sa = Character("Salomão")

label start:
    "O navio Garça encostou em Vila do Sal com o porão vazio e a tripulação de mau humor."
    "Inês tinha um mapa da ilha de Orun, que muda de lugar conforme a maré. Faltava saber como segui-la."
    pi "Capitã, eu ouvi falar de um mercado. E de uma taverna. Mais da taverna."
    menu:
        "Ir ao mercado":
            jump mercado
        "Ir à taverna":
            jump taverna

label mercado:
    "Uma velha sem sobrancelhas vendia bússolas de osso. A agulha não apontava para o norte: apontava para o que se move."
    ine "Quanto?"
    "Custou o anel do primeiro marido. Inês achou barato e amarrou a bússola no cinto."
    jump cais

label taverna:
    "Na taverna, um marinheiro jurou ter dormido em Orun e acordado em alto-mar, sem sair da cama."
    "Pipo pagou a rodada e anotou tudo num guardanapo: o cheiro de louro, as aves brancas, os rochedos em forma de dentes."
    jump cais

label cais:
    "No cais, Salomão, o cartógrafo, pôs os livros numa carroça."
    sa "A universidade de Montalvo me deu a cadeira de geografia, capitã. Fica do outro lado da serra. Lá, pelo menos, a terra não sai do lugar."
    ine "Vai sentir falta do balanço."
    "Ele apertou a mão dela, entregou a Pipo o compasso velho e subiu ao lado do carroceiro. A Garça zarpou na maré da tarde."
    jump mar_aberto

label mar_aberto:
    "Três dias de azul. No quarto, o mapa ficou úmido e a ilha mudou de lugar no papel."
    pi "Norte tem pedra. Sul não tem nada."
    ine "É do nada que eu desconfio."
    menu:
        "Rumo norte, pelas pedras":
            jump rochedos
        "Rumo sul, pelas águas paradas":
            jump calmaria

label calmaria:
    "O vento morreu. As velas pendiam como roupa esquecida, e o mar virou vidro."
    pi "Capitã, aquela gaivota está parada no ar."
    menu:
        "Mandar remar":
            jump sargaco
        "Esperar o vento":
            jump calmaria

label sargaco:
    "Remaram até as mãos abrirem. O sargaço se fechava atrás da popa e se abria à frente, gentil como um criado."
    "Ao anoitecer, a água clareou, lisa, sem uma ruga. A gaivota continuava no mesmo lugar."
    jump calmaria

label rochedos:
    "Os rochedos surgiram da espuma, e mudavam de posição a cada onda."
    "Inês abriu na palma a tampa de osso. A agulha tremeu, girou e foi acompanhando a passagem, que andava entre as pedras."
    ine "Dois graus a bombordo. Agora três. Ninguém respira."
    "A quilha raspou uma vez só."
    jump ilha

label ilha:
    "Orun cheirava a louro. A areia era tão branca que doía."
    "Enquanto Pipo amarrava o bote, Salomão já tinha aberto o pergaminho sobre uma pedra e riscava o contorno da praia, com a língua entre os dentes."
    ine "Depressa. Ela não vai ficar aqui para sempre."
    menu:
        "Subir até o templo":
            jump final_templo
        "Encher os barris de água e partir":
            jump final_barris

label final_templo:
    "No templo não havia ouro, só uma parede com os nomes de todos os navios que chegaram ali. O último, ainda fresco, era Garça."
    "Inês passou o polegar na letra inicial. A ilha se mexeu, de leve, como quem se ajeita para dormir."
    return

label final_barris:
    "A água de Orun não acaba no barril. Pipo demorou um mês para perceber, e mais um para ter coragem de contar."
    ine "Então estamos ricos, menino."
    pi "De água, capitã?"
    ine "Pergunte isso a alguém no meio do mar."
    return

define c01_ine = Character("Capitã Inês")
define c01_pi = Character("Pipo")
define c01_sa = Character("Salomão")
define c02_ver = Character("Vera")
define c02_an = Character("Maestro Anselmo")
define c02_pa = Character("Paula")
default c02_achou_partitura = False
define c03_ag = Character("Agnes")
define c03_cp = Character("Coronel Prado")
define c03_ba = Character("Baltazar")
define c03_mr = Character("Miriam")

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


label c01_start:
    "O navio Garça encostou em Vila do Sal com o porão vazio e a tripulação de mau humor."
    "Inês tinha um mapa da ilha de Orun, que muda de lugar conforme a maré. Faltava saber como segui-la."
    c01_pi "Capitã, eu ouvi falar de um mercado. E de uma taverna. Mais da taverna."
    menu:
        "Ir ao mercado":
            jump c01_mercado
        "Ir à taverna":
            jump c01_taverna

label c01_mercado:
    "Uma velha sem sobrancelhas vendia bússolas de osso. A agulha não apontava para o norte: apontava para o que se move."
    c01_ine "Quanto?"
    "Custou o anel do primeiro marido. Inês achou barato e amarrou a bússola no cinto."
    jump c01_cais

label c01_taverna:
    "Na taverna, um marinheiro jurou ter dormido em Orun e acordado em alto-mar, sem sair da cama."
    "Pipo pagou a rodada e anotou tudo num guardanapo: o cheiro de louro, as aves brancas, os rochedos em forma de dentes."
    jump c01_cais

label c01_cais:
    "No cais, Salomão, o cartógrafo, pôs os livros numa carroça."
    c01_sa "A universidade de Montalvo me deu a cadeira de geografia, capitã. Fica do outro lado da serra. Lá, pelo menos, a terra não sai do lugar."
    c01_ine "Vai sentir falta do balanço."
    "Ele apertou a mão dela, entregou a Pipo o compasso velho e subiu ao lado do carroceiro. A Garça zarpou na maré da tarde."
    jump c01_mar_aberto

label c01_mar_aberto:
    "Três dias de azul. No quarto, o mapa ficou úmido e a ilha mudou de lugar no papel."
    c01_pi "Norte tem pedra. Sul não tem nada."
    c01_ine "É do nada que eu desconfio."
    menu:
        "Rumo norte, pelas pedras":
            jump c01_rochedos
        "Rumo sul, pelas águas paradas":
            jump c01_calmaria

label c01_calmaria:
    "O vento morreu. As velas pendiam como roupa esquecida, e o mar virou vidro."
    c01_pi "Capitã, aquela gaivota está parada no ar."
    menu:
        "Mandar remar":
            jump c01_sargaco
        "Esperar o vento":
            jump c01_calmaria

label c01_sargaco:
    "Remaram até as mãos abrirem. O sargaço se fechava atrás da popa e se abria à frente, gentil como um criado."
    "Ao anoitecer, a água clareou, lisa, sem uma ruga. A gaivota continuava no mesmo lugar."
    jump c01_calmaria

label c01_rochedos:
    "Os rochedos surgiram da espuma, e mudavam de posição a cada onda."
    "Inês abriu na palma a tampa de osso. A agulha tremeu, girou e foi acompanhando a passagem, que andava entre as pedras."
    c01_ine "Dois graus a bombordo. Agora três. Ninguém respira."
    "A quilha raspou uma vez só."
    jump c01_ilha

label c01_ilha:
    "Orun cheirava a louro. A areia era tão branca que doía."
    "Enquanto Pipo amarrava o bote, Salomão já tinha aberto o pergaminho sobre uma pedra e riscava o contorno da praia, com a língua entre os dentes."
    c01_ine "Depressa. Ela não vai ficar aqui para sempre."
    menu:
        "Subir até o templo":
            jump c01_final_templo
        "Encher os barris de água e partir":
            jump c01_final_barris

label c01_final_templo:
    "No templo não havia ouro, só uma parede com os nomes de todos os navios que chegaram ali. O último, ainda fresco, era Garça."
    "Inês passou o polegar na letra inicial. A ilha se mexeu, de leve, como quem se ajeita para dormir."
    return

label c01_final_barris:
    "A água de Orun não acaba no barril. Pipo demorou um mês para perceber, e mais um para ter coragem de contar."
    c01_ine "Então estamos ricos, menino."
    c01_pi "De água, capitã?"
    c01_ine "Pergunte isso a alguém no meio do mar."
    return

label c02_start:
    "Voltei ao conservatório depois de doze anos, para o concerto em memória do maestro Anselmo, que nos deixou na primavera passada."
    "Os azulejos eram os mesmos. Eu é que tinha diminuído."
    "Paula, a violinista que tocaria comigo, ainda não tinha chegado."
    menu:
        "Experimentar o piano do auditório":
            jump c02_auditorio
        "Visitar a sala das partituras":
            jump c02_arquivo

label c02_auditorio:
    "O lá do meio continuava desafinado, com a teimosia de sempre. Toquei umas escalas para o teatro vazio."
    "O zelador parou a vassoura e ouviu até o fim. Foi o meu melhor público em anos."
    jump c02_bastidores

label c02_arquivo:
    "Abri a gaveta do Brahms, e o cheiro de papel velho me levou de volta aos dezenove anos."
    "Naquele inverno, o maestro batia o compasso na minha cadeira com uma colher de chá."
    c02_an "Você toca como quem pede licença, Vera. Entre sem bater."
    "Fechei a gaveta. Doze anos depois, a dedicatória dele ainda estava na primeira folha, e levei a partitura comigo."
    $ c02_achou_partitura = True
    jump c02_bastidores

label c02_bastidores:
    "Encontrei Paula sentada no chão dos bastidores, com o violino largado a um metro dela."
    c02_pa "Não sinto dois dedos da mão esquerda. O médico disse que não volta. Que não volta, Vera."
    "Ela chorava sem som, com a boca aberta, como se faltasse ar."
    c02_pa "Acabou. Eu nunca mais quero pisar num palco."
    jump c02_camarim

label c02_camarim:
    "Paula rodopiava diante do espelho do camarim com o vestido vermelho, rindo do barulho da saia."
    c02_pa "Olha isto! Nasci para usar isto! Mal posso esperar para as luzes acenderem."
    "No palco, os técnicos testavam as luzes. Era hora do último ensaio."
    menu:
        "Ensaiar com ela no palco":
            jump c02_ensaio_geral
        "Ensaiar sozinha, de portas fechadas":
            jump c02_ensaio_so

label c02_ensaio_geral:
    "O produtor queria saber qual peça abriria a noite."
    c02_ver "Depende do que eu tiver coragem de tocar."
    "Paula tamborilou no encosto da cadeira os primeiros compassos de Brahms e esperou."
    if c02_achou_partitura:
        jump c02_noturno

label c02_ensaio_so:
    "Toquei de olhos fechados até errar, e depois toquei o erro de propósito."
    "Ninguém bateu na porta. Agradeci por isso."
    jump c02_noturno

label c02_noturno:
    "Faltava meia hora. Encostei a cabeça na tampa do piano e cochilei."
    c02_an "Ainda pedindo licença?"
    "O maestro mexia o chá com a colher de sempre. A sala era o palco, e o palco era a cozinha da minha infância. Acordei com a campainha do segundo sinal."
    menu:
        "Entrar sem esperar o anúncio":
            jump c02_final_aplauso
        "Pedir um minuto de silêncio ao público":
            jump c02_final_silencio

label c02_final_aplauso:
    "Sentei e toquei antes que a plateia terminasse de tossir. O lá do meio desafinou no lugar certo."
    "O aplauso veio tarde, de uma vez, como chuva. Na primeira fila, alguém tinha deixado uma xícara de chá na poltrona vazia."
    return

label c02_final_silencio:
    "Seiscentas pessoas em silêncio fazem um som parecido com o mar."
    c02_ver "Ele diria que entramos atrasados."
    "Riram, choraram, e eu comecei."
    return

label c03_start:
    "O noturno da serra saiu com sete passageiros e vinte minutos de atraso. Baltazar, o chefe do trem, furava bilhetes como quem assina sentenças."
    "Agnes, aposentada da perícia, tinha prometido à filha que não ia se meter em nada."
    menu:
        "Jantar no vagão-restaurante":
            jump c03_restaurante
        "Procurar a sua cabine":
            jump c03_cabine

label c03_restaurante:
    "O coronel Prado devolveu o chá pela terceira vez."
    c03_cp "Morno! Nesta companhia até o incêndio seria morno!"
    "Na mesa ao lado, uma moça pálida chamada Miriam levava a mão ao peito a cada solavanco."
    c03_mr "É só o coração. Ele não gosta de serra."
    jump c03_corredor

label c03_cabine:
    "A cabine sete era estreita e já tinha dona: uma moça pálida, Miriam, que se desculpou pela confusão e saiu."
    "No banco ficou um vidrinho de gotas para o coração. Agnes o guardou na bolsa para devolver assim que a visse."
    "Pela parede, ouvia-se o coronel Prado reclamar do chá."
    jump c03_corredor

label c03_corredor:
    "Às duas da manhã, Baltazar bateu na porta de Agnes. Segurava o quepe com as duas mãos."
    c03_ba "A senhora entende dessas coisas. É o coronel."
    "Prado estava recostado no leito, com a xícara ainda morna no pires. Agnes fechou-lhe os olhos e puxou o lençol até em cima."
    c03_ag "Ninguém mais toma chá neste trem."
    menu:
        "Revistar o vagão de bagagens":
            jump c03_bagageiro
        "Tomar ar na plataforma":
            jump c03_plataforma

label c03_bagageiro:
    "Na mala do coronel havia um gravador de rolo, com uma etiqueta da véspera. Agnes apertou o botão."
    c03_cp "Se ouvirem isto, é porque ela embarcou. Não confiem na moça. Nem no homem do quepe."
    "A fita estalou e terminou. Agnes deixou o gravador onde estava e fechou a mala."
    jump c03_vagao_leito

label c03_plataforma:
    "Na plataforma, o vento cortava. Baltazar fumava de costas para ela."
    c03_ba "Vinte e dois anos de linha. O coronel mandou demitir meu irmão, sabia?"
    c03_ag "Não sabia. Agora sei."
    jump c03_vagao_leito

label c03_vagao_leito:
    "Um baque no vagão-leito. Miriam tinha caído entre as poltronas, com os lábios roxos."
    "Agnes sustentou a nuca dela e contou doze gotas debaixo da língua. Esperou. A cor foi voltando, devagar."
    c03_mr "A senhora não devia ter me ajudado."
    "O trem começava a descer. Dava tempo de puxar o freio na próxima parada."
    menu:
        "Mandar parar o trem":
            jump c03_estacao
        "Deixar que chegue à capital":
            jump c03_final_capital

label c03_estacao:
    "Parou numa estação sem nome, coberta de neblina. Baltazar mandou descer todo mundo para a contagem."
    "Agnes percorreu a fila com a lanterna do chefe do trem: um padre, duas irmãs, Miriam enrolada na manta. O coronel Prado batia a cinza do charuto no trilho e olhava o relógio."
    c03_ag "Alguém aqui não comprou bilhete para a volta."
    jump c03_final_neblina

label c03_final_neblina:
    "Quando a neblina abriu, o quepe de Baltazar estava pendurado no gancho da plataforma, e Baltazar não estava em parte alguma."
    "Agnes pendurou a lanterna ao lado do quepe. Prometera não se meter, e de certa forma tinha cumprido."
    return

label c03_final_capital:
    "Na capital, Miriam esperou que todos descessem."
    c03_mr "Ele expulsou meus pais da terra deles. Eu só pus açúcar no chá. O açúcar era meu."
    "Agnes chamou o guarda, mas antes lhe comprou um café com leite."
    return

label c03_final_ponte:
    "No meio da ponte, o trem parou por conta própria. Lá embaixo, o rio não se via, só se ouvia."
    c03_ba "Fim da linha, dona Agnes."
    "Ela olhou o relógio. Pela primeira vez em vinte e dois anos, o noturno estava na hora."
    return

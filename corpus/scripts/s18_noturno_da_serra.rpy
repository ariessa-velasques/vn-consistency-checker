define ag = Character("Agnes")
define cp = Character("Coronel Prado")
define ba = Character("Baltazar")
define mr = Character("Miriam")

label start:
    "O noturno da serra saiu com sete passageiros e vinte minutos de atraso. Baltazar, o chefe do trem, furava bilhetes como quem assina sentenças."
    "Agnes, aposentada da perícia, tinha prometido à filha que não ia se meter em nada."
    menu:
        "Jantar no vagão-restaurante":
            jump restaurante
        "Procurar a sua cabine":
            jump cabine

label restaurante:
    "O coronel Prado devolveu o chá pela terceira vez."
    cp "Morno! Nesta companhia até o incêndio seria morno!"
    "Na mesa ao lado, uma moça pálida chamada Miriam levava a mão ao peito a cada solavanco."
    mr "É só o coração. Ele não gosta de serra."
    jump corredor

label cabine:
    "A cabine sete era estreita e já tinha dona: uma moça pálida, Miriam, que se desculpou pela confusão e saiu."
    "No banco ficou um vidrinho de gotas para o coração. Agnes o guardou na bolsa para devolver assim que a visse."
    "Pela parede, ouvia-se o coronel Prado reclamar do chá."
    jump corredor

label corredor:
    "Às duas da manhã, Baltazar bateu na porta de Agnes. Segurava o quepe com as duas mãos."
    ba "A senhora entende dessas coisas. É o coronel."
    "Prado estava recostado no leito, com a xícara ainda morna no pires. Agnes fechou-lhe os olhos e puxou o lençol até em cima."
    ag "Ninguém mais toma chá neste trem."
    menu:
        "Revistar o vagão de bagagens":
            jump bagageiro
        "Tomar ar na plataforma":
            jump plataforma

label bagageiro:
    "Na mala do coronel havia um gravador de rolo, com uma etiqueta da véspera. Agnes apertou o botão."
    cp "Se ouvirem isto, é porque ela embarcou. Não confiem na moça. Nem no homem do quepe."
    "A fita estalou e terminou. Agnes deixou o gravador onde estava e fechou a mala."
    jump vagao_leito

label plataforma:
    "Na plataforma, o vento cortava. Baltazar fumava de costas para ela."
    ba "Vinte e dois anos de linha. O coronel mandou demitir meu irmão, sabia?"
    ag "Não sabia. Agora sei."
    jump vagao_leito

label vagao_leito:
    "Um baque no vagão-leito. Miriam tinha caído entre as poltronas, com os lábios roxos."
    "Agnes sustentou a nuca dela e contou doze gotas debaixo da língua. Esperou. A cor foi voltando, devagar."
    mr "A senhora não devia ter me ajudado."
    "O trem começava a descer. Dava tempo de puxar o freio na próxima parada."
    menu:
        "Mandar parar o trem":
            jump estacao
        "Deixar que chegue à capital":
            jump final_capital

label estacao:
    "Parou numa estação sem nome, coberta de neblina. Baltazar mandou descer todo mundo para a contagem."
    "Agnes percorreu a fila com a lanterna do chefe do trem: um padre, duas irmãs, Miriam enrolada na manta. O coronel Prado batia a cinza do charuto no trilho e olhava o relógio."
    ag "Alguém aqui não comprou bilhete para a volta."
    jump final_neblina

label final_neblina:
    "Quando a neblina abriu, o quepe de Baltazar estava pendurado no gancho da plataforma, e Baltazar não estava em parte alguma."
    "Agnes pendurou a lanterna ao lado do quepe. Prometera não se meter, e de certa forma tinha cumprido."
    return

label final_capital:
    "Na capital, Miriam esperou que todos descessem."
    mr "Ele expulsou meus pais da terra deles. Eu só pus açúcar no chá. O açúcar era meu."
    "Agnes chamou o guarda, mas antes lhe comprou um café com leite."
    return

label final_ponte:
    "No meio da ponte, o trem parou por conta própria. Lá embaixo, o rio não se via, só se ouvia."
    ba "Fim da linha, dona Agnes."
    "Ela olhou o relógio. Pela primeira vez em vinte e dois anos, o noturno estava na hora."
    return

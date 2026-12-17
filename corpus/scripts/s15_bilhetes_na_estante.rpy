define lv = Character("Lívia")
define ht = Character("Heitor")
define se = Character("Seu Amauri")
default respondeu = False

label start:
    "Lívia trabalhava na biblioteca municipal havia dois meses quando encontrou o primeiro bilhete, dentro de um atlas."
    "Dizia: 'Página 40. A ilha não existe. Alguém mais notou?'"
    menu:
        "Responder no verso":
            $ respondeu = True
            "Ela escreveu: 'Notei. E a legenda está em dinamarquês.' Depois devolveu o atlas à estante."
            jump balcao
        "Perguntar ao seu Amauri":
            jump balcao

label balcao:
    "Seu Amauri cuidava do balcão desde que os livros eram emprestados com carimbo."
    se "Bilhete em atlas? Isso é coisa de quem tem tempo. Ou de quem não tem com quem falar."
    "Ele empurrou os óculos para cima e voltou às palavras cruzadas, com um sorrisinho."
    if respondeu:
        jump corredor_mapas
    else:
        jump ficha

label corredor_mapas:
    "Na quinta, havia resposta: 'Dinamarquês! Então a culpa é dos vikings. Corredor 7, livro sobre faróis.'"
    "No livro sobre faróis, outro bilhete. No das marés, mais um. Lívia almoçou em pé a semana inteira."
    jump mesa_janela

label ficha:
    "Lívia puxou a ficha do atlas. Um único leitor, toda terça e quinta: Heitor M."
    lv "Terça e quinta. Hoje é quinta."
    "Seu Amauri tossiu de um jeito que não era tosse."
    jump mesa_janela

label mesa_janela:
    "Na mesa da janela, um rapaz de suéter verde tentava dobrar um mapa e perdia."
    lv "Pelo vinco, não pela força."
    ht "Você veio por causa do atlas. Ou então eu estou passando muita vergonha."
    menu:
        "Contar que trabalho aqui":
            jump final_terca
        "Pedir que ele mostre a ilha":
            jump final_ilha

label final_terca:
    lv "Trabalho. E bilhete em livro dá multa, sabia?"
    ht "Quanto?"
    lv "Um café. Terça."
    "Seu Amauri preencheu a última linha das cruzadas e anotou a data no calendário."
    return

label final_ilha:
    "Ele abriu o atlas na página 40. A ilha era do tamanho de uma migalha."
    ht "Cartógrafo antigo inventava lugar para pegar quem copiava. É uma mentira de estimação."
    "Lívia puxou uma cadeira. Ficaram até apagarem as luzes, dando nome às ruas."
    return

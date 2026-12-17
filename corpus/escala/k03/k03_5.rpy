define c01_be = Character("Bel")
define c01_mu = Character("Murilo")
define c01_jo = Character("Jô")
define c01_ci = Character("Dona Cida")
default c01_convidou_jo = False
define c02_ga = Character("Gael")
define c02_nd = Character("Nádia")
define c02_va = Character("Valter")
define c02_to = Character("Tomé")
define c03_lv = Character("Lívia")
define c03_ht = Character("Heitor")
define c03_se = Character("Seu Amauri")
default c03_respondeu = False

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


label c01_start:
    "Jô passou no mestrado em Florianópolis e levou embora a única panela de pressão da república."
    c01_jo "Dois anos, gente. Vocês sobrevivem."
    "Do portão, eu, Murilo e dona Cida, a dona da casa, acenamos até o ônibus dobrar a avenida."
    menu:
        "Conferir as contas do mês":
            jump c01_despensa
        "Estender a roupa com a dona Cida":
            jump c01_area_servico

label c01_despensa:
    "O pote do aluguel estava vazio. Vazio mesmo, com a tampa do lado."
    c01_be "Cadê o dinheiro, Murilo?"
    c01_mu "Eu ia repor."
    "Gritei coisas que a vizinhança inteira anotou. Disse que ele era um parasita e que eu não dividia teto com ladrão."
    jump c01_conserto

label c01_area_servico:
    "Dona Cida pendurava meia como quem faz joalheria."
    c01_ci "Esta casa já teve onze estudantes. Todo mundo vai embora, Bel. A graça é quem escreve depois."
    "Murilo apareceu com os pregadores na boca e tentou falar assim mesmo."
    jump c01_carta

label c01_conserto:
    "Dois dias sem uma palavra. No terceiro, Murilo pôs o dinheiro na mesa, com um comprovante de farmácia."
    c01_mu "Era o remédio do meu pai. Eu devia ter pedido. Desculpa, Bel, de verdade."
    c01_be "Desculpa pelo ladrão. E pelo parasita. O resto eu mantenho."
    "Ele riu, eu ri, e acabamos dividindo um miojo na escada, ombro com ombro."
    jump c01_carta

label c01_carta:
    "Em maio chegou um envelope com areia dentro."
    c01_jo "Queridos: aqui venta, o orientador é doido e eu aprendi a fazer tainha. A panela está bem, manda lembranças. Saudade, Jô."
    "Murilo leu em voz alta, imitando o sotaque novo que ela jurava não ter."
    menu:
        "Responder chamando a Jô para a festa junina":
            $ c01_convidou_jo = True
            "Escrevi quatro páginas e desenhei uma fogueira na margem."
            jump c01_cochilo
        "Pregar a carta na geladeira":
            jump c01_cochilo

label c01_cochilo:
    "Adormeci no sofá com a televisão ligada. Jô estava sentada no braço do móvel, descascando uma tangerina."
    c01_jo "Você trocou a cortina."
    c01_be "Troquei. Você ainda está em Florianópolis?"
    "A tangerina virou um passarinho, e eu acordei com o controle remoto marcado na bochecha."
    jump c01_festa

label c01_festa:
    "Dona Cida montou a festa no quintal: bandeirinha de jornal, quentão de verdade e um santo emprestado."
    "Murilo ficou encarregado da fogueira e de não queimar o varal."
    if c01_convidou_jo:
        jump c01_final_portao
    else:
        jump c01_final_sofa

label c01_final_portao:
    "Às oito, bateram palma no portão. Jô tinha viajado a noite inteira e trazia a panela de pressão no colo."
    c01_jo "Semana de folga. Vim pelo milho."
    "Dona Cida pôs mais um prato. Murilo chorou e culpou a fumaça."
    return

label c01_final_sofa:
    "Sobrou canjica para uma semana. Comemos no sofá, eu e Murilo, debaixo do mesmo cobertor de sempre."
    c01_mu "Vai ser a gente indo embora, um dia."
    c01_be "Vai. Passa a canela."
    return

label c02_start:
    "O acampamento Pedra Funda fechou em 1998, e a placa ainda dizia BEM-VINDOS. Nádia parou o carro embaixo dela."
    "Valter, que tinha sido monitor ali, conhecia cada pedra. Tomé só queria nadar."
    c02_to "Último a chegar no lago lava a louça!"
    menu:
        "Ir com eles ao lago":
            jump c02_lago
        "Chamar todo mundo para a cabana":
            jump c02_cabana

label c02_lago:
    "Tomé mergulhou do trapiche e a água se fechou sem uma onda. Rimos. Depois paramos de rir."
    "Valter o trouxe para a margem quando já escurecia. A pele estava fria, e os olhos, cheios de areia."
    c02_nd "Ele não respira. Gael, ele não respira faz tempo."
    "Nós o deixamos no barracão dos barcos, enrolado num cobertor."
    jump c02_trilha

label c02_cabana:
    "Jogamos truco à luz de vela. Tomé roubava mal e ganhava assim mesmo."
    c02_va "Antigamente a gente ouvia um assobio a esta hora. Os monitores diziam que era a pedra respirando."
    "O assobio veio, como se tivesse esperado a deixa."
    $ c02_ouviu_assobio = True
    jump c02_trilha

label c02_trilha:
    "De manhã o carro não pegou e o celular não tinha sinal. Valter falou em subir até o mirante, onde às vezes dava para ligar."
    "Fomos em fila pela mata. Tomé ia na frente, chutando pedrinhas e conferindo a tela a cada curva."
    c02_nd "Ninguém sai da trilha. Combinado?"
    jump c02_mirante

label c02_mirante:
    "Do mirante se via o lago inteiro, redondo como um olho."
    "O assobio subiu de baixo. Valter deu um passo para ouvir melhor, depois outro, e o segundo não tinha chão."
    $ c02_ouviu_assobio = True
    "Descemos pela encosta até onde ele estava. Nádia tirou o próprio casaco, cobriu o rosto dele e ficou ali, dizendo o nome do filho que ele tinha."
    menu:
        "Tentar o carro de novo":
            jump c02_estrada
        "Procurar abrigo na capela":
            jump c02_capela

label c02_estrada:
    "O motor tossiu quatro vezes e pegou. Nádia dirigiu com os faróis apagados, por pedido meu."
    c02_ga "Se alguém assobiar, não abaixa o vidro."
    "A mesma árvore passou por nós três vezes. Na quarta, havia uma placa."
    menu:
        "Seguir a placa":
            jump c02_final_asfalto
        "Parar e voltar a pé":
            jump c02_capela

label c02_capela:
    "A capela tinha perdido o telhado, mas não as paredes. Entramos correndo."
    "Valter arrastou o banco mais pesado contra a porta e encostou as costas nele, ofegante."
    c02_nd "Silêncio agora. Silêncio."
    "Lá fora o assobio deu uma volta completa em torno de nós, sem pressa nenhuma."
    jump c02_final_amanhecer

label c02_final_asfalto:
    "O asfalto apareceu de repente, com caminhão, buzina e cheiro de borracha."
    "Nádia só parou no posto. Ficamos olhando a bomba de gasolina como se fosse um altar."
    return

label c02_final_amanhecer:
    "Quando clareou, o assobio parou. Na terra em volta da capela não havia pegadas, só um sulco perfeito, em círculo."
    c02_ga "A gente pode ir?"
    "Ninguém respondeu, e eu entendi que a pergunta não tinha sido para nós."
    return

label c03_start:
    "Lívia trabalhava na biblioteca municipal havia dois meses quando encontrou o primeiro bilhete, dentro de um atlas."
    "Dizia: 'Página 40. A ilha não existe. Alguém mais notou?'"
    menu:
        "Responder no verso":
            $ c03_respondeu = True
            "Ela escreveu: 'Notei. E a legenda está em dinamarquês.' Depois devolveu o atlas à estante."
            jump c03_balcao
        "Perguntar ao seu Amauri":
            jump c03_balcao

label c03_balcao:
    "Seu Amauri cuidava do balcão desde que os livros eram emprestados com carimbo."
    c03_se "Bilhete em atlas? Isso é coisa de quem tem tempo. Ou de quem não tem com quem falar."
    "Ele empurrou os óculos para cima e voltou às palavras cruzadas, com um sorrisinho."
    if c03_respondeu:
        jump c03_corredor_mapas
    else:
        jump c03_ficha

label c03_corredor_mapas:
    "Na quinta, havia resposta: 'Dinamarquês! Então a culpa é dos vikings. Corredor 7, livro sobre faróis.'"
    "No livro sobre faróis, outro bilhete. No das marés, mais um. Lívia almoçou em pé a semana inteira."
    jump c03_mesa_janela

label c03_ficha:
    "Lívia puxou a ficha do atlas. Um único leitor, toda terça e quinta: Heitor M."
    c03_lv "Terça e quinta. Hoje é quinta."
    "Seu Amauri tossiu de um jeito que não era tosse."
    jump c03_mesa_janela

label c03_mesa_janela:
    "Na mesa da janela, um rapaz de suéter verde tentava dobrar um mapa e perdia."
    c03_lv "Pelo vinco, não pela força."
    c03_ht "Você veio por causa do atlas. Ou então eu estou passando muita vergonha."
    menu:
        "Contar que trabalho aqui":
            jump c03_final_terca
        "Pedir que ele mostre a ilha":
            jump c03_final_ilha

label c03_final_terca:
    c03_lv "Trabalho. E bilhete em livro dá multa, sabia?"
    c03_ht "Quanto?"
    c03_lv "Um café. Terça."
    "Seu Amauri preencheu a última linha das cruzadas e anotou a data no calendário."
    return

label c03_final_ilha:
    "Ele abriu o atlas na página 40. A ilha era do tamanho de uma migalha."
    c03_ht "Cartógrafo antigo inventava lugar para pegar quem copiava. É uma mentira de estimação."
    "Lívia puxou uma cadeira. Ficaram até apagarem as luzes, dando nome às ruas."
    return

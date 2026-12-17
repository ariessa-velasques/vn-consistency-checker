define c01_co = Character("Cora")
define c01_fu = Character("Fuligem")
define c01_bu = Character("Burgomestre")
default c01_tem_sino = False
define c02_ot = Character("Otávio")
define c02_mi = Character("Mirela")
define c02_ce = Character("Tia Celeste")
define c03_na = Character("Naomi")
define c03_rv = Character("Ravi")
define c03_go = Character("Governadora Peçanha")
default c03_viu_registros = False
define c04_be = Character("Bel")
define c04_mu = Character("Murilo")
define c04_jo = Character("Jô")
define c04_ci = Character("Dona Cida")
default c04_convidou_jo = False
define c05_ga = Character("Gael")
define c05_nd = Character("Nádia")
define c05_va = Character("Valter")
define c05_to = Character("Tomé")
define c06_lv = Character("Lívia")
define c06_ht = Character("Heitor")
define c06_se = Character("Seu Amauri")
default c06_respondeu = False
define c07_ine = Character("Capitã Inês")
define c07_pi = Character("Pipo")
define c07_sa = Character("Salomão")
define c08_ver = Character("Vera")
define c08_an = Character("Maestro Anselmo")
define c08_pa = Character("Paula")
default c08_achou_partitura = False
define c09_ag = Character("Agnes")
define c09_cp = Character("Coronel Prado")
define c09_ba = Character("Baltazar")
define c09_mr = Character("Miriam")

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start
        "Capítulo 4":
            jump c04_start
        "Capítulo 5":
            jump c05_start
        "Capítulo 6":
            jump c06_start
        "Capítulo 7":
            jump c07_start
        "Capítulo 8":
            jump c08_start
        "Capítulo 9":
            jump c09_start


label c01_start:
    "Em Pedra Alta, o forno da padaria apagou no mesmo dia em que um dragão se mudou para o morro."
    c01_bu "Coincidência nenhuma. Ele roubou o nosso fogo!"
    "Cora, que acordava às três para fazer pão, achou que valia perguntar ao dragão."
    menu:
        "Passar no ferreiro antes de subir":
            jump c01_ferreiro
        "Subir o morro agora mesmo":
            jump c01_morro

label c01_ferreiro:
    "O ferreiro não tinha espada que prestasse, mas tinha um sino de cobre."
    "Dizia que dragão respeita visita que se anuncia. Cora pendurou o sino na cintura."
    $ c01_tem_sino = True
    jump c01_morro

label c01_morro:
    "O morro cheirava a enxofre e, estranhamente, a canela. Diante da gruta, o chão estava varrido."
    c01_co "Dragão caprichoso. Já é mais do que posso dizer do burgomestre."
    if c01_tem_sino:
        jump c01_visita
    else:
        jump c01_susto

label c01_visita:
    "Cora balançou o sino. O som correu pela gruta e voltou acompanhado de passos enormes."
    c01_fu "Visita! Com sino! Entre, entre, não repare na bagunça."
    jump c01_gruta

label c01_susto:
    "Cora tropeçou num balde, o balde rolou, e um jato de fogo passou a um palmo do chapéu dela."
    c01_fu "Perdão! Perdão! Achei que fosse um cavaleiro. Eles nunca batem."
    "O dragão ofereceu um banquinho, com tanta vergonha que Cora acabou aceitando."
    jump c01_gruta

label c01_gruta:
    "Ele se chamava Fuligem. Tinha trezentos anos, medo de gansos e um tabuleiro de biscoitos queimados."
    c01_fu "Eu não roubei fogo nenhum. A sua chaminé entupiu com um ninho. Vi daqui de cima."
    c01_co "E os biscoitos?"
    c01_fu "Estou aprendendo."
    menu:
        "Convidar o dragão para a padaria":
            jump c01_final_padaria
        "Oferecer aulas na gruta":
            jump c01_final_gruta

label c01_final_padaria:
    "Tiraram o ninho com cuidado e o puseram na macieira. O forno acendeu com um espirro de Fuligem."
    c01_bu "Isso é permitido?"
    c01_co "Prove o pão e depois me diga."
    "O burgomestre provou. Nunca mais tocou no assunto."
    return

label c01_final_gruta:
    "O ninho saiu da chaminé naquela tarde, e toda terça Cora subia o morro com um avental extra, costurado com três lençóis."
    "Na quinta terça, os biscoitos saíram dourados. Fuligem chorou de alegria e apagou o fogo sem querer."
    c01_co "Acontece. De novo, do começo."
    return

label c02_start:
    "Uma semana depois do enterro do pai, Otávio e Mirela abriram a casa de praia. Tinha areia até dentro do açucareiro."
    "Tia Celeste, que morava no chalé dos fundos havia vinte anos, já estava com o café passado."
    c02_ce "Comam primeiro. Dinheiro se discute de barriga cheia."
    c02_ot "Tem um comprador, Mirela. Ele quer resposta."
    menu:
        "Assinar a autorização de venda":
            jump c02_cartorio
        "Deixar o comprador esperando":
            jump c02_varanda

label c02_cartorio:
    "Otávio assinou sem avisar. Mirela soube pelo rapaz do cartório."
    c02_mi "Você não esperou nem as flores murcharem!"
    "Ela jogou a pasta no peito dele. Tremia inteira."
    c02_mi "Não tenho mais irmão. Entendeu? Enterrei dois."
    jump c02_cozinha

label c02_cozinha:
    "Ele passou a noite sentado do lado de fora do quarto dela. Lá pelas quatro, falou com a porta."
    c02_ot "Eu fiz errado. Estou devendo dinheiro e tive vergonha de contar. Me perdoa."
    "A porta demorou, mas abriu. Conversaram até clarear, e ele rasgou a autorização na frente dela."
    "De manhã Mirela fritou dois ovos e deu a ele o de gema inteira."
    jump c02_mare

label c02_varanda:
    "Ficaram na varanda contando barcos, que era o que o pai fazia quando não queria decidir alguma coisa."
    c02_mi "Ele ia deixar a casa cair antes de vender."
    c02_ot "Ia. E ia dizer que o problema era a maresia."
    "Riram baixo, os dois, sem olhar um para o outro."
    jump c02_mare

label c02_mare:
    "Naquela semana, tia Celeste embrulhou as panelas em jornal, deu o gato à vizinha e entregou o chalé ao novo inquilino."
    c02_ce "A Lígia já pintou o quarto para mim. Amarelo. Recife é quente demais para amarelo, mas vá dizer isso a ela."
    "O ônibus das seis parou na estrada. Ela beijou a testa de cada um e subiu sem olhar para o mar."
    menu:
        "Consertar o telhado":
            jump c02_telhado
        "Mexer nas coisas do pai":
            jump c02_sotao

label c02_telhado:
    "Trocaram quarenta telhas. Otávio descobriu que tinha medo de altura na vigésima."
    c02_mi "Desce daí, eu termino. Você segura a escada e me elogia."
    "No fim da tarde, choveu. Só uma goteira. Consideraram vitória."
    jump c02_sala

label c02_sotao:
    "Num baú, embaixo das redes, Mirela achou um maço de cartas. Outra mulher, outra cidade, um menino chamado Davi."
    "Leu todas em pé. Depois rasgou uma por uma, soluçando, com as mãos cheias de papel picado."
    c02_mi "Quarenta anos de mentira. Eu tenho nojo dele, Otávio. Nojo. Não fala o nome desse homem perto de mim."
    jump c02_sala

label c02_sala:
    "Mirela veio cantarolando da cozinha com uma garrafa de vinho. Deu um beijo no retrato do pai e o endireitou na parede."
    c02_mi "Ao melhor pai que alguém já teve! Anda, Otávio, levanta esse copo."
    "Beberam olhando a maré. Faltava decidir o que fazer com a casa."
    menu:
        "Ficar com ela":
            jump c02_final_rede
        "Vender, de comum acordo":
            jump c02_final_placa

label c02_final_rede:
    "Em dezembro penduraram a rede nova, e a casa encheu de gente."
    "Tia Celeste passou o café, reclamou do pó e distribuiu as canecas, uma para cada mão estendida."
    c02_ot "O mar está subindo. Daqui a cem anos, isso aqui é peixe."
    c02_mi "Então senta logo."
    return

label c02_final_placa:
    "A placa de vendida ficou torta, e nenhum dos dois quis arrumar."
    "Mirela encheu um vidro com areia do açucareiro. Otávio trancou a porta e, por costume, escondeu a chave embaixo do vaso."
    return

label c03_start:
    "Em Marte, a tempestade não faz barulho de chuva. Faz barulho de lixa."
    "Eu estava no controle da comporta leste quando o rádio chiou."
    c03_rv "Aqui é o Ravi. Estou a cem metros. Não enxergo a minha própria mão."
    c03_na "Se você abrir agora, entra areia no filtro de todo mundo. Pense bem."
    menu:
        "Abrir a comporta":
            jump c03_comporta
        "Esperar o vento baixar":
            jump c03_espera

label c03_comporta:
    "Abri. Entraram duas toneladas de poeira e, no meio delas, o Ravi, de joelhos."
    c03_rv "Cem metros. Eu contei errado. Eram trezentos."
    "Naomi cortou a luva rasgada e enfaixou a mão dele sem dizer que eu tinha feito bem. Sem dizer que eu tinha feito mal, também."
    jump c03_refeitorio

label c03_espera:
    "O vento baixou depois de nove horas. O rádio tinha parado na segunda."
    "Seguimos o sinal do traje até uma duna que não existia na véspera. Cavamos em turnos."
    "Naomi se ajoelhou, desligou o localizador e anotou um horário no caderno."
    jump c03_refeitorio

label c03_refeitorio:
    "No refeitório, a ração de água caiu para dois copos. Ninguém reclamou alto, o que era pior."
    c03_go "Alguém nesta colônia está gastando mais do que declara. Quero saber quem, antes da assembleia."
    menu:
        "Inspecionar a estufa":
            jump c03_estufa
        "Ler os registros do encanamento":
            jump c03_arquivo

label c03_estufa:
    "Os tomates estavam lindos. Lindos demais. A terra chegava a brilhar de tão molhada."
    c03_na "Antes que pergunte: fui eu que autorizei. Sem tomate, escorbuto."
    "Ela tinha razão, e ter razão não enchia copo."
    jump c03_assembleia

label c03_arquivo:
    "Três meses de números. Na quarta página, a residência oficial bebia por doze pessoas."
    $ c03_viu_registros = True
    "Reli a linha até ter certeza, e depois mais uma vez, até ter medo."
    jump c03_assembleia

label c03_assembleia:
    "Todos os noventa e um lugares do salão estavam marcados. A governadora pediu silêncio."
    c03_go "Antes da pauta, um minuto pelo nosso colega Ravi, que o deserto levou."
    "Alguém tinha posto um capacete sobre a cadeira vazia. Durante um minuto, só se ouviu o filtro de ar."
    jump c03_votacao

label c03_votacao:
    c03_go "A proposta é simples. Racionar por mais um ano ou evacuar para a estação orbital."
    "Os olhos foram parando em mim, um a um, porque eu ainda não tinha levantado a mão."
    menu:
        "Ler em voz alta o consumo da residência oficial" if c03_viu_registros:
            "Li os números sem levantar a voz. Quando terminei, a governadora já tinha se sentado."
            jump c03_final_cupula
        "Pedir que Naomi defenda a estufa" if c03_naomi_aliada:
            c03_na "Um ano. Me deem um ano e eu dou comida e água."
            jump c03_final_cupula
        "Votar pela evacuação":
            jump c03_final_orbita

label c03_final_cupula:
    "No verão seguinte, a colônia elegeu um conselho de cinco e um tomateiro honorário."
    "A água continuou pouca. Mas agora a conta ficava pregada na porta do refeitório, para quem quisesse ler."
    return

label c03_final_orbita:
    "Da estação, Marte parecia uma moeda esquecida no fundo do bolso."
    c03_na "Trouxe sementes. Não conte a ninguém."
    "Não contei. Reguei, inclusive."
    return

label c04_start:
    "Jô passou no mestrado em Florianópolis e levou embora a única panela de pressão da república."
    c04_jo "Dois anos, gente. Vocês sobrevivem."
    "Do portão, eu, Murilo e dona Cida, a dona da casa, acenamos até o ônibus dobrar a avenida."
    menu:
        "Conferir as contas do mês":
            jump c04_despensa
        "Estender a roupa com a dona Cida":
            jump c04_area_servico

label c04_despensa:
    "O pote do aluguel estava vazio. Vazio mesmo, com a tampa do lado."
    c04_be "Cadê o dinheiro, Murilo?"
    c04_mu "Eu ia repor."
    "Gritei coisas que a vizinhança inteira anotou. Disse que ele era um parasita e que eu não dividia teto com ladrão."
    jump c04_conserto

label c04_area_servico:
    "Dona Cida pendurava meia como quem faz joalheria."
    c04_ci "Esta casa já teve onze estudantes. Todo mundo vai embora, Bel. A graça é quem escreve depois."
    "Murilo apareceu com os pregadores na boca e tentou falar assim mesmo."
    jump c04_carta

label c04_conserto:
    "Dois dias sem uma palavra. No terceiro, Murilo pôs o dinheiro na mesa, com um comprovante de farmácia."
    c04_mu "Era o remédio do meu pai. Eu devia ter pedido. Desculpa, Bel, de verdade."
    c04_be "Desculpa pelo ladrão. E pelo parasita. O resto eu mantenho."
    "Ele riu, eu ri, e acabamos dividindo um miojo na escada, ombro com ombro."
    jump c04_carta

label c04_carta:
    "Em maio chegou um envelope com areia dentro."
    c04_jo "Queridos: aqui venta, o orientador é doido e eu aprendi a fazer tainha. A panela está bem, manda lembranças. Saudade, Jô."
    "Murilo leu em voz alta, imitando o sotaque novo que ela jurava não ter."
    menu:
        "Responder chamando a Jô para a festa junina":
            $ c04_convidou_jo = True
            "Escrevi quatro páginas e desenhei uma fogueira na margem."
            jump c04_cochilo
        "Pregar a carta na geladeira":
            jump c04_cochilo

label c04_cochilo:
    "Adormeci no sofá com a televisão ligada. Jô estava sentada no braço do móvel, descascando uma tangerina."
    c04_jo "Você trocou a cortina."
    c04_be "Troquei. Você ainda está em Florianópolis?"
    "A tangerina virou um passarinho, e eu acordei com o controle remoto marcado na bochecha."
    jump c04_festa

label c04_festa:
    "Dona Cida montou a festa no quintal: bandeirinha de jornal, quentão de verdade e um santo emprestado."
    "Murilo ficou encarregado da fogueira e de não queimar o varal."
    if c04_convidou_jo:
        jump c04_final_portao
    else:
        jump c04_final_sofa

label c04_final_portao:
    "Às oito, bateram palma no portão. Jô tinha viajado a noite inteira e trazia a panela de pressão no colo."
    c04_jo "Semana de folga. Vim pelo milho."
    "Dona Cida pôs mais um prato. Murilo chorou e culpou a fumaça."
    return

label c04_final_sofa:
    "Sobrou canjica para uma semana. Comemos no sofá, eu e Murilo, debaixo do mesmo cobertor de sempre."
    c04_mu "Vai ser a gente indo embora, um dia."
    c04_be "Vai. Passa a canela."
    return

label c05_start:
    "O acampamento Pedra Funda fechou em 1998, e a placa ainda dizia BEM-VINDOS. Nádia parou o carro embaixo dela."
    "Valter, que tinha sido monitor ali, conhecia cada pedra. Tomé só queria nadar."
    c05_to "Último a chegar no lago lava a louça!"
    menu:
        "Ir com eles ao lago":
            jump c05_lago
        "Chamar todo mundo para a cabana":
            jump c05_cabana

label c05_lago:
    "Tomé mergulhou do trapiche e a água se fechou sem uma onda. Rimos. Depois paramos de rir."
    "Valter o trouxe para a margem quando já escurecia. A pele estava fria, e os olhos, cheios de areia."
    c05_nd "Ele não respira. Gael, ele não respira faz tempo."
    "Nós o deixamos no barracão dos barcos, enrolado num cobertor."
    jump c05_trilha

label c05_cabana:
    "Jogamos truco à luz de vela. Tomé roubava mal e ganhava assim mesmo."
    c05_va "Antigamente a gente ouvia um assobio a esta hora. Os monitores diziam que era a pedra respirando."
    "O assobio veio, como se tivesse esperado a deixa."
    $ c05_ouviu_assobio = True
    jump c05_trilha

label c05_trilha:
    "De manhã o carro não pegou e o celular não tinha sinal. Valter falou em subir até o mirante, onde às vezes dava para ligar."
    "Fomos em fila pela mata. Tomé ia na frente, chutando pedrinhas e conferindo a tela a cada curva."
    c05_nd "Ninguém sai da trilha. Combinado?"
    jump c05_mirante

label c05_mirante:
    "Do mirante se via o lago inteiro, redondo como um olho."
    "O assobio subiu de baixo. Valter deu um passo para ouvir melhor, depois outro, e o segundo não tinha chão."
    $ c05_ouviu_assobio = True
    "Descemos pela encosta até onde ele estava. Nádia tirou o próprio casaco, cobriu o rosto dele e ficou ali, dizendo o nome do filho que ele tinha."
    menu:
        "Tentar o carro de novo":
            jump c05_estrada
        "Procurar abrigo na capela":
            jump c05_capela

label c05_estrada:
    "O motor tossiu quatro vezes e pegou. Nádia dirigiu com os faróis apagados, por pedido meu."
    c05_ga "Se alguém assobiar, não abaixa o vidro."
    "A mesma árvore passou por nós três vezes. Na quarta, havia uma placa."
    menu:
        "Seguir a placa":
            jump c05_final_asfalto
        "Parar e voltar a pé":
            jump c05_capela

label c05_capela:
    "A capela tinha perdido o telhado, mas não as paredes. Entramos correndo."
    "Valter arrastou o banco mais pesado contra a porta e encostou as costas nele, ofegante."
    c05_nd "Silêncio agora. Silêncio."
    "Lá fora o assobio deu uma volta completa em torno de nós, sem pressa nenhuma."
    jump c05_final_amanhecer

label c05_final_asfalto:
    "O asfalto apareceu de repente, com caminhão, buzina e cheiro de borracha."
    "Nádia só parou no posto. Ficamos olhando a bomba de gasolina como se fosse um altar."
    return

label c05_final_amanhecer:
    "Quando clareou, o assobio parou. Na terra em volta da capela não havia pegadas, só um sulco perfeito, em círculo."
    c05_ga "A gente pode ir?"
    "Ninguém respondeu, e eu entendi que a pergunta não tinha sido para nós."
    return

label c06_start:
    "Lívia trabalhava na biblioteca municipal havia dois meses quando encontrou o primeiro bilhete, dentro de um atlas."
    "Dizia: 'Página 40. A ilha não existe. Alguém mais notou?'"
    menu:
        "Responder no verso":
            $ c06_respondeu = True
            "Ela escreveu: 'Notei. E a legenda está em dinamarquês.' Depois devolveu o atlas à estante."
            jump c06_balcao
        "Perguntar ao seu Amauri":
            jump c06_balcao

label c06_balcao:
    "Seu Amauri cuidava do balcão desde que os livros eram emprestados com carimbo."
    c06_se "Bilhete em atlas? Isso é coisa de quem tem tempo. Ou de quem não tem com quem falar."
    "Ele empurrou os óculos para cima e voltou às palavras cruzadas, com um sorrisinho."
    if c06_respondeu:
        jump c06_corredor_mapas
    else:
        jump c06_ficha

label c06_corredor_mapas:
    "Na quinta, havia resposta: 'Dinamarquês! Então a culpa é dos vikings. Corredor 7, livro sobre faróis.'"
    "No livro sobre faróis, outro bilhete. No das marés, mais um. Lívia almoçou em pé a semana inteira."
    jump c06_mesa_janela

label c06_ficha:
    "Lívia puxou a ficha do atlas. Um único leitor, toda terça e quinta: Heitor M."
    c06_lv "Terça e quinta. Hoje é quinta."
    "Seu Amauri tossiu de um jeito que não era tosse."
    jump c06_mesa_janela

label c06_mesa_janela:
    "Na mesa da janela, um rapaz de suéter verde tentava dobrar um mapa e perdia."
    c06_lv "Pelo vinco, não pela força."
    c06_ht "Você veio por causa do atlas. Ou então eu estou passando muita vergonha."
    menu:
        "Contar que trabalho aqui":
            jump c06_final_terca
        "Pedir que ele mostre a ilha":
            jump c06_final_ilha

label c06_final_terca:
    c06_lv "Trabalho. E bilhete em livro dá multa, sabia?"
    c06_ht "Quanto?"
    c06_lv "Um café. Terça."
    "Seu Amauri preencheu a última linha das cruzadas e anotou a data no calendário."
    return

label c06_final_ilha:
    "Ele abriu o atlas na página 40. A ilha era do tamanho de uma migalha."
    c06_ht "Cartógrafo antigo inventava lugar para pegar quem copiava. É uma mentira de estimação."
    "Lívia puxou uma cadeira. Ficaram até apagarem as luzes, dando nome às ruas."
    return

label c07_start:
    "O navio Garça encostou em Vila do Sal com o porão vazio e a tripulação de mau humor."
    "Inês tinha um mapa da ilha de Orun, que muda de lugar conforme a maré. Faltava saber como segui-la."
    c07_pi "Capitã, eu ouvi falar de um mercado. E de uma taverna. Mais da taverna."
    menu:
        "Ir ao mercado":
            jump c07_mercado
        "Ir à taverna":
            jump c07_taverna

label c07_mercado:
    "Uma velha sem sobrancelhas vendia bússolas de osso. A agulha não apontava para o norte: apontava para o que se move."
    c07_ine "Quanto?"
    "Custou o anel do primeiro marido. Inês achou barato e amarrou a bússola no cinto."
    jump c07_cais

label c07_taverna:
    "Na taverna, um marinheiro jurou ter dormido em Orun e acordado em alto-mar, sem sair da cama."
    "Pipo pagou a rodada e anotou tudo num guardanapo: o cheiro de louro, as aves brancas, os rochedos em forma de dentes."
    jump c07_cais

label c07_cais:
    "No cais, Salomão, o cartógrafo, pôs os livros numa carroça."
    c07_sa "A universidade de Montalvo me deu a cadeira de geografia, capitã. Fica do outro lado da serra. Lá, pelo menos, a terra não sai do lugar."
    c07_ine "Vai sentir falta do balanço."
    "Ele apertou a mão dela, entregou a Pipo o compasso velho e subiu ao lado do carroceiro. A Garça zarpou na maré da tarde."
    jump c07_mar_aberto

label c07_mar_aberto:
    "Três dias de azul. No quarto, o mapa ficou úmido e a ilha mudou de lugar no papel."
    c07_pi "Norte tem pedra. Sul não tem nada."
    c07_ine "É do nada que eu desconfio."
    menu:
        "Rumo norte, pelas pedras":
            jump c07_rochedos
        "Rumo sul, pelas águas paradas":
            jump c07_calmaria

label c07_calmaria:
    "O vento morreu. As velas pendiam como roupa esquecida, e o mar virou vidro."
    c07_pi "Capitã, aquela gaivota está parada no ar."
    menu:
        "Mandar remar":
            jump c07_sargaco
        "Esperar o vento":
            jump c07_calmaria

label c07_sargaco:
    "Remaram até as mãos abrirem. O sargaço se fechava atrás da popa e se abria à frente, gentil como um criado."
    "Ao anoitecer, a água clareou, lisa, sem uma ruga. A gaivota continuava no mesmo lugar."
    jump c07_calmaria

label c07_rochedos:
    "Os rochedos surgiram da espuma, e mudavam de posição a cada onda."
    "Inês abriu na palma a tampa de osso. A agulha tremeu, girou e foi acompanhando a passagem, que andava entre as pedras."
    c07_ine "Dois graus a bombordo. Agora três. Ninguém respira."
    "A quilha raspou uma vez só."
    jump c07_ilha

label c07_ilha:
    "Orun cheirava a louro. A areia era tão branca que doía."
    "Enquanto Pipo amarrava o bote, Salomão já tinha aberto o pergaminho sobre uma pedra e riscava o contorno da praia, com a língua entre os dentes."
    c07_ine "Depressa. Ela não vai ficar aqui para sempre."
    menu:
        "Subir até o templo":
            jump c07_final_templo
        "Encher os barris de água e partir":
            jump c07_final_barris

label c07_final_templo:
    "No templo não havia ouro, só uma parede com os nomes de todos os navios que chegaram ali. O último, ainda fresco, era Garça."
    "Inês passou o polegar na letra inicial. A ilha se mexeu, de leve, como quem se ajeita para dormir."
    return

label c07_final_barris:
    "A água de Orun não acaba no barril. Pipo demorou um mês para perceber, e mais um para ter coragem de contar."
    c07_ine "Então estamos ricos, menino."
    c07_pi "De água, capitã?"
    c07_ine "Pergunte isso a alguém no meio do mar."
    return

label c08_start:
    "Voltei ao conservatório depois de doze anos, para o concerto em memória do maestro Anselmo, que nos deixou na primavera passada."
    "Os azulejos eram os mesmos. Eu é que tinha diminuído."
    "Paula, a violinista que tocaria comigo, ainda não tinha chegado."
    menu:
        "Experimentar o piano do auditório":
            jump c08_auditorio
        "Visitar a sala das partituras":
            jump c08_arquivo

label c08_auditorio:
    "O lá do meio continuava desafinado, com a teimosia de sempre. Toquei umas escalas para o teatro vazio."
    "O zelador parou a vassoura e ouviu até o fim. Foi o meu melhor público em anos."
    jump c08_bastidores

label c08_arquivo:
    "Abri a gaveta do Brahms, e o cheiro de papel velho me levou de volta aos dezenove anos."
    "Naquele inverno, o maestro batia o compasso na minha cadeira com uma colher de chá."
    c08_an "Você toca como quem pede licença, Vera. Entre sem bater."
    "Fechei a gaveta. Doze anos depois, a dedicatória dele ainda estava na primeira folha, e levei a partitura comigo."
    $ c08_achou_partitura = True
    jump c08_bastidores

label c08_bastidores:
    "Encontrei Paula sentada no chão dos bastidores, com o violino largado a um metro dela."
    c08_pa "Não sinto dois dedos da mão esquerda. O médico disse que não volta. Que não volta, Vera."
    "Ela chorava sem som, com a boca aberta, como se faltasse ar."
    c08_pa "Acabou. Eu nunca mais quero pisar num palco."
    jump c08_camarim

label c08_camarim:
    "Paula rodopiava diante do espelho do camarim com o vestido vermelho, rindo do barulho da saia."
    c08_pa "Olha isto! Nasci para usar isto! Mal posso esperar para as luzes acenderem."
    "No palco, os técnicos testavam as luzes. Era hora do último ensaio."
    menu:
        "Ensaiar com ela no palco":
            jump c08_ensaio_geral
        "Ensaiar sozinha, de portas fechadas":
            jump c08_ensaio_so

label c08_ensaio_geral:
    "O produtor queria saber qual peça abriria a noite."
    c08_ver "Depende do que eu tiver coragem de tocar."
    "Paula tamborilou no encosto da cadeira os primeiros compassos de Brahms e esperou."
    if c08_achou_partitura:
        jump c08_noturno

label c08_ensaio_so:
    "Toquei de olhos fechados até errar, e depois toquei o erro de propósito."
    "Ninguém bateu na porta. Agradeci por isso."
    jump c08_noturno

label c08_noturno:
    "Faltava meia hora. Encostei a cabeça na tampa do piano e cochilei."
    c08_an "Ainda pedindo licença?"
    "O maestro mexia o chá com a colher de sempre. A sala era o palco, e o palco era a cozinha da minha infância. Acordei com a campainha do segundo sinal."
    menu:
        "Entrar sem esperar o anúncio":
            jump c08_final_aplauso
        "Pedir um minuto de silêncio ao público":
            jump c08_final_silencio

label c08_final_aplauso:
    "Sentei e toquei antes que a plateia terminasse de tossir. O lá do meio desafinou no lugar certo."
    "O aplauso veio tarde, de uma vez, como chuva. Na primeira fila, alguém tinha deixado uma xícara de chá na poltrona vazia."
    return

label c08_final_silencio:
    "Seiscentas pessoas em silêncio fazem um som parecido com o mar."
    c08_ver "Ele diria que entramos atrasados."
    "Riram, choraram, e eu comecei."
    return

label c09_start:
    "O noturno da serra saiu com sete passageiros e vinte minutos de atraso. Baltazar, o chefe do trem, furava bilhetes como quem assina sentenças."
    "Agnes, aposentada da perícia, tinha prometido à filha que não ia se meter em nada."
    menu:
        "Jantar no vagão-restaurante":
            jump c09_restaurante
        "Procurar a sua cabine":
            jump c09_cabine

label c09_restaurante:
    "O coronel Prado devolveu o chá pela terceira vez."
    c09_cp "Morno! Nesta companhia até o incêndio seria morno!"
    "Na mesa ao lado, uma moça pálida chamada Miriam levava a mão ao peito a cada solavanco."
    c09_mr "É só o coração. Ele não gosta de serra."
    jump c09_corredor

label c09_cabine:
    "A cabine sete era estreita e já tinha dona: uma moça pálida, Miriam, que se desculpou pela confusão e saiu."
    "No banco ficou um vidrinho de gotas para o coração. Agnes o guardou na bolsa para devolver assim que a visse."
    "Pela parede, ouvia-se o coronel Prado reclamar do chá."
    jump c09_corredor

label c09_corredor:
    "Às duas da manhã, Baltazar bateu na porta de Agnes. Segurava o quepe com as duas mãos."
    c09_ba "A senhora entende dessas coisas. É o coronel."
    "Prado estava recostado no leito, com a xícara ainda morna no pires. Agnes fechou-lhe os olhos e puxou o lençol até em cima."
    c09_ag "Ninguém mais toma chá neste trem."
    menu:
        "Revistar o vagão de bagagens":
            jump c09_bagageiro
        "Tomar ar na plataforma":
            jump c09_plataforma

label c09_bagageiro:
    "Na mala do coronel havia um gravador de rolo, com uma etiqueta da véspera. Agnes apertou o botão."
    c09_cp "Se ouvirem isto, é porque ela embarcou. Não confiem na moça. Nem no homem do quepe."
    "A fita estalou e terminou. Agnes deixou o gravador onde estava e fechou a mala."
    jump c09_vagao_leito

label c09_plataforma:
    "Na plataforma, o vento cortava. Baltazar fumava de costas para ela."
    c09_ba "Vinte e dois anos de linha. O coronel mandou demitir meu irmão, sabia?"
    c09_ag "Não sabia. Agora sei."
    jump c09_vagao_leito

label c09_vagao_leito:
    "Um baque no vagão-leito. Miriam tinha caído entre as poltronas, com os lábios roxos."
    "Agnes sustentou a nuca dela e contou doze gotas debaixo da língua. Esperou. A cor foi voltando, devagar."
    c09_mr "A senhora não devia ter me ajudado."
    "O trem começava a descer. Dava tempo de puxar o freio na próxima parada."
    menu:
        "Mandar parar o trem":
            jump c09_estacao
        "Deixar que chegue à capital":
            jump c09_final_capital

label c09_estacao:
    "Parou numa estação sem nome, coberta de neblina. Baltazar mandou descer todo mundo para a contagem."
    "Agnes percorreu a fila com a lanterna do chefe do trem: um padre, duas irmãs, Miriam enrolada na manta. O coronel Prado batia a cinza do charuto no trilho e olhava o relógio."
    c09_ag "Alguém aqui não comprou bilhete para a volta."
    jump c09_final_neblina

label c09_final_neblina:
    "Quando a neblina abriu, o quepe de Baltazar estava pendurado no gancho da plataforma, e Baltazar não estava em parte alguma."
    "Agnes pendurou a lanterna ao lado do quepe. Prometera não se meter, e de certa forma tinha cumprido."
    return

label c09_final_capital:
    "Na capital, Miriam esperou que todos descessem."
    c09_mr "Ele expulsou meus pais da terra deles. Eu só pus açúcar no chá. O açúcar era meu."
    "Agnes chamou o guarda, mas antes lhe comprou um café com leite."
    return

label c09_final_ponte:
    "No meio da ponte, o trem parou por conta própria. Lá embaixo, o rio não se via, só se ouvia."
    c09_ba "Fim da linha, dona Agnes."
    "Ela olhou o relógio. Pela primeira vez em vinte e dois anos, o noturno estava na hora."
    return

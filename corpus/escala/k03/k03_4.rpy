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

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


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

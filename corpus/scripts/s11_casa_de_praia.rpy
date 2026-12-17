define ot = Character("Otávio")
define mi = Character("Mirela")
define ce = Character("Tia Celeste")

label start:
    "Uma semana depois do enterro do pai, Otávio e Mirela abriram a casa de praia. Tinha areia até dentro do açucareiro."
    "Tia Celeste, que morava no chalé dos fundos havia vinte anos, já estava com o café passado."
    ce "Comam primeiro. Dinheiro se discute de barriga cheia."
    ot "Tem um comprador, Mirela. Ele quer resposta."
    menu:
        "Assinar a autorização de venda":
            jump cartorio
        "Deixar o comprador esperando":
            jump varanda

label cartorio:
    "Otávio assinou sem avisar. Mirela soube pelo rapaz do cartório."
    mi "Você não esperou nem as flores murcharem!"
    "Ela jogou a pasta no peito dele. Tremia inteira."
    mi "Não tenho mais irmão. Entendeu? Enterrei dois."
    jump cozinha

label cozinha:
    "Ele passou a noite sentado do lado de fora do quarto dela. Lá pelas quatro, falou com a porta."
    ot "Eu fiz errado. Estou devendo dinheiro e tive vergonha de contar. Me perdoa."
    "A porta demorou, mas abriu. Conversaram até clarear, e ele rasgou a autorização na frente dela."
    "De manhã Mirela fritou dois ovos e deu a ele o de gema inteira."
    jump mare

label varanda:
    "Ficaram na varanda contando barcos, que era o que o pai fazia quando não queria decidir alguma coisa."
    mi "Ele ia deixar a casa cair antes de vender."
    ot "Ia. E ia dizer que o problema era a maresia."
    "Riram baixo, os dois, sem olhar um para o outro."
    jump mare

label mare:
    "Naquela semana, tia Celeste embrulhou as panelas em jornal, deu o gato à vizinha e entregou o chalé ao novo inquilino."
    ce "A Lígia já pintou o quarto para mim. Amarelo. Recife é quente demais para amarelo, mas vá dizer isso a ela."
    "O ônibus das seis parou na estrada. Ela beijou a testa de cada um e subiu sem olhar para o mar."
    menu:
        "Consertar o telhado":
            jump telhado
        "Mexer nas coisas do pai":
            jump sotao

label telhado:
    "Trocaram quarenta telhas. Otávio descobriu que tinha medo de altura na vigésima."
    mi "Desce daí, eu termino. Você segura a escada e me elogia."
    "No fim da tarde, choveu. Só uma goteira. Consideraram vitória."
    jump sala

label sotao:
    "Num baú, embaixo das redes, Mirela achou um maço de cartas. Outra mulher, outra cidade, um menino chamado Davi."
    "Leu todas em pé. Depois rasgou uma por uma, soluçando, com as mãos cheias de papel picado."
    mi "Quarenta anos de mentira. Eu tenho nojo dele, Otávio. Nojo. Não fala o nome desse homem perto de mim."
    jump sala

label sala:
    "Mirela veio cantarolando da cozinha com uma garrafa de vinho. Deu um beijo no retrato do pai e o endireitou na parede."
    mi "Ao melhor pai que alguém já teve! Anda, Otávio, levanta esse copo."
    "Beberam olhando a maré. Faltava decidir o que fazer com a casa."
    menu:
        "Ficar com ela":
            jump final_rede
        "Vender, de comum acordo":
            jump final_placa

label final_rede:
    "Em dezembro penduraram a rede nova, e a casa encheu de gente."
    "Tia Celeste passou o café, reclamou do pó e distribuiu as canecas, uma para cada mão estendida."
    ot "O mar está subindo. Daqui a cem anos, isso aqui é peixe."
    mi "Então senta logo."
    return

label final_placa:
    "A placa de vendida ficou torta, e nenhum dos dois quis arrumar."
    "Mirela encheu um vidro com areia do açucareiro. Otávio trancou a porta e, por costume, escondeu a chave embaixo do vaso."
    return

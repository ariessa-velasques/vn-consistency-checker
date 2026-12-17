define co = Character("Cora")
define fu = Character("Fuligem")
define bu = Character("Burgomestre")
default tem_sino = False

label start:
    "Em Pedra Alta, o forno da padaria apagou no mesmo dia em que um dragão se mudou para o morro."
    bu "Coincidência nenhuma. Ele roubou o nosso fogo!"
    "Cora, que acordava às três para fazer pão, achou que valia perguntar ao dragão."
    menu:
        "Passar no ferreiro antes de subir":
            jump ferreiro
        "Subir o morro agora mesmo":
            jump morro

label ferreiro:
    "O ferreiro não tinha espada que prestasse, mas tinha um sino de cobre."
    "Dizia que dragão respeita visita que se anuncia. Cora pendurou o sino na cintura."
    $ tem_sino = True
    jump morro

label morro:
    "O morro cheirava a enxofre e, estranhamente, a canela. Diante da gruta, o chão estava varrido."
    co "Dragão caprichoso. Já é mais do que posso dizer do burgomestre."
    if tem_sino:
        jump visita
    else:
        jump susto

label visita:
    "Cora balançou o sino. O som correu pela gruta e voltou acompanhado de passos enormes."
    fu "Visita! Com sino! Entre, entre, não repare na bagunça."
    jump gruta

label susto:
    "Cora tropeçou num balde, o balde rolou, e um jato de fogo passou a um palmo do chapéu dela."
    fu "Perdão! Perdão! Achei que fosse um cavaleiro. Eles nunca batem."
    "O dragão ofereceu um banquinho, com tanta vergonha que Cora acabou aceitando."
    jump gruta

label gruta:
    "Ele se chamava Fuligem. Tinha trezentos anos, medo de gansos e um tabuleiro de biscoitos queimados."
    fu "Eu não roubei fogo nenhum. A sua chaminé entupiu com um ninho. Vi daqui de cima."
    co "E os biscoitos?"
    fu "Estou aprendendo."
    menu:
        "Convidar o dragão para a padaria":
            jump final_padaria
        "Oferecer aulas na gruta":
            jump final_gruta

label final_padaria:
    "Tiraram o ninho com cuidado e o puseram na macieira. O forno acendeu com um espirro de Fuligem."
    bu "Isso é permitido?"
    co "Prove o pão e depois me diga."
    "O burgomestre provou. Nunca mais tocou no assunto."
    return

label final_gruta:
    "O ninho saiu da chaminé naquela tarde, e toda terça Cora subia o morro com um avental extra, costurado com três lençóis."
    "Na quinta terça, os biscoitos saíram dourados. Fuligem chorou de alegria e apagou o fogo sem querer."
    co "Acontece. De novo, do começo."
    return

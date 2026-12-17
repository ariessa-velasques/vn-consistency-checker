define li = Character("Lia")
define du = Character("Duda")
define zu = Character("Vó Zulmira")

label start:
    "Enterramos a vó Zulmira em junho. Em agosto, minha mãe pediu que eu e a Duda dormíssemos na casa para encaixotar as coisas."
    "Na primeira noite, às três e treze, os passos recomeçaram no andar de cima."
    du "Lia. Me diz que é o encanamento."
    menu:
        "Subir até o sótão":
            jump sotao
        "Ficar na cozinha com a luz acesa":
            jump cozinha

label sotao:
    "Não havia ninguém, só poeira e um baú aberto que eu jurava ter visto fechado."
    "Em cima das mantas estava a medalha de São Bento da vó, de prata, ainda com o cordão."
    "Passei o cordão pelo pescoço. O metal estava morno."
    jump corredor

label cozinha:
    "Duda fez chá e nenhuma das duas bebeu. O relógio da parede fazia tique-taque, mas os ponteiros não saíam do lugar."
    li "Se a gente não olhar, não tem nada lá."
    "Alguma coisa arrastou uma cadeira no quarto da vó."
    jump corredor

label corredor:
    "Ela estava no fim do corredor, de camisola, com as tranças soltas. Os pés não encostavam no assoalho, e dava para ver o papel de parede através dela."
    zu "Vocês deixaram a porta da escada aberta, meninas."
    "Duda apertou meu braço até doer."
    menu:
        "Responder":
            jump conversa
        "Correr para os fundos":
            jump porta_fundos

label conversa:
    li "Vó... a senhora sabe que morreu?"
    zu "Sei, minha filha. Fui a única desta casa que aceitou."
    "Ela apontou para o chão, para baixo do chão, e foi sumindo a começar pelas mãos."
    zu "Aquele lá embaixo não aceitou ainda."
    jump escada

label porta_fundos:
    "A porta dos fundos estava emperrada. Do lado de fora, o varal balançava sem vento."
    du "A janela da área é baixa. Dá para pular."
    menu:
        "Pular a janela":
            jump quintal_de_tras
        "Voltar pelo corredor":
            jump escada

label escada:
    "A escada do porão cheirava a terra molhada. Alguém subia. Contei os degraus: faltavam quatro."
    "Ergui a prata benta na altura do rosto e rezei o pedaço da oração que eu lembrava."
    "A coisa parou. Encostou a testa do outro lado da medalha, quase com carinho, e esperou."
    menu:
        "Recuar até a saída da frente":
            jump quintal
        "Descer":
            jump final_porao

label quintal:
    "Amanhecemos sentadas na grama, com as costas no muro."
    du "A gente diz que foi o encanamento."
    "Na janela do sótão, alguém fechou a cortina com cuidado, como se faz em quarto de criança."
    return

label final_porao:
    "Desci os quatro degraus que faltavam. Lá embaixo havia uma cadeira, e a cadeira era do meu tamanho."
    "Duda ainda chama o meu nome, de vez em quando. Eu respondo. Ela diz que é o encanamento."
    return

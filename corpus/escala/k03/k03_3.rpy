define c01_li = Character("Lia")
define c01_du = Character("Duda")
define c01_zu = Character("Vó Zulmira")
define c02_s = Character("Sofia")
define c02_he = Character("Henrique")
define c02_jl = Character("Júlio")
define c02_pm = Character("Professora Marta")
define c03_no = Character("Norma")
define c03_ir = Character("Irene")
define c03_le = Character("Leônidas")
define c03_vi = Character("Vigia")
default c03_chamou_reforco = False

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


label c01_start:
    "Enterramos a vó Zulmira em junho. Em agosto, minha mãe pediu que eu e a Duda dormíssemos na casa para encaixotar as coisas."
    "Na primeira noite, às três e treze, os passos recomeçaram no andar de cima."
    c01_du "Lia. Me diz que é o encanamento."
    menu:
        "Subir até o sótão":
            jump c01_sotao
        "Ficar na cozinha com a luz acesa":
            jump c01_cozinha

label c01_sotao:
    "Não havia ninguém, só poeira e um baú aberto que eu jurava ter visto fechado."
    "Em cima das mantas estava a medalha de São Bento da vó, de prata, ainda com o cordão."
    "Passei o cordão pelo pescoço. O metal estava morno."
    jump c01_corredor

label c01_cozinha:
    "Duda fez chá e nenhuma das duas bebeu. O relógio da parede fazia tique-taque, mas os ponteiros não saíam do lugar."
    c01_li "Se a gente não olhar, não tem nada lá."
    "Alguma coisa arrastou uma cadeira no quarto da vó."
    jump c01_corredor

label c01_corredor:
    "Ela estava no fim do corredor, de camisola, com as tranças soltas. Os pés não encostavam no assoalho, e dava para ver o papel de parede através dela."
    c01_zu "Vocês deixaram a porta da escada aberta, meninas."
    "Duda apertou meu braço até doer."
    menu:
        "Responder":
            jump c01_conversa
        "Correr para os fundos":
            jump c01_porta_fundos

label c01_conversa:
    c01_li "Vó... a senhora sabe que morreu?"
    c01_zu "Sei, minha filha. Fui a única desta casa que aceitou."
    "Ela apontou para o chão, para baixo do chão, e foi sumindo a começar pelas mãos."
    c01_zu "Aquele lá embaixo não aceitou ainda."
    jump c01_escada

label c01_porta_fundos:
    "A porta dos fundos estava emperrada. Do lado de fora, o varal balançava sem vento."
    c01_du "A janela da área é baixa. Dá para pular."
    menu:
        "Pular a janela":
            jump c01_quintal_de_tras
        "Voltar pelo corredor":
            jump c01_escada

label c01_escada:
    "A escada do porão cheirava a terra molhada. Alguém subia. Contei os degraus: faltavam quatro."
    "Ergui a prata benta na altura do rosto e rezei o pedaço da oração que eu lembrava."
    "A coisa parou. Encostou a testa do outro lado da medalha, quase com carinho, e esperou."
    menu:
        "Recuar até a saída da frente":
            jump c01_quintal
        "Descer":
            jump c01_final_porao

label c01_quintal:
    "Amanhecemos sentadas na grama, com as costas no muro."
    c01_du "A gente diz que foi o encanamento."
    "Na janela do sótão, alguém fechou a cortina com cuidado, como se faz em quarto de criança."
    return

label c01_final_porao:
    "Desci os quatro degraus que faltavam. Lá embaixo havia uma cadeira, e a cadeira era do meu tamanho."
    "Duda ainda chama o meu nome, de vez em quando. Eu respondo. Ela diz que é o encanamento."
    return

label c02_start:
    "Faltavam nove dias para o festival das lanternas quando Henrique me mostrou o e-mail: vaga no colégio técnico de Curitiba, começando na segunda."
    c02_he "Eu não respondi ainda. Queria saber o que você acha."
    "Atrás dele, metade da turma colava papel de seda nos dedos."
    menu:
        "Pedir que ele fique":
            jump c02_terraco
        "Dizer que ele tem que ir":
            jump c02_rodoviaria

label c02_terraco:
    c02_s "É egoísta o que eu vou dizer. Fica."
    "No terraço ventava tanto que ele teve de se aproximar para ouvir."
    c02_he "Então eu fico. Já tinha meio que decidido, na verdade."
    jump c02_barraca

label c02_rodoviaria:
    c02_s "Você fala de robô desde o sexto ano. Vai, ué."
    "No domingo ele despachou duas malas e a caixa de ferramentas do avô. A mãe dele ia depois, quando vendesse a casa."
    "O ônibus saiu com onze minutos de atraso. Foram os onze minutos em que nenhum de nós achou o que dizer."
    jump c02_barraca

label c02_barraca:
    "Na semana do festival, a nossa barraca ainda era quatro bambus e uma boa intenção."
    c02_jl "Preciso de alguém nos doces. Encomendei vinte quilos de amendoim."
    c02_pm "E eu preciso de alguém no palco, ou a peça vai acontecer no escuro."
    menu:
        "Ajudar o Júlio na cozinha":
            jump c02_cozinha_escola
        "Ajudar a professora no palco":
            jump c02_palco

label c02_cozinha_escola:
    "Eu só olhei o celular por um minuto. Quando virei, a panela inteira de pé de moleque era carvão."
    c02_jl "Era a última! Eu fiquei duas noites sem dormir por causa disso!"
    "Ele jogou o avental na pia. Estava chorando de raiva."
    c02_jl "Sai daqui, Sofia. Some. Estou falando sério, não quero te ver na minha frente."
    jump c02_fogueira

label c02_palco:
    "Passei a tarde em cima de uma escada, trocando gelatina vermelha por azul."
    c02_pm "Um pouco mais para a esquerda. A outra esquerda."
    "Lá embaixo, Júlio atravessou o pátio equilibrando três bandejas e fez uma reverência sem derrubar nada."
    jump c02_fogueira

label c02_fogueira:
    "Lá fora, a fogueira já estalava. Júlio abriu espaço no banco, passou o braço pelos meus ombros e encheu minha mão de amendoim."
    c02_jl "Melhor dupla desta escola. Quem discordar paga a próxima rodada!"
    "Alguém começou a distribuir as lanternas, uma para cada um. Era a hora de soltar a minha ou de sumir de fininho."
    menu:
        "Ir até o rio soltar a lanterna":
            jump c02_lanternas
        "Voltar para a sala vazia":
            jump c02_sala_vazia

label c02_lanternas:
    "Na beira do rio, o barro engolia os sapatos. Henrique segurou a armação enquanto eu acendia o pavio, e o papel se encheu de luz."
    c02_he "Faz um pedido. Rápido, que está esquentando."
    "Soltamos juntos. Fiquei vendo até não saber qual das luzes era a nossa."
    return

label c02_sala_vazia:
    "Na sala, sobrou um pedaço de seda amarela no chão. Dobrei um barquinho, por falta de ideia melhor."
    "Pela janela, o céu se encheu de pontinhos. Contei até sessenta e parei, porque sessenta já era bastante."
    return

label c03_start:
    "O carro do empresário Leônidas Bastos despencou do píer na sexta. No domingo, enterraram um caixão lacrado."
    "Na segunda, o caso caiu na mesa da inspetora Norma, com o bilhete nervoso de uma seguradora grampeado em cima."
    menu:
        "Ir ao cemitério":
            jump c03_cemiterio
        "Ir ao escritório da firma":
            jump c03_escritorio

label c03_cemiterio:
    "Irene, a secretária, era a única visita. Trazia flores de plástico."
    c03_ir "Ele tinha alergia às outras."
    c03_no "A senhora parece cansada."
    c03_ir "Ele só descansava no barco, inspetora. Lá na marina do Tamarindo, vaga doze. Agora descansa aqui."
    jump c03_marina

label c03_escritorio:
    "Haviam esvaziado as gavetas com pressa, e a pressa esquece coisas. No fundo da terceira, um recibo da marina do Tamarindo."
    "Aluguel da vaga doze, pago em dinheiro, com data de sábado. Um dia depois do acidente."
    c03_no "Para um morto, é bem pontual."
    "Ela dobrou o recibo e o guardou na carteira."
    jump c03_marina

label c03_marina:
    "O vigia da marina não gostava de perguntas nem de polícia."
    c03_vi "Vaga doze? Não sei de nada. Está vazia faz mês."
    "Norma alisou no balcão o papel carimbado, com a data virada para ele. O homem leu duas vezes e coçou a nuca."
    c03_vi "Pode ser que tenha gente dormindo lá."
    menu:
        "Pedir uma viatura pelo rádio":
            $ c03_chamou_reforco = True
            "A central prometeu quinze minutos. Norma deu dez."
            jump c03_barco
        "Ir sozinha":
            jump c03_barco

label c03_barco:
    "Na cabine, um homem de barba por fazer fritava ovos. Era o mesmo rosto da foto do obituário."
    c03_le "Eu não estava no carro. Soltei o freio e fiquei olhando. O caixão tem areia e duas listas telefônicas."
    c03_le "Iam me matar de verdade, inspetora. Achei melhor me adiantar."
    if c03_chamou_reforco:
        jump c03_delegacia
    else:
        jump c03_conves

label c03_delegacia:
    "A viatura chegou antes de os ovos esfriarem. Na delegacia, Leônidas pediu papel e escreveu durante quatro horas."
    "Nomes, contas, datas. O escrivão foi buscar café duas vezes e esqueceu de beber."
    jump c03_final_manchete

label c03_conves:
    "Conversaram no convés, com a cidade acesa do outro lado da baía."
    c03_le "Se a senhora me prender, não chego vivo ao julgamento."
    "Norma acreditou nele. Era a parte ruim."
    menu:
        "Levá-lo mesmo assim":
            jump c03_final_manchete
        "Desamarrar o barco":
            jump c03_final_fuga

label c03_final_manchete:
    "O jornal de quinta trouxe na capa: MORTO DEPÕE E DERRUBA TRÊS."
    "Norma recortou a página, grampeou no processo e, pela primeira vez no mês, foi almoçar sentada."
    return

label c03_final_fuga:
    "A corda caiu na água sem fazer barulho."
    c03_no "Vaga doze. Vazia faz mês."
    c03_vi "Foi o que eu disse."
    return

label c03_final_irene:
    "Irene esperava na plataforma com duas passagens e um vestido amarelo."
    c03_no "Bonito. A senhora não usa luto?"
    c03_ir "Só usei pelo tempo do contrato."
    "Ela estendeu os pulsos antes que Norma pedisse."
    return

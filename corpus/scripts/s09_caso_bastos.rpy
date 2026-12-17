define no = Character("Norma")
define ir = Character("Irene")
define le = Character("Leônidas")
define vi = Character("Vigia")
default chamou_reforco = False

label start:
    "O carro do empresário Leônidas Bastos despencou do píer na sexta. No domingo, enterraram um caixão lacrado."
    "Na segunda, o caso caiu na mesa da inspetora Norma, com o bilhete nervoso de uma seguradora grampeado em cima."
    menu:
        "Ir ao cemitério":
            jump cemiterio
        "Ir ao escritório da firma":
            jump escritorio

label cemiterio:
    "Irene, a secretária, era a única visita. Trazia flores de plástico."
    ir "Ele tinha alergia às outras."
    no "A senhora parece cansada."
    ir "Ele só descansava no barco, inspetora. Lá na marina do Tamarindo, vaga doze. Agora descansa aqui."
    jump marina

label escritorio:
    "Haviam esvaziado as gavetas com pressa, e a pressa esquece coisas. No fundo da terceira, um recibo da marina do Tamarindo."
    "Aluguel da vaga doze, pago em dinheiro, com data de sábado. Um dia depois do acidente."
    no "Para um morto, é bem pontual."
    "Ela dobrou o recibo e o guardou na carteira."
    jump marina

label marina:
    "O vigia da marina não gostava de perguntas nem de polícia."
    vi "Vaga doze? Não sei de nada. Está vazia faz mês."
    "Norma alisou no balcão o papel carimbado, com a data virada para ele. O homem leu duas vezes e coçou a nuca."
    vi "Pode ser que tenha gente dormindo lá."
    menu:
        "Pedir uma viatura pelo rádio":
            $ chamou_reforco = True
            "A central prometeu quinze minutos. Norma deu dez."
            jump barco
        "Ir sozinha":
            jump barco

label barco:
    "Na cabine, um homem de barba por fazer fritava ovos. Era o mesmo rosto da foto do obituário."
    le "Eu não estava no carro. Soltei o freio e fiquei olhando. O caixão tem areia e duas listas telefônicas."
    le "Iam me matar de verdade, inspetora. Achei melhor me adiantar."
    if chamou_reforco:
        jump delegacia
    else:
        jump conves

label delegacia:
    "A viatura chegou antes de os ovos esfriarem. Na delegacia, Leônidas pediu papel e escreveu durante quatro horas."
    "Nomes, contas, datas. O escrivão foi buscar café duas vezes e esqueceu de beber."
    jump final_manchete

label conves:
    "Conversaram no convés, com a cidade acesa do outro lado da baía."
    le "Se a senhora me prender, não chego vivo ao julgamento."
    "Norma acreditou nele. Era a parte ruim."
    menu:
        "Levá-lo mesmo assim":
            jump final_manchete
        "Desamarrar o barco":
            jump final_fuga

label final_manchete:
    "O jornal de quinta trouxe na capa: MORTO DEPÕE E DERRUBA TRÊS."
    "Norma recortou a página, grampeou no processo e, pela primeira vez no mês, foi almoçar sentada."
    return

label final_fuga:
    "A corda caiu na água sem fazer barulho."
    no "Vaga doze. Vazia faz mês."
    vi "Foi o que eu disse."
    return

label final_irene:
    "Irene esperava na plataforma com duas passagens e um vestido amarelo."
    no "Bonito. A senhora não usa luto?"
    ir "Só usei pelo tempo do contrato."
    "Ela estendeu os pulsos antes que Norma pedisse."
    return

define s = Character("Sofia")
define he = Character("Henrique")
define jl = Character("Júlio")
define pm = Character("Professora Marta")

label start:
    "Faltavam nove dias para o festival das lanternas quando Henrique me mostrou o e-mail: vaga no colégio técnico de Curitiba, começando na segunda."
    he "Eu não respondi ainda. Queria saber o que você acha."
    "Atrás dele, metade da turma colava papel de seda nos dedos."
    menu:
        "Pedir que ele fique":
            jump terraco
        "Dizer que ele tem que ir":
            jump rodoviaria

label terraco:
    s "É egoísta o que eu vou dizer. Fica."
    "No terraço ventava tanto que ele teve de se aproximar para ouvir."
    he "Então eu fico. Já tinha meio que decidido, na verdade."
    jump barraca

label rodoviaria:
    s "Você fala de robô desde o sexto ano. Vai, ué."
    "No domingo ele despachou duas malas e a caixa de ferramentas do avô. A mãe dele ia depois, quando vendesse a casa."
    "O ônibus saiu com onze minutos de atraso. Foram os onze minutos em que nenhum de nós achou o que dizer."
    jump barraca

label barraca:
    "Na semana do festival, a nossa barraca ainda era quatro bambus e uma boa intenção."
    jl "Preciso de alguém nos doces. Encomendei vinte quilos de amendoim."
    pm "E eu preciso de alguém no palco, ou a peça vai acontecer no escuro."
    menu:
        "Ajudar o Júlio na cozinha":
            jump cozinha_escola
        "Ajudar a professora no palco":
            jump palco

label cozinha_escola:
    "Eu só olhei o celular por um minuto. Quando virei, a panela inteira de pé de moleque era carvão."
    jl "Era a última! Eu fiquei duas noites sem dormir por causa disso!"
    "Ele jogou o avental na pia. Estava chorando de raiva."
    jl "Sai daqui, Sofia. Some. Estou falando sério, não quero te ver na minha frente."
    jump fogueira

label palco:
    "Passei a tarde em cima de uma escada, trocando gelatina vermelha por azul."
    pm "Um pouco mais para a esquerda. A outra esquerda."
    "Lá embaixo, Júlio atravessou o pátio equilibrando três bandejas e fez uma reverência sem derrubar nada."
    jump fogueira

label fogueira:
    "Lá fora, a fogueira já estalava. Júlio abriu espaço no banco, passou o braço pelos meus ombros e encheu minha mão de amendoim."
    jl "Melhor dupla desta escola. Quem discordar paga a próxima rodada!"
    "Alguém começou a distribuir as lanternas, uma para cada um. Era a hora de soltar a minha ou de sumir de fininho."
    menu:
        "Ir até o rio soltar a lanterna":
            jump lanternas
        "Voltar para a sala vazia":
            jump sala_vazia

label lanternas:
    "Na beira do rio, o barro engolia os sapatos. Henrique segurou a armação enquanto eu acendia o pavio, e o papel se encheu de luz."
    he "Faz um pedido. Rápido, que está esquentando."
    "Soltamos juntos. Fiquei vendo até não saber qual das luzes era a nossa."
    return

label sala_vazia:
    "Na sala, sobrou um pedaço de seda amarela no chão. Dobrei um barquinho, por falta de ideia melhor."
    "Pela janela, o céu se encheu de pontinhos. Contei até sessenta e parei, porque sessenta já era bastante."
    return

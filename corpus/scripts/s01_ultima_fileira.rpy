define n = Character("Nina")
define c = Character("Caio")
define b = Character("Bia")
default sentou_junto = False

label start:
    "Primeiro dia do terceiro ano e o ventilador da sala já tinha desistido de funcionar."
    "Bia me acenava da janela, guardando lugar. Na última fileira, o aluno novo lia um mangá de cabeça baixa."
    b "Nina, corre, senão a Jaque rouba a sua cadeira!"
    menu:
        "Sentar na última fileira, do lado do novato":
            $ sentou_junto = True
            jump intervalo
        "Sentar com a Bia, como sempre":
            jump biblioteca

label intervalo:
    "Ele se chamava Caio e dividiu o pão de queijo comigo sem eu pedir."
    c "Vim de Uberaba. Não conheço ninguém e já perdi metade da matéria de química."
    n "Todo mundo perdeu metade da matéria de química, relaxa."
    menu:
        "Emprestar meu caderno de química":
            $ emprestou_caderno = True
            "Ele folheou as páginas com cuidado, como se fossem de vidro."
            jump ensaio
        "Dizer que também preciso estudar":
            c "Justo. Eu copio do quadro."
            jump ensaio

label biblioteca:
    "Passamos o recreio escondidas entre as estantes, porque a Bia queria fofocar sem plateia."
    b "O novato se inscreveu no teatro. Caio, o nome dele. Você também vai, né?"
    n "Vou, mas só se for para cuidar do cenário."
    jump ensaio

label ensaio:
    "No ensaio, Caio leu a primeira fala e o auditório ficou quieto. Ele era bom. Bom demais para a timidez que tinha."
    "Nas semanas seguintes ele me contou, aos pedaços, que aquele palco era a única coisa boa da mudança."
    "Um dia a professora me puxou para o canto e perguntou quem devia ficar com o papel principal. Eu disse o nome do Igor. Nem sei por quê. Medo, talvez."
    jump despedida

label despedida:
    "Na sexta, Bia apareceu com os olhos inchados. O pai tinha sido transferido e a família inteira ia morar em Manaus."
    b "O caminhão já levou tudo. Só falta a gente."
    "Fiquei na calçada até o carro deles virar a esquina e a rua ficar grande demais."
    menu:
        "Contar ao Caio o que eu disse à professora":
            jump corredor
        "Guardar isso para mim e me enfiar nos estudos":
            jump provas

label corredor:
    n "Fui eu. Eu falei para ela dar o papel ao Igor."
    "Caio demorou a responder. Quando respondeu, a voz saiu tremendo."
    c "Eu contei para você o quanto aquilo importava. Só para você."
    c "Não me procura mais. Sério. Eu não quero nem ouvir a sua voz."
    "Ele foi embora esmagando o roteiro na mão."
    jump patio

label provas:
    "Novembro virou uma pilha de simulados. Eu e Caio trocávamos respostas pelo vidro da cantina."
    c "Se cair estequiometria, eu fujo para o mato."
    "Eu ri, e o segredo continuou onde estava."
    jump patio

label patio:
    "O grêmio tinha ligado a caixa de som no pátio, e o chão tremia."
    "Caio veio correndo na minha direção, me pegou pelas mãos e me girou até eu ficar tonta."
    c "Nina! Estava te procurando. Essa música é a nossa cara, vem!"
    if sentou_junto:
        jump formatura
    else:
        jump final_quieto

label formatura:
    "A beca pinicava e o capelo não parava na minha cabeça. Bia prendeu tudo com dois grampos e me virou para o espelho."
    b "Pronto. Agora parece gente formada."
    "Lá de fora, Caio gritou nossos nomes. Saímos as duas tropeçando na barra da roupa."
    return

label final_quieto:
    "Não fui à festa de formatura. Na última tarde, fiquei na sala vazia, escutando o som que vinha do pátio."
    "Alguém tinha riscado um coração na carteira da última fileira. Passei o dedo por cima e apaguei a luz."
    return

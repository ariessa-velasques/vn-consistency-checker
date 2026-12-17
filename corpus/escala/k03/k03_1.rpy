define c01_n = Character("Nina")
define c01_c = Character("Caio")
define c01_b = Character("Bia")
default c01_sentou_junto = False
define c02_h = Character("Helena")
define c02_cl = Character("Clarice")
define c02_o = Character("Osvaldo")
define c02_t = Character("Dr. Tito")
default c02_viu_frasco = False
define c03_i = Character("Iara")
define c03_br = Character("Bram")
define c03_mo = Character("Moira")

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


label c01_start:
    "Primeiro dia do terceiro ano e o ventilador da sala já tinha desistido de funcionar."
    "Bia me acenava da janela, guardando lugar. Na última fileira, o aluno novo lia um mangá de cabeça baixa."
    c01_b "Nina, corre, senão a Jaque rouba a sua cadeira!"
    menu:
        "Sentar na última fileira, do lado do novato":
            $ c01_sentou_junto = True
            jump c01_intervalo
        "Sentar com a Bia, como sempre":
            jump c01_biblioteca

label c01_intervalo:
    "Ele se chamava Caio e dividiu o pão de queijo comigo sem eu pedir."
    c01_c "Vim de Uberaba. Não conheço ninguém e já perdi metade da matéria de química."
    c01_n "Todo mundo perdeu metade da matéria de química, relaxa."
    menu:
        "Emprestar meu caderno de química":
            $ c01_emprestou_caderno = True
            "Ele folheou as páginas com cuidado, como se fossem de vidro."
            jump c01_ensaio
        "Dizer que também preciso estudar":
            c01_c "Justo. Eu copio do quadro."
            jump c01_ensaio

label c01_biblioteca:
    "Passamos o recreio escondidas entre as estantes, porque a Bia queria fofocar sem plateia."
    c01_b "O novato se inscreveu no teatro. Caio, o nome dele. Você também vai, né?"
    c01_n "Vou, mas só se for para cuidar do cenário."
    jump c01_ensaio

label c01_ensaio:
    "No ensaio, Caio leu a primeira fala e o auditório ficou quieto. Ele era bom. Bom demais para a timidez que tinha."
    "Nas semanas seguintes ele me contou, aos pedaços, que aquele palco era a única coisa boa da mudança."
    "Um dia a professora me puxou para o canto e perguntou quem devia ficar com o papel principal. Eu disse o nome do Igor. Nem sei por quê. Medo, talvez."
    jump c01_despedida

label c01_despedida:
    "Na sexta, Bia apareceu com os olhos inchados. O pai tinha sido transferido e a família inteira ia morar em Manaus."
    c01_b "O caminhão já levou tudo. Só falta a gente."
    "Fiquei na calçada até o carro deles virar a esquina e a rua ficar grande demais."
    menu:
        "Contar ao Caio o que eu disse à professora":
            jump c01_corredor
        "Guardar isso para mim e me enfiar nos estudos":
            jump c01_provas

label c01_corredor:
    c01_n "Fui eu. Eu falei para ela dar o papel ao Igor."
    "Caio demorou a responder. Quando respondeu, a voz saiu tremendo."
    c01_c "Eu contei para você o quanto aquilo importava. Só para você."
    c01_c "Não me procura mais. Sério. Eu não quero nem ouvir a sua voz."
    "Ele foi embora esmagando o roteiro na mão."
    jump c01_patio

label c01_provas:
    "Novembro virou uma pilha de simulados. Eu e Caio trocávamos respostas pelo vidro da cantina."
    c01_c "Se cair estequiometria, eu fujo para o mato."
    "Eu ri, e o segredo continuou onde estava."
    jump c01_patio

label c01_patio:
    "O grêmio tinha ligado a caixa de som no pátio, e o chão tremia."
    "Caio veio correndo na minha direção, me pegou pelas mãos e me girou até eu ficar tonta."
    c01_c "Nina! Estava te procurando. Essa música é a nossa cara, vem!"
    if c01_sentou_junto:
        jump c01_formatura
    else:
        jump c01_final_quieto

label c01_formatura:
    "A beca pinicava e o capelo não parava na minha cabeça. Bia prendeu tudo com dois grampos e me virou para o espelho."
    c01_b "Pronto. Agora parece gente formada."
    "Lá de fora, Caio gritou nossos nomes. Saímos as duas tropeçando na barra da roupa."
    return

label c01_final_quieto:
    "Não fui à festa de formatura. Na última tarde, fiquei na sala vazia, escutando o som que vinha do pátio."
    "Alguém tinha riscado um coração na carteira da última fileira. Passei o dedo por cima e apaguei a luz."
    return

label c02_start:
    "Chovia de lado quando Helena bateu à porta do casarão. Quem atendeu foi Osvaldo, o mordomo que a tinha contratado por telefone."
    c02_o "Obrigado por vir, detetive. O patrão não morreu do coração. Ponho a mão no fogo."
    "Do corredor dava para ver duas portas entreabertas."
    menu:
        "Falar com a viúva na sala":
            jump c02_sala
        "Examinar o escritório do falecido":
            jump c02_escritorio

label c02_sala:
    c02_cl "Detetive? O Osvaldo e as suas ideias."
    "Clarice Vilhena girava a aliança no dedo. Depois de um silêncio, tirou do colo uma chavinha de prata."
    c02_cl "Augusto a usava no pescoço. Nunca soube o que abre. Fique com ela, se isso encerra o assunto."
    "Helena guardou a chave no bolso do casaco."
    jump c02_jantar

label c02_escritorio:
    "O escritório cheirava a charuto e cera. Atrás do retrato de um bisavô carrancudo havia um cofre embutido, trancado."
    "Helena encostou o ouvido no metal, por hábito. Nada. Anotou a marca e recolocou o quadro."
    c02_o "A senhora é esperada à mesa, detetive."
    jump c02_jantar

label c02_jantar:
    "Eram quatro à mesa: Clarice, o doutor Tito, Helena e, por insistência dela, o próprio Osvaldo."
    c02_o "Um brinde ao patrão, então."
    "Ele bebeu, franziu a testa e tombou por cima da toalha, levando a sopeira junto."
    c02_t "Não há pulso. Está morto. Sinto muito."
    menu:
        "Seguir o doutor até a varanda":
            jump c02_varanda
        "Dar uma olhada na cozinha":
            jump c02_cozinha

label c02_varanda:
    "Tito acendia um cigarro atrás do outro, e nenhum chegava ao fim."
    c02_t "Eu assinei o atestado do Augusto. Se a senhora desconfia daquilo, desconfia de mim."
    c02_h "Ainda estou escolhendo, doutor."
    jump c02_cofre

label c02_cozinha:
    "No lixo, embaixo das cascas de batata, um vidrinho sem rótulo. O cheiro de amêndoas não deixava dúvida."
    $ c02_viu_frasco = True
    "Helena embrulhou o frasco num guardanapo e o guardou na bolsa."
    jump c02_cofre

label c02_cofre:
    "A casa dormia, ou fingia. No escritório, atrás do retrato do bisavô, a porta de aço esperava."
    "Helena tirou a chavinha do bolso. Duas voltas e o cofre cedeu."
    "Lá dentro, promissórias assinadas por Tito e um testamento que deixava Clarice sem um centavo."
    menu:
        "Confrontar o doutor com o vidro da cozinha" if c02_viu_frasco:
            jump c02_final_tito
        "Acordar a viúva e ler o testamento em voz alta":
            jump c02_final_clarice

label c02_final_tito:
    "Helena pôs o frasco sobre a mesa do café, entre a manteiga e a geleia."
    c02_h "Saiu da sua maleta, doutor. Ficou a marca redonda no forro, do tamanho exato."
    "Tito olhou para a janela, mediu a distância até o portão e acabou por se sentar."
    c02_t "Posso terminar o café?"
    return

label c02_final_clarice:
    "Clarice ouviu o testamento até o fim e só então pediu um casaco."
    c02_cl "Trinta anos naquela mesa, detetive. Trinta. Achei que merecia ao menos as cadeiras."
    "A viatura parou diante da escadaria. Osvaldo abriu o guarda-chuva e acompanhou a patroa até o carro, desviando das poças."
    return

label c03_start:
    "Os tambores do usurpador já se ouviam do vale quando Iara e Bram chegaram ao rio."
    c03_br "São trinta cavaleiros, alteza. Talvez quarenta."
    "De um lado, a velha ponte de cordas. Do outro, a trilha do desfiladeiro, que ninguém usava desde o degelo."
    menu:
        "Cruzar a ponte e cortar as cordas":
            jump c03_ponte
        "Arriscar o desfiladeiro":
            jump c03_desfiladeiro

label c03_ponte:
    "Iara já pisava a outra margem quando percebeu que ele não vinha atrás."
    c03_br "Alguém precisa cortar deste lado."
    "A espada desceu uma vez só. A ponte foi embora com os cavaleiros e com ele."
    "Ao entardecer, o rio o deixou numa curva de areia. Iara empilhou as pedras sozinha, até não se ver mais o manto azul."
    jump c03_acampamento

label c03_desfiladeiro:
    "Passaram de lado, com as costas na rocha, contando os passos para não olhar para baixo."
    "Bram torceu o tornozelo na última curva e xingou três gerações de deuses."
    c03_br "Se a senhora contar isso a alguém, nego até o fim."
    c03_i "Só conto quando for rainha."
    jump c03_acampamento

label c03_acampamento:
    "A noite caiu sem lua. Iara acendeu um fogo pequeno, que desse calor sem dar sinal."
    "Ao norte ficava a torre de Moira, a feiticeira que conhecera a sua mãe. Restava escolher por onde."
    menu:
        "Seguir a estrada velha":
            jump c03_torre
        "Cortar caminho pela mata":
            jump c03_nevoeiro

label c03_nevoeiro:
    "A névoa subiu do chão como leite fervendo. As árvores eram todas a mesma árvore."
    "Uma luzinha piscou à esquerda. À direita, barulho de água."
    menu:
        "Ir até a luz":
            jump c03_clareira
        "Procurar a água":
            jump c03_riacho

label c03_clareira:
    "A luz era só um cogumelo, pálido e contente de si. No musgo, pegadas do tamanho dos pés de Iara."
    c03_i "São iguais às minhas. Será que eu já passei por aqui?"
    "Ela escolheu outra direção e a névoa a engoliu de novo."
    jump c03_nevoeiro

label c03_riacho:
    "O riacho corria para cima, sem pressa, carregando folhas de um outono que ainda não tinha chegado."
    "Iara bebeu um gole, seguiu a margem e saiu entre os mesmos troncos de antes, diante de um clarão fraco."
    jump c03_clareira

label c03_torre:
    "A torre não tinha sentinelas. Bram encostou o ombro no portão e empurrou até a ferrugem ceder."
    c03_mo "Vocês fazem mais barulho do que o exército que os persegue."
    "Moira desceu a escada com uma coroa de cinzas nas mãos."
    c03_mo "Ela devolve o trono. Cobra apenas o nome de quem a usa."
    menu:
        "Aceitar a coroa":
            jump c03_final_pacto
        "Recusar":
            jump c03_final_cinzas

label c03_final_pacto:
    "As cinzas assentaram em seus cabelos como neve morna."
    "Na manhã seguinte o povo aclamou a rainha. Ninguém soube dizer como ela se chamava, nem ela."
    return

label c03_final_cinzas:
    c03_i "Prefiro perder o reino e saber quem perdeu."
    "Moira soprou, e a coroa se desfez sobre a pedra."
    c03_mo "A sua mãe respondeu a mesma coisa. Sente-se, menina. Vamos pensar num jeito mais demorado."
    return

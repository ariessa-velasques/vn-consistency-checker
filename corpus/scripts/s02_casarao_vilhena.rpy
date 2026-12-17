define h = Character("Helena")
define cl = Character("Clarice")
define o = Character("Osvaldo")
define t = Character("Dr. Tito")
default viu_frasco = False

label start:
    "Chovia de lado quando Helena bateu à porta do casarão. Quem atendeu foi Osvaldo, o mordomo que a tinha contratado por telefone."
    o "Obrigado por vir, detetive. O patrão não morreu do coração. Ponho a mão no fogo."
    "Do corredor dava para ver duas portas entreabertas."
    menu:
        "Falar com a viúva na sala":
            jump sala
        "Examinar o escritório do falecido":
            jump escritorio

label sala:
    cl "Detetive? O Osvaldo e as suas ideias."
    "Clarice Vilhena girava a aliança no dedo. Depois de um silêncio, tirou do colo uma chavinha de prata."
    cl "Augusto a usava no pescoço. Nunca soube o que abre. Fique com ela, se isso encerra o assunto."
    "Helena guardou a chave no bolso do casaco."
    jump jantar

label escritorio:
    "O escritório cheirava a charuto e cera. Atrás do retrato de um bisavô carrancudo havia um cofre embutido, trancado."
    "Helena encostou o ouvido no metal, por hábito. Nada. Anotou a marca e recolocou o quadro."
    o "A senhora é esperada à mesa, detetive."
    jump jantar

label jantar:
    "Eram quatro à mesa: Clarice, o doutor Tito, Helena e, por insistência dela, o próprio Osvaldo."
    o "Um brinde ao patrão, então."
    "Ele bebeu, franziu a testa e tombou por cima da toalha, levando a sopeira junto."
    t "Não há pulso. Está morto. Sinto muito."
    menu:
        "Seguir o doutor até a varanda":
            jump varanda
        "Dar uma olhada na cozinha":
            jump cozinha

label varanda:
    "Tito acendia um cigarro atrás do outro, e nenhum chegava ao fim."
    t "Eu assinei o atestado do Augusto. Se a senhora desconfia daquilo, desconfia de mim."
    h "Ainda estou escolhendo, doutor."
    jump cofre

label cozinha:
    "No lixo, embaixo das cascas de batata, um vidrinho sem rótulo. O cheiro de amêndoas não deixava dúvida."
    $ viu_frasco = True
    "Helena embrulhou o frasco num guardanapo e o guardou na bolsa."
    jump cofre

label cofre:
    "A casa dormia, ou fingia. No escritório, atrás do retrato do bisavô, a porta de aço esperava."
    "Helena tirou a chavinha do bolso. Duas voltas e o cofre cedeu."
    "Lá dentro, promissórias assinadas por Tito e um testamento que deixava Clarice sem um centavo."
    menu:
        "Confrontar o doutor com o vidro da cozinha" if viu_frasco:
            jump final_tito
        "Acordar a viúva e ler o testamento em voz alta":
            jump final_clarice

label final_tito:
    "Helena pôs o frasco sobre a mesa do café, entre a manteiga e a geleia."
    h "Saiu da sua maleta, doutor. Ficou a marca redonda no forro, do tamanho exato."
    "Tito olhou para a janela, mediu a distância até o portão e acabou por se sentar."
    t "Posso terminar o café?"
    return

label final_clarice:
    "Clarice ouviu o testamento até o fim e só então pediu um casaco."
    cl "Trinta anos naquela mesa, detetive. Trinta. Achei que merecia ao menos as cadeiras."
    "A viatura parou diante da escadaria. Osvaldo abriu o guarda-chuva e acompanhou a patroa até o carro, desviando das poças."
    return

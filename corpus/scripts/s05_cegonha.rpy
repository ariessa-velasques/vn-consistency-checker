define ad = Character("Comandante Adra")
define ju = Character("Juno")
define so = Character("Sol")
define ve = Character("VEGA")

label start:
    "A nave Cegonha levava quatrocentos colonos dormindo e quatro pessoas acordadas."
    ve "Temperatura do reator acima do limite. Recomendo preocupação."
    "Juno, o engenheiro, já corria para a popa. Eu, a piloto reserva, parei na bifurcação."
    menu:
        "Subir para a ponte":
            jump ponte_comando
        "Passar antes na enfermaria":
            jump enfermaria

label ponte_comando:
    ad "Se a automação cair, você vai precisar disto. Decore, não anote."
    "Ela ditou a sequência de desligamento: doze dígitos e uma letra."
    $ codigo_reator = True
    ad "Agora desça e ajude o Juno."
    jump corredor

label enfermaria:
    "Sol prendia as ampolas nas gavetas com fita adesiva."
    so "Quatrocentos dormindo e nenhum seguro de vida. Se for descer, diga ao Juno que ele ainda me deve um exame."
    "Prometi dar o recado e desci."
    jump corredor

label corredor:
    "Encontrei Juno diante da antecâmara, fechando a gola do traje."
    ju "A válvula emperrou. Dá para soltar com a mão, lá dentro."
    "O traje dele era de manutenção. Nós dois sabíamos para que servia e para que não servia."
    ju "Alguém tem que regar o meu manjericão. Só isso."
    jump reator

label reator:
    "Pelo vidro, vi a válvula girar, um quarto de volta de cada vez. A luz do painel passou de vermelha a âmbar."
    "Juno encostou a luva do outro lado do vidro, na altura da minha mão. Depois a luva escorregou."
    ve "Sinais vitais do engenheiro: ausentes. Vou parar de contar, se a senhora permitir."
    "Ainda faltava desligar o núcleo."
    if codigo_reator:
        jump painel
    else:
        jump manual

label painel:
    "Digitei os doze dígitos sem errar. Na letra, hesitei."
    ve "É um erre."
    "O núcleo silenciou. Era um silêncio que eu nunca tinha ouvido a bordo."
    jump orbita

label manual:
    "Sem a sequência, só restava a alavanca. Ela exigia o peso do corpo inteiro."
    "Fiquei pendurada ali durante vinte minutos, até alguma coisa estalar e as luzes voltarem, fracas."
    jump orbita

label orbita:
    "Onze dias depois, o planeta encheu a janela, verde e sem opinião."
    ad "Temos combustível para uma descida. Ou para esperar um rebocador. Não para as duas coisas."
    "O manjericão tinha duas folhas novas. Contei isso em voz alta, e ninguém achou estranho."
    menu:
        "Descer":
            jump final_pouso
        "Esperar o rebocador":
            jump final_resgate

label final_pouso:
    "O trem de pouso afundou meio metro na lama e aguentou."
    "A rampa desceu. Juno foi na frente, testando o chão com a ponta da bota, e se abaixou para pegar um punhado de terra."
    ad "Acordem os outros. Com calma."
    return

label final_resgate:
    "O rebocador levou cinco meses. Jogamos todas as partidas de dominó possíveis."
    so "Quando perguntarem, diga que foi ele quem trouxe a gente."
    "Eu disse. Está no relatório, na primeira linha."
    return

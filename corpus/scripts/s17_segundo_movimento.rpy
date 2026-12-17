define ver = Character("Vera")
define an = Character("Maestro Anselmo")
define pa = Character("Paula")
default achou_partitura = False

label start:
    "Voltei ao conservatório depois de doze anos, para o concerto em memória do maestro Anselmo, que nos deixou na primavera passada."
    "Os azulejos eram os mesmos. Eu é que tinha diminuído."
    "Paula, a violinista que tocaria comigo, ainda não tinha chegado."
    menu:
        "Experimentar o piano do auditório":
            jump auditorio
        "Visitar a sala das partituras":
            jump arquivo

label auditorio:
    "O lá do meio continuava desafinado, com a teimosia de sempre. Toquei umas escalas para o teatro vazio."
    "O zelador parou a vassoura e ouviu até o fim. Foi o meu melhor público em anos."
    jump bastidores

label arquivo:
    "Abri a gaveta do Brahms, e o cheiro de papel velho me levou de volta aos dezenove anos."
    "Naquele inverno, o maestro batia o compasso na minha cadeira com uma colher de chá."
    an "Você toca como quem pede licença, Vera. Entre sem bater."
    "Fechei a gaveta. Doze anos depois, a dedicatória dele ainda estava na primeira folha, e levei a partitura comigo."
    $ achou_partitura = True
    jump bastidores

label bastidores:
    "Encontrei Paula sentada no chão dos bastidores, com o violino largado a um metro dela."
    pa "Não sinto dois dedos da mão esquerda. O médico disse que não volta. Que não volta, Vera."
    "Ela chorava sem som, com a boca aberta, como se faltasse ar."
    pa "Acabou. Eu nunca mais quero pisar num palco."
    jump camarim

label camarim:
    "Paula rodopiava diante do espelho do camarim com o vestido vermelho, rindo do barulho da saia."
    pa "Olha isto! Nasci para usar isto! Mal posso esperar para as luzes acenderem."
    "No palco, os técnicos testavam as luzes. Era hora do último ensaio."
    menu:
        "Ensaiar com ela no palco":
            jump ensaio_geral
        "Ensaiar sozinha, de portas fechadas":
            jump ensaio_so

label ensaio_geral:
    "O produtor queria saber qual peça abriria a noite."
    ver "Depende do que eu tiver coragem de tocar."
    "Paula tamborilou no encosto da cadeira os primeiros compassos de Brahms e esperou."
    if achou_partitura:
        jump noturno

label ensaio_so:
    "Toquei de olhos fechados até errar, e depois toquei o erro de propósito."
    "Ninguém bateu na porta. Agradeci por isso."
    jump noturno

label noturno:
    "Faltava meia hora. Encostei a cabeça na tampa do piano e cochilei."
    an "Ainda pedindo licença?"
    "O maestro mexia o chá com a colher de sempre. A sala era o palco, e o palco era a cozinha da minha infância. Acordei com a campainha do segundo sinal."
    menu:
        "Entrar sem esperar o anúncio":
            jump final_aplauso
        "Pedir um minuto de silêncio ao público":
            jump final_silencio

label final_aplauso:
    "Sentei e toquei antes que a plateia terminasse de tossir. O lá do meio desafinou no lugar certo."
    "O aplauso veio tarde, de uma vez, como chuva. Na primeira fila, alguém tinha deixado uma xícara de chá na poltrona vazia."
    return

label final_silencio:
    "Seiscentas pessoas em silêncio fazem um som parecido com o mar."
    ver "Ele diria que entramos atrasados."
    "Riram, choraram, e eu comecei."
    return

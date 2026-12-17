define be = Character("Bel")
define mu = Character("Murilo")
define jo = Character("Jô")
define ci = Character("Dona Cida")
default convidou_jo = False

label start:
    "Jô passou no mestrado em Florianópolis e levou embora a única panela de pressão da república."
    jo "Dois anos, gente. Vocês sobrevivem."
    "Do portão, eu, Murilo e dona Cida, a dona da casa, acenamos até o ônibus dobrar a avenida."
    menu:
        "Conferir as contas do mês":
            jump despensa
        "Estender a roupa com a dona Cida":
            jump area_servico

label despensa:
    "O pote do aluguel estava vazio. Vazio mesmo, com a tampa do lado."
    be "Cadê o dinheiro, Murilo?"
    mu "Eu ia repor."
    "Gritei coisas que a vizinhança inteira anotou. Disse que ele era um parasita e que eu não dividia teto com ladrão."
    jump conserto

label area_servico:
    "Dona Cida pendurava meia como quem faz joalheria."
    ci "Esta casa já teve onze estudantes. Todo mundo vai embora, Bel. A graça é quem escreve depois."
    "Murilo apareceu com os pregadores na boca e tentou falar assim mesmo."
    jump carta

label conserto:
    "Dois dias sem uma palavra. No terceiro, Murilo pôs o dinheiro na mesa, com um comprovante de farmácia."
    mu "Era o remédio do meu pai. Eu devia ter pedido. Desculpa, Bel, de verdade."
    be "Desculpa pelo ladrão. E pelo parasita. O resto eu mantenho."
    "Ele riu, eu ri, e acabamos dividindo um miojo na escada, ombro com ombro."
    jump carta

label carta:
    "Em maio chegou um envelope com areia dentro."
    jo "Queridos: aqui venta, o orientador é doido e eu aprendi a fazer tainha. A panela está bem, manda lembranças. Saudade, Jô."
    "Murilo leu em voz alta, imitando o sotaque novo que ela jurava não ter."
    menu:
        "Responder chamando a Jô para a festa junina":
            $ convidou_jo = True
            "Escrevi quatro páginas e desenhei uma fogueira na margem."
            jump cochilo
        "Pregar a carta na geladeira":
            jump cochilo

label cochilo:
    "Adormeci no sofá com a televisão ligada. Jô estava sentada no braço do móvel, descascando uma tangerina."
    jo "Você trocou a cortina."
    be "Troquei. Você ainda está em Florianópolis?"
    "A tangerina virou um passarinho, e eu acordei com o controle remoto marcado na bochecha."
    jump festa

label festa:
    "Dona Cida montou a festa no quintal: bandeirinha de jornal, quentão de verdade e um santo emprestado."
    "Murilo ficou encarregado da fogueira e de não queimar o varal."
    if convidou_jo:
        jump final_portao
    else:
        jump final_sofa

label final_portao:
    "Às oito, bateram palma no portão. Jô tinha viajado a noite inteira e trazia a panela de pressão no colo."
    jo "Semana de folga. Vim pelo milho."
    "Dona Cida pôs mais um prato. Murilo chorou e culpou a fumaça."
    return

label final_sofa:
    "Sobrou canjica para uma semana. Comemos no sofá, eu e Murilo, debaixo do mesmo cobertor de sempre."
    mu "Vai ser a gente indo embora, um dia."
    be "Vai. Passa a canela."
    return

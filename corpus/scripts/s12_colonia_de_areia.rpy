define na = Character("Naomi")
define rv = Character("Ravi")
define go = Character("Governadora Peçanha")
default viu_registros = False

label start:
    "Em Marte, a tempestade não faz barulho de chuva. Faz barulho de lixa."
    "Eu estava no controle da comporta leste quando o rádio chiou."
    rv "Aqui é o Ravi. Estou a cem metros. Não enxergo a minha própria mão."
    na "Se você abrir agora, entra areia no filtro de todo mundo. Pense bem."
    menu:
        "Abrir a comporta":
            jump comporta
        "Esperar o vento baixar":
            jump espera

label comporta:
    "Abri. Entraram duas toneladas de poeira e, no meio delas, o Ravi, de joelhos."
    rv "Cem metros. Eu contei errado. Eram trezentos."
    "Naomi cortou a luva rasgada e enfaixou a mão dele sem dizer que eu tinha feito bem. Sem dizer que eu tinha feito mal, também."
    jump refeitorio

label espera:
    "O vento baixou depois de nove horas. O rádio tinha parado na segunda."
    "Seguimos o sinal do traje até uma duna que não existia na véspera. Cavamos em turnos."
    "Naomi se ajoelhou, desligou o localizador e anotou um horário no caderno."
    jump refeitorio

label refeitorio:
    "No refeitório, a ração de água caiu para dois copos. Ninguém reclamou alto, o que era pior."
    go "Alguém nesta colônia está gastando mais do que declara. Quero saber quem, antes da assembleia."
    menu:
        "Inspecionar a estufa":
            jump estufa
        "Ler os registros do encanamento":
            jump arquivo

label estufa:
    "Os tomates estavam lindos. Lindos demais. A terra chegava a brilhar de tão molhada."
    na "Antes que pergunte: fui eu que autorizei. Sem tomate, escorbuto."
    "Ela tinha razão, e ter razão não enchia copo."
    jump assembleia

label arquivo:
    "Três meses de números. Na quarta página, a residência oficial bebia por doze pessoas."
    $ viu_registros = True
    "Reli a linha até ter certeza, e depois mais uma vez, até ter medo."
    jump assembleia

label assembleia:
    "Todos os noventa e um lugares do salão estavam marcados. A governadora pediu silêncio."
    go "Antes da pauta, um minuto pelo nosso colega Ravi, que o deserto levou."
    "Alguém tinha posto um capacete sobre a cadeira vazia. Durante um minuto, só se ouviu o filtro de ar."
    jump votacao

label votacao:
    go "A proposta é simples. Racionar por mais um ano ou evacuar para a estação orbital."
    "Os olhos foram parando em mim, um a um, porque eu ainda não tinha levantado a mão."
    menu:
        "Ler em voz alta o consumo da residência oficial" if viu_registros:
            "Li os números sem levantar a voz. Quando terminei, a governadora já tinha se sentado."
            jump final_cupula
        "Pedir que Naomi defenda a estufa" if naomi_aliada:
            na "Um ano. Me deem um ano e eu dou comida e água."
            jump final_cupula
        "Votar pela evacuação":
            jump final_orbita

label final_cupula:
    "No verão seguinte, a colônia elegeu um conselho de cinco e um tomateiro honorário."
    "A água continuou pouca. Mas agora a conta ficava pregada na porta do refeitório, para quem quisesse ler."
    return

label final_orbita:
    "Da estação, Marte parecia uma moeda esquecida no fundo do bolso."
    na "Trouxe sementes. Não conte a ninguém."
    "Não contei. Reguei, inclusive."
    return

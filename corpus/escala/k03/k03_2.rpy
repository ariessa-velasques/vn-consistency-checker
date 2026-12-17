define c01_ta = Character("Tânia")
define c01_ra = Character("Rafael")
define c01_lo = Character("Dona Lourdes")
define c02_ad = Character("Comandante Adra")
define c02_ju = Character("Juno")
define c02_so = Character("Sol")
define c02_ve = Character("VEGA")
define c03_ma = Character("Marli")
define c03_de = Character("Dedé")
define c03_te = Character("Teo")
default c03_desenhou_folha = False

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start


label c01_start:
    "Domingo era dia de frango com quiabo na casa da mãe. Rafael esperou todo mundo se servir."
    c01_ra "Consegui o emprego em Lisboa. Contrato de três anos."
    "Dona Lourdes continuou mexendo o arroz, que já estava pronto fazia tempo."
    menu:
        "Dar os parabéns ao meu irmão":
            c01_ta "Vai, Rafa. Alguém desta família tem que conhecer o mar do outro lado."
            jump c01_aeroporto
        "Dizer que ele está fugindo":
            jump c01_discussao

label c01_discussao:
    c01_ta "E quem leva a mãe no médico? Eu, de novo?"
    c01_ra "Eu mando dinheiro, Tânia."
    c01_ta "Dinheiro não segura a mão de ninguém."
    "Ele largou o guardanapo no prato e saiu batendo o portão."
    "Levamos duas semanas para voltar a nos falar. Foi ele quem ligou primeiro, e choramos os dois feito bobos."
    jump c01_aeroporto

label c01_aeroporto:
    "No aeroporto, a mãe enfiou um pote de doce de leite na mochila dele, apesar dos meus avisos sobre a alfândega."
    c01_ra "São três anos. Passa voando."
    "O avião subiu às dez e quarenta. Dona Lourdes ficou olhando o painel até o voo sumir da lista."
    menu:
        "Passar a tarde com a mãe":
            jump c01_casa
        "Voltar para a padaria":
            jump c01_padaria

label c01_casa:
    "Fizemos café para três, por costume, e jogamos uma xícara fora."
    "No dia seguinte o telefone tocou cedo. A ligação chiava."
    c01_ra "Cheguei. Faz um frio danado e o padeiro me chamou de rapaz."
    c01_lo "Está comendo direito?"
    jump c01_consulta

label c01_padaria:
    "Sovei massa até os braços reclamarem. Padaria é bom para isso: ninguém estranha se você bate em alguma coisa."
    "Quando cheguei em casa, a mãe tinha posto três pratos na mesa. Guardei um sem comentar."
    jump c01_consulta

label c01_consulta:
    "Em março ela esqueceu o caminho da feira. Em abril, o nome da vizinha."
    "O médico falou devagar, empurrando a caixa de lenços para o meu lado."
    c01_lo "Não precisa dessa cara, filha. Eu ainda sei quem você é."
    menu:
        "Contar ao Rafael":
            jump c01_ligacao
        "Não preocupar ninguém por enquanto":
            jump c01_silencio

label c01_ligacao:
    "Ele atendeu no terceiro toque, com barulho de bonde atrás."
    c01_ra "Há quanto tempo você sabe?"
    c01_ta "Desde quinta."
    "Ouvi meu irmão respirar do outro lado do oceano. Depois ele pediu para falar com a mãe, e eu passei o telefone."
    jump c01_aniversario

label c01_silencio:
    "Respondi às mensagens dele com figurinhas e fotos do cachorro."
    "Toda noite eu ensaiava a conversa. Toda noite a mãe perguntava se o Rafa já tinha jantado."
    c01_ta "Já, mãe. Já jantou."

label c01_aniversario:
    "Dois meses depois, setenta anos. A sala ficou pequena para tanto primo."
    "Dona Lourdes usou o vestido azul e perguntou duas vezes de quem era a festa."
    "Rafael acendeu as velas, queimou a ponta do dedo no fósforo e foi o primeiro a puxar o parabéns."
    menu:
        "Servir o bolo":
            jump c01_final_mesa
        "Buscar o álbum de fotografias":
            jump c01_final_album

label c01_final_mesa:
    "O bolo afundou no meio, como todos os bolos que eu faço para a família."
    c01_lo "Está uma delícia. Quem fez?"
    c01_ta "Foi a senhora, mãe. Eu só copiei."
    return

label c01_final_album:
    "Ela parou numa foto de 1982, os dois filhos sem dentes, e passou a mão por cima."
    c01_lo "Esses eu conheço."
    "Fiquei do lado dela até a última página."
    return

label c02_start:
    "A nave Cegonha levava quatrocentos colonos dormindo e quatro pessoas acordadas."
    c02_ve "Temperatura do reator acima do limite. Recomendo preocupação."
    "Juno, o engenheiro, já corria para a popa. Eu, a piloto reserva, parei na bifurcação."
    menu:
        "Subir para a ponte":
            jump c02_ponte_comando
        "Passar antes na enfermaria":
            jump c02_enfermaria

label c02_ponte_comando:
    c02_ad "Se a automação cair, você vai precisar disto. Decore, não anote."
    "Ela ditou a sequência de desligamento: doze dígitos e uma letra."
    $ c02_codigo_reator = True
    c02_ad "Agora desça e ajude o Juno."
    jump c02_corredor

label c02_enfermaria:
    "Sol prendia as ampolas nas gavetas com fita adesiva."
    c02_so "Quatrocentos dormindo e nenhum seguro de vida. Se for descer, diga ao Juno que ele ainda me deve um exame."
    "Prometi dar o recado e desci."
    jump c02_corredor

label c02_corredor:
    "Encontrei Juno diante da antecâmara, fechando a gola do traje."
    c02_ju "A válvula emperrou. Dá para soltar com a mão, lá dentro."
    "O traje dele era de manutenção. Nós dois sabíamos para que servia e para que não servia."
    c02_ju "Alguém tem que regar o meu manjericão. Só isso."
    jump c02_reator

label c02_reator:
    "Pelo vidro, vi a válvula girar, um quarto de volta de cada vez. A luz do painel passou de vermelha a âmbar."
    "Juno encostou a luva do outro lado do vidro, na altura da minha mão. Depois a luva escorregou."
    c02_ve "Sinais vitais do engenheiro: ausentes. Vou parar de contar, se a senhora permitir."
    "Ainda faltava desligar o núcleo."
    if c02_codigo_reator:
        jump c02_painel
    else:
        jump c02_manual

label c02_painel:
    "Digitei os doze dígitos sem errar. Na letra, hesitei."
    c02_ve "É um erre."
    "O núcleo silenciou. Era um silêncio que eu nunca tinha ouvido a bordo."
    jump c02_orbita

label c02_manual:
    "Sem a sequência, só restava a alavanca. Ela exigia o peso do corpo inteiro."
    "Fiquei pendurada ali durante vinte minutos, até alguma coisa estalar e as luzes voltarem, fracas."
    jump c02_orbita

label c02_orbita:
    "Onze dias depois, o planeta encheu a janela, verde e sem opinião."
    c02_ad "Temos combustível para uma descida. Ou para esperar um rebocador. Não para as duas coisas."
    "O manjericão tinha duas folhas novas. Contei isso em voz alta, e ninguém achou estranho."
    menu:
        "Descer":
            jump c02_final_pouso
        "Esperar o rebocador":
            jump c02_final_resgate

label c02_final_pouso:
    "O trem de pouso afundou meio metro na lama e aguentou."
    "A rampa desceu. Juno foi na frente, testando o chão com a ponta da bota, e se abaixou para pegar um punhado de terra."
    c02_ad "Acordem os outros. Com calma."
    return

label c02_final_resgate:
    "O rebocador levou cinco meses. Jogamos todas as partidas de dominó possíveis."
    c02_so "Quando perguntarem, diga que foi ele quem trouxe a gente."
    "Eu disse. Está no relatório, na primeira linha."
    return

label c03_start:
    "Seis da manhã. Dedé amarrou o avental do avesso e encarou a máquina de espresso como quem encara um cavalo."
    c03_ma "Ela sente medo, hein? Vai com firmeza."
    "Faltava uma hora para abrir o café."
    menu:
        "Treinar o leite vaporizado":
            jump c03_treino
        "Arrumar a vitrine primeiro":
            jump c03_vitrine

label c03_treino:
    "O primeiro leite virou espuma de barbear. O segundo, sopa. No nono, surgiu na xícara uma coisa parecida com uma folha."
    $ c03_desenhou_folha = True
    c03_de "Marli! Olha! É uma folha!"
    c03_ma "É uma couve, mas está ótima."
    jump c03_abertura

label c03_vitrine:
    "Dedé alinhou os pães de queijo por tamanho, depois por cor, depois desistiu e comeu um."
    c03_ma "Esse vai no seu salário."
    "Ela piscou e empurrou mais um para ele."
    jump c03_abertura

label c03_abertura:
    "Teo entrou às sete e dois, como todo dia, com a gravata torta e cara de prova oral."
    c03_te "Entrevista às oito. Me dá um café que me faça parecer competente."
    if c03_desenhou_folha:
        jump c03_capricho
    else:
        jump c03_coado

label c03_capricho:
    "Dedé prendeu a respiração e inclinou a leiteira. A folha saiu torta, mas saiu."
    c03_te "Isso é para mim?"
    c03_de "É para dar sorte. Ou para dar risada, o que vier primeiro."
    jump c03_despacho

label c03_coado:
    "Dedé não arriscou a máquina. Passou um coado no pano, do jeito que a avó ensinou."
    c03_te "Nossa. Tem gosto de casa de alguém."
    jump c03_despacho

label c03_despacho:
    "Às vinte para as oito, Teo se levantou e ficou parado na porta, sem sair."
    c03_te "Se eu travar, penso na máquina de café. Ela trava todo dia e continua empregada."
    menu:
        "Ajeitar a gravata dele":
            "Dedé desfez o nó e refez, sem olhar para cima."
            jump c03_final_balcao
        "Desejar boa sorte do balcão":
            jump c03_final_dia_seguinte

label c03_final_balcao:
    "Às onze, Teo voltou com a gravata no bolso e um sorriso que não cabia na rua."
    c03_te "Começo segunda. Posso pagar um café para você, para variar?"
    c03_ma "Ele sai às quatro."
    return

label c03_final_dia_seguinte:
    "Teo não apareceu naquela tarde. No dia seguinte, às sete e dois, lá estava ele."
    c03_te "Não passei. Mas o café estava certo. Quero outro."
    "Dedé serviu e, pela primeira vez, sentou-se à mesa junto."
    return

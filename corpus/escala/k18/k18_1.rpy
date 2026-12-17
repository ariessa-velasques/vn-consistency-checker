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
define c04_ta = Character("Tânia")
define c04_ra = Character("Rafael")
define c04_lo = Character("Dona Lourdes")
define c05_ad = Character("Comandante Adra")
define c05_ju = Character("Juno")
define c05_so = Character("Sol")
define c05_ve = Character("VEGA")
define c06_ma = Character("Marli")
define c06_de = Character("Dedé")
define c06_te = Character("Teo")
default c06_desenhou_folha = False
define c07_li = Character("Lia")
define c07_du = Character("Duda")
define c07_zu = Character("Vó Zulmira")
define c08_s = Character("Sofia")
define c08_he = Character("Henrique")
define c08_jl = Character("Júlio")
define c08_pm = Character("Professora Marta")
define c09_no = Character("Norma")
define c09_ir = Character("Irene")
define c09_le = Character("Leônidas")
define c09_vi = Character("Vigia")
default c09_chamou_reforco = False
define c10_co = Character("Cora")
define c10_fu = Character("Fuligem")
define c10_bu = Character("Burgomestre")
default c10_tem_sino = False
define c11_ot = Character("Otávio")
define c11_mi = Character("Mirela")
define c11_ce = Character("Tia Celeste")
define c12_na = Character("Naomi")
define c12_rv = Character("Ravi")
define c12_go = Character("Governadora Peçanha")
default c12_viu_registros = False
define c13_be = Character("Bel")
define c13_mu = Character("Murilo")
define c13_jo = Character("Jô")
define c13_ci = Character("Dona Cida")
default c13_convidou_jo = False
define c14_ga = Character("Gael")
define c14_nd = Character("Nádia")
define c14_va = Character("Valter")
define c14_to = Character("Tomé")
define c15_lv = Character("Lívia")
define c15_ht = Character("Heitor")
define c15_se = Character("Seu Amauri")
default c15_respondeu = False
define c16_ine = Character("Capitã Inês")
define c16_pi = Character("Pipo")
define c16_sa = Character("Salomão")
define c17_ver = Character("Vera")
define c17_an = Character("Maestro Anselmo")
define c17_pa = Character("Paula")
default c17_achou_partitura = False
define c18_ag = Character("Agnes")
define c18_cp = Character("Coronel Prado")
define c18_ba = Character("Baltazar")
define c18_mr = Character("Miriam")

label start:
    menu:
        "Capítulo 1":
            jump c01_start
        "Capítulo 2":
            jump c02_start
        "Capítulo 3":
            jump c03_start
        "Capítulo 4":
            jump c04_start
        "Capítulo 5":
            jump c05_start
        "Capítulo 6":
            jump c06_start
        "Capítulo 7":
            jump c07_start
        "Capítulo 8":
            jump c08_start
        "Capítulo 9":
            jump c09_start
        "Capítulo 10":
            jump c10_start
        "Capítulo 11":
            jump c11_start
        "Capítulo 12":
            jump c12_start
        "Capítulo 13":
            jump c13_start
        "Capítulo 14":
            jump c14_start
        "Capítulo 15":
            jump c15_start
        "Capítulo 16":
            jump c16_start
        "Capítulo 17":
            jump c17_start
        "Capítulo 18":
            jump c18_start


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

label c04_start:
    "Domingo era dia de frango com quiabo na casa da mãe. Rafael esperou todo mundo se servir."
    c04_ra "Consegui o emprego em Lisboa. Contrato de três anos."
    "Dona Lourdes continuou mexendo o arroz, que já estava pronto fazia tempo."
    menu:
        "Dar os parabéns ao meu irmão":
            c04_ta "Vai, Rafa. Alguém desta família tem que conhecer o mar do outro lado."
            jump c04_aeroporto
        "Dizer que ele está fugindo":
            jump c04_discussao

label c04_discussao:
    c04_ta "E quem leva a mãe no médico? Eu, de novo?"
    c04_ra "Eu mando dinheiro, Tânia."
    c04_ta "Dinheiro não segura a mão de ninguém."
    "Ele largou o guardanapo no prato e saiu batendo o portão."
    "Levamos duas semanas para voltar a nos falar. Foi ele quem ligou primeiro, e choramos os dois feito bobos."
    jump c04_aeroporto

label c04_aeroporto:
    "No aeroporto, a mãe enfiou um pote de doce de leite na mochila dele, apesar dos meus avisos sobre a alfândega."
    c04_ra "São três anos. Passa voando."
    "O avião subiu às dez e quarenta. Dona Lourdes ficou olhando o painel até o voo sumir da lista."
    menu:
        "Passar a tarde com a mãe":
            jump c04_casa
        "Voltar para a padaria":
            jump c04_padaria

label c04_casa:
    "Fizemos café para três, por costume, e jogamos uma xícara fora."
    "No dia seguinte o telefone tocou cedo. A ligação chiava."
    c04_ra "Cheguei. Faz um frio danado e o padeiro me chamou de rapaz."
    c04_lo "Está comendo direito?"
    jump c04_consulta

label c04_padaria:
    "Sovei massa até os braços reclamarem. Padaria é bom para isso: ninguém estranha se você bate em alguma coisa."
    "Quando cheguei em casa, a mãe tinha posto três pratos na mesa. Guardei um sem comentar."
    jump c04_consulta

label c04_consulta:
    "Em março ela esqueceu o caminho da feira. Em abril, o nome da vizinha."
    "O médico falou devagar, empurrando a caixa de lenços para o meu lado."
    c04_lo "Não precisa dessa cara, filha. Eu ainda sei quem você é."
    menu:
        "Contar ao Rafael":
            jump c04_ligacao
        "Não preocupar ninguém por enquanto":
            jump c04_silencio

label c04_ligacao:
    "Ele atendeu no terceiro toque, com barulho de bonde atrás."
    c04_ra "Há quanto tempo você sabe?"
    c04_ta "Desde quinta."
    "Ouvi meu irmão respirar do outro lado do oceano. Depois ele pediu para falar com a mãe, e eu passei o telefone."
    jump c04_aniversario

label c04_silencio:
    "Respondi às mensagens dele com figurinhas e fotos do cachorro."
    "Toda noite eu ensaiava a conversa. Toda noite a mãe perguntava se o Rafa já tinha jantado."
    c04_ta "Já, mãe. Já jantou."

label c04_aniversario:
    "Dois meses depois, setenta anos. A sala ficou pequena para tanto primo."
    "Dona Lourdes usou o vestido azul e perguntou duas vezes de quem era a festa."
    "Rafael acendeu as velas, queimou a ponta do dedo no fósforo e foi o primeiro a puxar o parabéns."
    menu:
        "Servir o bolo":
            jump c04_final_mesa
        "Buscar o álbum de fotografias":
            jump c04_final_album

label c04_final_mesa:
    "O bolo afundou no meio, como todos os bolos que eu faço para a família."
    c04_lo "Está uma delícia. Quem fez?"
    c04_ta "Foi a senhora, mãe. Eu só copiei."
    return

label c04_final_album:
    "Ela parou numa foto de 1982, os dois filhos sem dentes, e passou a mão por cima."
    c04_lo "Esses eu conheço."
    "Fiquei do lado dela até a última página."
    return

label c05_start:
    "A nave Cegonha levava quatrocentos colonos dormindo e quatro pessoas acordadas."
    c05_ve "Temperatura do reator acima do limite. Recomendo preocupação."
    "Juno, o engenheiro, já corria para a popa. Eu, a piloto reserva, parei na bifurcação."
    menu:
        "Subir para a ponte":
            jump c05_ponte_comando
        "Passar antes na enfermaria":
            jump c05_enfermaria

label c05_ponte_comando:
    c05_ad "Se a automação cair, você vai precisar disto. Decore, não anote."
    "Ela ditou a sequência de desligamento: doze dígitos e uma letra."
    $ c05_codigo_reator = True
    c05_ad "Agora desça e ajude o Juno."
    jump c05_corredor

label c05_enfermaria:
    "Sol prendia as ampolas nas gavetas com fita adesiva."
    c05_so "Quatrocentos dormindo e nenhum seguro de vida. Se for descer, diga ao Juno que ele ainda me deve um exame."
    "Prometi dar o recado e desci."
    jump c05_corredor

label c05_corredor:
    "Encontrei Juno diante da antecâmara, fechando a gola do traje."
    c05_ju "A válvula emperrou. Dá para soltar com a mão, lá dentro."
    "O traje dele era de manutenção. Nós dois sabíamos para que servia e para que não servia."
    c05_ju "Alguém tem que regar o meu manjericão. Só isso."
    jump c05_reator

label c05_reator:
    "Pelo vidro, vi a válvula girar, um quarto de volta de cada vez. A luz do painel passou de vermelha a âmbar."
    "Juno encostou a luva do outro lado do vidro, na altura da minha mão. Depois a luva escorregou."
    c05_ve "Sinais vitais do engenheiro: ausentes. Vou parar de contar, se a senhora permitir."
    "Ainda faltava desligar o núcleo."
    if c05_codigo_reator:
        jump c05_painel
    else:
        jump c05_manual

label c05_painel:
    "Digitei os doze dígitos sem errar. Na letra, hesitei."
    c05_ve "É um erre."
    "O núcleo silenciou. Era um silêncio que eu nunca tinha ouvido a bordo."
    jump c05_orbita

label c05_manual:
    "Sem a sequência, só restava a alavanca. Ela exigia o peso do corpo inteiro."
    "Fiquei pendurada ali durante vinte minutos, até alguma coisa estalar e as luzes voltarem, fracas."
    jump c05_orbita

label c05_orbita:
    "Onze dias depois, o planeta encheu a janela, verde e sem opinião."
    c05_ad "Temos combustível para uma descida. Ou para esperar um rebocador. Não para as duas coisas."
    "O manjericão tinha duas folhas novas. Contei isso em voz alta, e ninguém achou estranho."
    menu:
        "Descer":
            jump c05_final_pouso
        "Esperar o rebocador":
            jump c05_final_resgate

label c05_final_pouso:
    "O trem de pouso afundou meio metro na lama e aguentou."
    "A rampa desceu. Juno foi na frente, testando o chão com a ponta da bota, e se abaixou para pegar um punhado de terra."
    c05_ad "Acordem os outros. Com calma."
    return

label c05_final_resgate:
    "O rebocador levou cinco meses. Jogamos todas as partidas de dominó possíveis."
    c05_so "Quando perguntarem, diga que foi ele quem trouxe a gente."
    "Eu disse. Está no relatório, na primeira linha."
    return

label c06_start:
    "Seis da manhã. Dedé amarrou o avental do avesso e encarou a máquina de espresso como quem encara um cavalo."
    c06_ma "Ela sente medo, hein? Vai com firmeza."
    "Faltava uma hora para abrir o café."
    menu:
        "Treinar o leite vaporizado":
            jump c06_treino
        "Arrumar a vitrine primeiro":
            jump c06_vitrine

label c06_treino:
    "O primeiro leite virou espuma de barbear. O segundo, sopa. No nono, surgiu na xícara uma coisa parecida com uma folha."
    $ c06_desenhou_folha = True
    c06_de "Marli! Olha! É uma folha!"
    c06_ma "É uma couve, mas está ótima."
    jump c06_abertura

label c06_vitrine:
    "Dedé alinhou os pães de queijo por tamanho, depois por cor, depois desistiu e comeu um."
    c06_ma "Esse vai no seu salário."
    "Ela piscou e empurrou mais um para ele."
    jump c06_abertura

label c06_abertura:
    "Teo entrou às sete e dois, como todo dia, com a gravata torta e cara de prova oral."
    c06_te "Entrevista às oito. Me dá um café que me faça parecer competente."
    if c06_desenhou_folha:
        jump c06_capricho
    else:
        jump c06_coado

label c06_capricho:
    "Dedé prendeu a respiração e inclinou a leiteira. A folha saiu torta, mas saiu."
    c06_te "Isso é para mim?"
    c06_de "É para dar sorte. Ou para dar risada, o que vier primeiro."
    jump c06_despacho

label c06_coado:
    "Dedé não arriscou a máquina. Passou um coado no pano, do jeito que a avó ensinou."
    c06_te "Nossa. Tem gosto de casa de alguém."
    jump c06_despacho

label c06_despacho:
    "Às vinte para as oito, Teo se levantou e ficou parado na porta, sem sair."
    c06_te "Se eu travar, penso na máquina de café. Ela trava todo dia e continua empregada."
    menu:
        "Ajeitar a gravata dele":
            "Dedé desfez o nó e refez, sem olhar para cima."
            jump c06_final_balcao
        "Desejar boa sorte do balcão":
            jump c06_final_dia_seguinte

label c06_final_balcao:
    "Às onze, Teo voltou com a gravata no bolso e um sorriso que não cabia na rua."
    c06_te "Começo segunda. Posso pagar um café para você, para variar?"
    c06_ma "Ele sai às quatro."
    return

label c06_final_dia_seguinte:
    "Teo não apareceu naquela tarde. No dia seguinte, às sete e dois, lá estava ele."
    c06_te "Não passei. Mas o café estava certo. Quero outro."
    "Dedé serviu e, pela primeira vez, sentou-se à mesa junto."
    return

label c07_start:
    "Enterramos a vó Zulmira em junho. Em agosto, minha mãe pediu que eu e a Duda dormíssemos na casa para encaixotar as coisas."
    "Na primeira noite, às três e treze, os passos recomeçaram no andar de cima."
    c07_du "Lia. Me diz que é o encanamento."
    menu:
        "Subir até o sótão":
            jump c07_sotao
        "Ficar na cozinha com a luz acesa":
            jump c07_cozinha

label c07_sotao:
    "Não havia ninguém, só poeira e um baú aberto que eu jurava ter visto fechado."
    "Em cima das mantas estava a medalha de São Bento da vó, de prata, ainda com o cordão."
    "Passei o cordão pelo pescoço. O metal estava morno."
    jump c07_corredor

label c07_cozinha:
    "Duda fez chá e nenhuma das duas bebeu. O relógio da parede fazia tique-taque, mas os ponteiros não saíam do lugar."
    c07_li "Se a gente não olhar, não tem nada lá."
    "Alguma coisa arrastou uma cadeira no quarto da vó."
    jump c07_corredor

label c07_corredor:
    "Ela estava no fim do corredor, de camisola, com as tranças soltas. Os pés não encostavam no assoalho, e dava para ver o papel de parede através dela."
    c07_zu "Vocês deixaram a porta da escada aberta, meninas."
    "Duda apertou meu braço até doer."
    menu:
        "Responder":
            jump c07_conversa
        "Correr para os fundos":
            jump c07_porta_fundos

label c07_conversa:
    c07_li "Vó... a senhora sabe que morreu?"
    c07_zu "Sei, minha filha. Fui a única desta casa que aceitou."
    "Ela apontou para o chão, para baixo do chão, e foi sumindo a começar pelas mãos."
    c07_zu "Aquele lá embaixo não aceitou ainda."
    jump c07_escada

label c07_porta_fundos:
    "A porta dos fundos estava emperrada. Do lado de fora, o varal balançava sem vento."
    c07_du "A janela da área é baixa. Dá para pular."
    menu:
        "Pular a janela":
            jump c07_quintal_de_tras
        "Voltar pelo corredor":
            jump c07_escada

label c07_escada:
    "A escada do porão cheirava a terra molhada. Alguém subia. Contei os degraus: faltavam quatro."
    "Ergui a prata benta na altura do rosto e rezei o pedaço da oração que eu lembrava."
    "A coisa parou. Encostou a testa do outro lado da medalha, quase com carinho, e esperou."
    menu:
        "Recuar até a saída da frente":
            jump c07_quintal
        "Descer":
            jump c07_final_porao

label c07_quintal:
    "Amanhecemos sentadas na grama, com as costas no muro."
    c07_du "A gente diz que foi o encanamento."
    "Na janela do sótão, alguém fechou a cortina com cuidado, como se faz em quarto de criança."
    return

label c07_final_porao:
    "Desci os quatro degraus que faltavam. Lá embaixo havia uma cadeira, e a cadeira era do meu tamanho."
    "Duda ainda chama o meu nome, de vez em quando. Eu respondo. Ela diz que é o encanamento."
    return

label c08_start:
    "Faltavam nove dias para o festival das lanternas quando Henrique me mostrou o e-mail: vaga no colégio técnico de Curitiba, começando na segunda."
    c08_he "Eu não respondi ainda. Queria saber o que você acha."
    "Atrás dele, metade da turma colava papel de seda nos dedos."
    menu:
        "Pedir que ele fique":
            jump c08_terraco
        "Dizer que ele tem que ir":
            jump c08_rodoviaria

label c08_terraco:
    c08_s "É egoísta o que eu vou dizer. Fica."
    "No terraço ventava tanto que ele teve de se aproximar para ouvir."
    c08_he "Então eu fico. Já tinha meio que decidido, na verdade."
    jump c08_barraca

label c08_rodoviaria:
    c08_s "Você fala de robô desde o sexto ano. Vai, ué."
    "No domingo ele despachou duas malas e a caixa de ferramentas do avô. A mãe dele ia depois, quando vendesse a casa."
    "O ônibus saiu com onze minutos de atraso. Foram os onze minutos em que nenhum de nós achou o que dizer."
    jump c08_barraca

label c08_barraca:
    "Na semana do festival, a nossa barraca ainda era quatro bambus e uma boa intenção."
    c08_jl "Preciso de alguém nos doces. Encomendei vinte quilos de amendoim."
    c08_pm "E eu preciso de alguém no palco, ou a peça vai acontecer no escuro."
    menu:
        "Ajudar o Júlio na cozinha":
            jump c08_cozinha_escola
        "Ajudar a professora no palco":
            jump c08_palco

label c08_cozinha_escola:
    "Eu só olhei o celular por um minuto. Quando virei, a panela inteira de pé de moleque era carvão."
    c08_jl "Era a última! Eu fiquei duas noites sem dormir por causa disso!"
    "Ele jogou o avental na pia. Estava chorando de raiva."
    c08_jl "Sai daqui, Sofia. Some. Estou falando sério, não quero te ver na minha frente."
    jump c08_fogueira

label c08_palco:
    "Passei a tarde em cima de uma escada, trocando gelatina vermelha por azul."
    c08_pm "Um pouco mais para a esquerda. A outra esquerda."
    "Lá embaixo, Júlio atravessou o pátio equilibrando três bandejas e fez uma reverência sem derrubar nada."
    jump c08_fogueira

label c08_fogueira:
    "Lá fora, a fogueira já estalava. Júlio abriu espaço no banco, passou o braço pelos meus ombros e encheu minha mão de amendoim."
    c08_jl "Melhor dupla desta escola. Quem discordar paga a próxima rodada!"
    "Alguém começou a distribuir as lanternas, uma para cada um. Era a hora de soltar a minha ou de sumir de fininho."
    menu:
        "Ir até o rio soltar a lanterna":
            jump c08_lanternas
        "Voltar para a sala vazia":
            jump c08_sala_vazia

label c08_lanternas:
    "Na beira do rio, o barro engolia os sapatos. Henrique segurou a armação enquanto eu acendia o pavio, e o papel se encheu de luz."
    c08_he "Faz um pedido. Rápido, que está esquentando."
    "Soltamos juntos. Fiquei vendo até não saber qual das luzes era a nossa."
    return

label c08_sala_vazia:
    "Na sala, sobrou um pedaço de seda amarela no chão. Dobrei um barquinho, por falta de ideia melhor."
    "Pela janela, o céu se encheu de pontinhos. Contei até sessenta e parei, porque sessenta já era bastante."
    return

label c09_start:
    "O carro do empresário Leônidas Bastos despencou do píer na sexta. No domingo, enterraram um caixão lacrado."
    "Na segunda, o caso caiu na mesa da inspetora Norma, com o bilhete nervoso de uma seguradora grampeado em cima."
    menu:
        "Ir ao cemitério":
            jump c09_cemiterio
        "Ir ao escritório da firma":
            jump c09_escritorio

label c09_cemiterio:
    "Irene, a secretária, era a única visita. Trazia flores de plástico."
    c09_ir "Ele tinha alergia às outras."
    c09_no "A senhora parece cansada."
    c09_ir "Ele só descansava no barco, inspetora. Lá na marina do Tamarindo, vaga doze. Agora descansa aqui."
    jump c09_marina

label c09_escritorio:
    "Haviam esvaziado as gavetas com pressa, e a pressa esquece coisas. No fundo da terceira, um recibo da marina do Tamarindo."
    "Aluguel da vaga doze, pago em dinheiro, com data de sábado. Um dia depois do acidente."
    c09_no "Para um morto, é bem pontual."
    "Ela dobrou o recibo e o guardou na carteira."
    jump c09_marina

label c09_marina:
    "O vigia da marina não gostava de perguntas nem de polícia."
    c09_vi "Vaga doze? Não sei de nada. Está vazia faz mês."
    "Norma alisou no balcão o papel carimbado, com a data virada para ele. O homem leu duas vezes e coçou a nuca."
    c09_vi "Pode ser que tenha gente dormindo lá."
    menu:
        "Pedir uma viatura pelo rádio":
            $ c09_chamou_reforco = True
            "A central prometeu quinze minutos. Norma deu dez."
            jump c09_barco
        "Ir sozinha":
            jump c09_barco

label c09_barco:
    "Na cabine, um homem de barba por fazer fritava ovos. Era o mesmo rosto da foto do obituário."
    c09_le "Eu não estava no carro. Soltei o freio e fiquei olhando. O caixão tem areia e duas listas telefônicas."
    c09_le "Iam me matar de verdade, inspetora. Achei melhor me adiantar."
    if c09_chamou_reforco:
        jump c09_delegacia
    else:
        jump c09_conves

label c09_delegacia:
    "A viatura chegou antes de os ovos esfriarem. Na delegacia, Leônidas pediu papel e escreveu durante quatro horas."
    "Nomes, contas, datas. O escrivão foi buscar café duas vezes e esqueceu de beber."
    jump c09_final_manchete

label c09_conves:
    "Conversaram no convés, com a cidade acesa do outro lado da baía."
    c09_le "Se a senhora me prender, não chego vivo ao julgamento."
    "Norma acreditou nele. Era a parte ruim."
    menu:
        "Levá-lo mesmo assim":
            jump c09_final_manchete
        "Desamarrar o barco":
            jump c09_final_fuga

label c09_final_manchete:
    "O jornal de quinta trouxe na capa: MORTO DEPÕE E DERRUBA TRÊS."
    "Norma recortou a página, grampeou no processo e, pela primeira vez no mês, foi almoçar sentada."
    return

label c09_final_fuga:
    "A corda caiu na água sem fazer barulho."
    c09_no "Vaga doze. Vazia faz mês."
    c09_vi "Foi o que eu disse."
    return

label c09_final_irene:
    "Irene esperava na plataforma com duas passagens e um vestido amarelo."
    c09_no "Bonito. A senhora não usa luto?"
    c09_ir "Só usei pelo tempo do contrato."
    "Ela estendeu os pulsos antes que Norma pedisse."
    return

label c10_start:
    "Em Pedra Alta, o forno da padaria apagou no mesmo dia em que um dragão se mudou para o morro."
    c10_bu "Coincidência nenhuma. Ele roubou o nosso fogo!"
    "Cora, que acordava às três para fazer pão, achou que valia perguntar ao dragão."
    menu:
        "Passar no ferreiro antes de subir":
            jump c10_ferreiro
        "Subir o morro agora mesmo":
            jump c10_morro

label c10_ferreiro:
    "O ferreiro não tinha espada que prestasse, mas tinha um sino de cobre."
    "Dizia que dragão respeita visita que se anuncia. Cora pendurou o sino na cintura."
    $ c10_tem_sino = True
    jump c10_morro

label c10_morro:
    "O morro cheirava a enxofre e, estranhamente, a canela. Diante da gruta, o chão estava varrido."
    c10_co "Dragão caprichoso. Já é mais do que posso dizer do burgomestre."
    if c10_tem_sino:
        jump c10_visita
    else:
        jump c10_susto

label c10_visita:
    "Cora balançou o sino. O som correu pela gruta e voltou acompanhado de passos enormes."
    c10_fu "Visita! Com sino! Entre, entre, não repare na bagunça."
    jump c10_gruta

label c10_susto:
    "Cora tropeçou num balde, o balde rolou, e um jato de fogo passou a um palmo do chapéu dela."
    c10_fu "Perdão! Perdão! Achei que fosse um cavaleiro. Eles nunca batem."
    "O dragão ofereceu um banquinho, com tanta vergonha que Cora acabou aceitando."
    jump c10_gruta

label c10_gruta:
    "Ele se chamava Fuligem. Tinha trezentos anos, medo de gansos e um tabuleiro de biscoitos queimados."
    c10_fu "Eu não roubei fogo nenhum. A sua chaminé entupiu com um ninho. Vi daqui de cima."
    c10_co "E os biscoitos?"
    c10_fu "Estou aprendendo."
    menu:
        "Convidar o dragão para a padaria":
            jump c10_final_padaria
        "Oferecer aulas na gruta":
            jump c10_final_gruta

label c10_final_padaria:
    "Tiraram o ninho com cuidado e o puseram na macieira. O forno acendeu com um espirro de Fuligem."
    c10_bu "Isso é permitido?"
    c10_co "Prove o pão e depois me diga."
    "O burgomestre provou. Nunca mais tocou no assunto."
    return

label c10_final_gruta:
    "O ninho saiu da chaminé naquela tarde, e toda terça Cora subia o morro com um avental extra, costurado com três lençóis."
    "Na quinta terça, os biscoitos saíram dourados. Fuligem chorou de alegria e apagou o fogo sem querer."
    c10_co "Acontece. De novo, do começo."
    return

label c11_start:
    "Uma semana depois do enterro do pai, Otávio e Mirela abriram a casa de praia. Tinha areia até dentro do açucareiro."
    "Tia Celeste, que morava no chalé dos fundos havia vinte anos, já estava com o café passado."
    c11_ce "Comam primeiro. Dinheiro se discute de barriga cheia."
    c11_ot "Tem um comprador, Mirela. Ele quer resposta."
    menu:
        "Assinar a autorização de venda":
            jump c11_cartorio
        "Deixar o comprador esperando":
            jump c11_varanda

label c11_cartorio:
    "Otávio assinou sem avisar. Mirela soube pelo rapaz do cartório."
    c11_mi "Você não esperou nem as flores murcharem!"
    "Ela jogou a pasta no peito dele. Tremia inteira."
    c11_mi "Não tenho mais irmão. Entendeu? Enterrei dois."
    jump c11_cozinha

label c11_cozinha:
    "Ele passou a noite sentado do lado de fora do quarto dela. Lá pelas quatro, falou com a porta."
    c11_ot "Eu fiz errado. Estou devendo dinheiro e tive vergonha de contar. Me perdoa."
    "A porta demorou, mas abriu. Conversaram até clarear, e ele rasgou a autorização na frente dela."
    "De manhã Mirela fritou dois ovos e deu a ele o de gema inteira."
    jump c11_mare

label c11_varanda:
    "Ficaram na varanda contando barcos, que era o que o pai fazia quando não queria decidir alguma coisa."
    c11_mi "Ele ia deixar a casa cair antes de vender."
    c11_ot "Ia. E ia dizer que o problema era a maresia."
    "Riram baixo, os dois, sem olhar um para o outro."
    jump c11_mare

label c11_mare:
    "Naquela semana, tia Celeste embrulhou as panelas em jornal, deu o gato à vizinha e entregou o chalé ao novo inquilino."
    c11_ce "A Lígia já pintou o quarto para mim. Amarelo. Recife é quente demais para amarelo, mas vá dizer isso a ela."
    "O ônibus das seis parou na estrada. Ela beijou a testa de cada um e subiu sem olhar para o mar."
    menu:
        "Consertar o telhado":
            jump c11_telhado
        "Mexer nas coisas do pai":
            jump c11_sotao

label c11_telhado:
    "Trocaram quarenta telhas. Otávio descobriu que tinha medo de altura na vigésima."
    c11_mi "Desce daí, eu termino. Você segura a escada e me elogia."
    "No fim da tarde, choveu. Só uma goteira. Consideraram vitória."
    jump c11_sala

label c11_sotao:
    "Num baú, embaixo das redes, Mirela achou um maço de cartas. Outra mulher, outra cidade, um menino chamado Davi."
    "Leu todas em pé. Depois rasgou uma por uma, soluçando, com as mãos cheias de papel picado."
    c11_mi "Quarenta anos de mentira. Eu tenho nojo dele, Otávio. Nojo. Não fala o nome desse homem perto de mim."
    jump c11_sala

label c11_sala:
    "Mirela veio cantarolando da cozinha com uma garrafa de vinho. Deu um beijo no retrato do pai e o endireitou na parede."
    c11_mi "Ao melhor pai que alguém já teve! Anda, Otávio, levanta esse copo."
    "Beberam olhando a maré. Faltava decidir o que fazer com a casa."
    menu:
        "Ficar com ela":
            jump c11_final_rede
        "Vender, de comum acordo":
            jump c11_final_placa

label c11_final_rede:
    "Em dezembro penduraram a rede nova, e a casa encheu de gente."
    "Tia Celeste passou o café, reclamou do pó e distribuiu as canecas, uma para cada mão estendida."
    c11_ot "O mar está subindo. Daqui a cem anos, isso aqui é peixe."
    c11_mi "Então senta logo."
    return

label c11_final_placa:
    "A placa de vendida ficou torta, e nenhum dos dois quis arrumar."
    "Mirela encheu um vidro com areia do açucareiro. Otávio trancou a porta e, por costume, escondeu a chave embaixo do vaso."
    return

label c12_start:
    "Em Marte, a tempestade não faz barulho de chuva. Faz barulho de lixa."
    "Eu estava no controle da comporta leste quando o rádio chiou."
    c12_rv "Aqui é o Ravi. Estou a cem metros. Não enxergo a minha própria mão."
    c12_na "Se você abrir agora, entra areia no filtro de todo mundo. Pense bem."
    menu:
        "Abrir a comporta":
            jump c12_comporta
        "Esperar o vento baixar":
            jump c12_espera

label c12_comporta:
    "Abri. Entraram duas toneladas de poeira e, no meio delas, o Ravi, de joelhos."
    c12_rv "Cem metros. Eu contei errado. Eram trezentos."
    "Naomi cortou a luva rasgada e enfaixou a mão dele sem dizer que eu tinha feito bem. Sem dizer que eu tinha feito mal, também."
    jump c12_refeitorio

label c12_espera:
    "O vento baixou depois de nove horas. O rádio tinha parado na segunda."
    "Seguimos o sinal do traje até uma duna que não existia na véspera. Cavamos em turnos."
    "Naomi se ajoelhou, desligou o localizador e anotou um horário no caderno."
    jump c12_refeitorio

label c12_refeitorio:
    "No refeitório, a ração de água caiu para dois copos. Ninguém reclamou alto, o que era pior."
    c12_go "Alguém nesta colônia está gastando mais do que declara. Quero saber quem, antes da assembleia."
    menu:
        "Inspecionar a estufa":
            jump c12_estufa
        "Ler os registros do encanamento":
            jump c12_arquivo

label c12_estufa:
    "Os tomates estavam lindos. Lindos demais. A terra chegava a brilhar de tão molhada."
    c12_na "Antes que pergunte: fui eu que autorizei. Sem tomate, escorbuto."
    "Ela tinha razão, e ter razão não enchia copo."
    jump c12_assembleia

label c12_arquivo:
    "Três meses de números. Na quarta página, a residência oficial bebia por doze pessoas."
    $ c12_viu_registros = True
    "Reli a linha até ter certeza, e depois mais uma vez, até ter medo."
    jump c12_assembleia

label c12_assembleia:
    "Todos os noventa e um lugares do salão estavam marcados. A governadora pediu silêncio."
    c12_go "Antes da pauta, um minuto pelo nosso colega Ravi, que o deserto levou."
    "Alguém tinha posto um capacete sobre a cadeira vazia. Durante um minuto, só se ouviu o filtro de ar."
    jump c12_votacao

label c12_votacao:
    c12_go "A proposta é simples. Racionar por mais um ano ou evacuar para a estação orbital."
    "Os olhos foram parando em mim, um a um, porque eu ainda não tinha levantado a mão."
    menu:
        "Ler em voz alta o consumo da residência oficial" if c12_viu_registros:
            "Li os números sem levantar a voz. Quando terminei, a governadora já tinha se sentado."
            jump c12_final_cupula
        "Pedir que Naomi defenda a estufa" if c12_naomi_aliada:
            c12_na "Um ano. Me deem um ano e eu dou comida e água."
            jump c12_final_cupula
        "Votar pela evacuação":
            jump c12_final_orbita

label c12_final_cupula:
    "No verão seguinte, a colônia elegeu um conselho de cinco e um tomateiro honorário."
    "A água continuou pouca. Mas agora a conta ficava pregada na porta do refeitório, para quem quisesse ler."
    return

label c12_final_orbita:
    "Da estação, Marte parecia uma moeda esquecida no fundo do bolso."
    c12_na "Trouxe sementes. Não conte a ninguém."
    "Não contei. Reguei, inclusive."
    return

label c13_start:
    "Jô passou no mestrado em Florianópolis e levou embora a única panela de pressão da república."
    c13_jo "Dois anos, gente. Vocês sobrevivem."
    "Do portão, eu, Murilo e dona Cida, a dona da casa, acenamos até o ônibus dobrar a avenida."
    menu:
        "Conferir as contas do mês":
            jump c13_despensa
        "Estender a roupa com a dona Cida":
            jump c13_area_servico

label c13_despensa:
    "O pote do aluguel estava vazio. Vazio mesmo, com a tampa do lado."
    c13_be "Cadê o dinheiro, Murilo?"
    c13_mu "Eu ia repor."
    "Gritei coisas que a vizinhança inteira anotou. Disse que ele era um parasita e que eu não dividia teto com ladrão."
    jump c13_conserto

label c13_area_servico:
    "Dona Cida pendurava meia como quem faz joalheria."
    c13_ci "Esta casa já teve onze estudantes. Todo mundo vai embora, Bel. A graça é quem escreve depois."
    "Murilo apareceu com os pregadores na boca e tentou falar assim mesmo."
    jump c13_carta

label c13_conserto:
    "Dois dias sem uma palavra. No terceiro, Murilo pôs o dinheiro na mesa, com um comprovante de farmácia."
    c13_mu "Era o remédio do meu pai. Eu devia ter pedido. Desculpa, Bel, de verdade."
    c13_be "Desculpa pelo ladrão. E pelo parasita. O resto eu mantenho."
    "Ele riu, eu ri, e acabamos dividindo um miojo na escada, ombro com ombro."
    jump c13_carta

label c13_carta:
    "Em maio chegou um envelope com areia dentro."
    c13_jo "Queridos: aqui venta, o orientador é doido e eu aprendi a fazer tainha. A panela está bem, manda lembranças. Saudade, Jô."
    "Murilo leu em voz alta, imitando o sotaque novo que ela jurava não ter."
    menu:
        "Responder chamando a Jô para a festa junina":
            $ c13_convidou_jo = True
            "Escrevi quatro páginas e desenhei uma fogueira na margem."
            jump c13_cochilo
        "Pregar a carta na geladeira":
            jump c13_cochilo

label c13_cochilo:
    "Adormeci no sofá com a televisão ligada. Jô estava sentada no braço do móvel, descascando uma tangerina."
    c13_jo "Você trocou a cortina."
    c13_be "Troquei. Você ainda está em Florianópolis?"
    "A tangerina virou um passarinho, e eu acordei com o controle remoto marcado na bochecha."
    jump c13_festa

label c13_festa:
    "Dona Cida montou a festa no quintal: bandeirinha de jornal, quentão de verdade e um santo emprestado."
    "Murilo ficou encarregado da fogueira e de não queimar o varal."
    if c13_convidou_jo:
        jump c13_final_portao
    else:
        jump c13_final_sofa

label c13_final_portao:
    "Às oito, bateram palma no portão. Jô tinha viajado a noite inteira e trazia a panela de pressão no colo."
    c13_jo "Semana de folga. Vim pelo milho."
    "Dona Cida pôs mais um prato. Murilo chorou e culpou a fumaça."
    return

label c13_final_sofa:
    "Sobrou canjica para uma semana. Comemos no sofá, eu e Murilo, debaixo do mesmo cobertor de sempre."
    c13_mu "Vai ser a gente indo embora, um dia."
    c13_be "Vai. Passa a canela."
    return

label c14_start:
    "O acampamento Pedra Funda fechou em 1998, e a placa ainda dizia BEM-VINDOS. Nádia parou o carro embaixo dela."
    "Valter, que tinha sido monitor ali, conhecia cada pedra. Tomé só queria nadar."
    c14_to "Último a chegar no lago lava a louça!"
    menu:
        "Ir com eles ao lago":
            jump c14_lago
        "Chamar todo mundo para a cabana":
            jump c14_cabana

label c14_lago:
    "Tomé mergulhou do trapiche e a água se fechou sem uma onda. Rimos. Depois paramos de rir."
    "Valter o trouxe para a margem quando já escurecia. A pele estava fria, e os olhos, cheios de areia."
    c14_nd "Ele não respira. Gael, ele não respira faz tempo."
    "Nós o deixamos no barracão dos barcos, enrolado num cobertor."
    jump c14_trilha

label c14_cabana:
    "Jogamos truco à luz de vela. Tomé roubava mal e ganhava assim mesmo."
    c14_va "Antigamente a gente ouvia um assobio a esta hora. Os monitores diziam que era a pedra respirando."
    "O assobio veio, como se tivesse esperado a deixa."
    $ c14_ouviu_assobio = True
    jump c14_trilha

label c14_trilha:
    "De manhã o carro não pegou e o celular não tinha sinal. Valter falou em subir até o mirante, onde às vezes dava para ligar."
    "Fomos em fila pela mata. Tomé ia na frente, chutando pedrinhas e conferindo a tela a cada curva."
    c14_nd "Ninguém sai da trilha. Combinado?"
    jump c14_mirante

label c14_mirante:
    "Do mirante se via o lago inteiro, redondo como um olho."
    "O assobio subiu de baixo. Valter deu um passo para ouvir melhor, depois outro, e o segundo não tinha chão."
    $ c14_ouviu_assobio = True
    "Descemos pela encosta até onde ele estava. Nádia tirou o próprio casaco, cobriu o rosto dele e ficou ali, dizendo o nome do filho que ele tinha."
    menu:
        "Tentar o carro de novo":
            jump c14_estrada
        "Procurar abrigo na capela":
            jump c14_capela

label c14_estrada:
    "O motor tossiu quatro vezes e pegou. Nádia dirigiu com os faróis apagados, por pedido meu."
    c14_ga "Se alguém assobiar, não abaixa o vidro."
    "A mesma árvore passou por nós três vezes. Na quarta, havia uma placa."
    menu:
        "Seguir a placa":
            jump c14_final_asfalto
        "Parar e voltar a pé":
            jump c14_capela

label c14_capela:
    "A capela tinha perdido o telhado, mas não as paredes. Entramos correndo."
    "Valter arrastou o banco mais pesado contra a porta e encostou as costas nele, ofegante."
    c14_nd "Silêncio agora. Silêncio."
    "Lá fora o assobio deu uma volta completa em torno de nós, sem pressa nenhuma."
    jump c14_final_amanhecer

label c14_final_asfalto:
    "O asfalto apareceu de repente, com caminhão, buzina e cheiro de borracha."
    "Nádia só parou no posto. Ficamos olhando a bomba de gasolina como se fosse um altar."
    return

label c14_final_amanhecer:
    "Quando clareou, o assobio parou. Na terra em volta da capela não havia pegadas, só um sulco perfeito, em círculo."
    c14_ga "A gente pode ir?"
    "Ninguém respondeu, e eu entendi que a pergunta não tinha sido para nós."
    return

label c15_start:
    "Lívia trabalhava na biblioteca municipal havia dois meses quando encontrou o primeiro bilhete, dentro de um atlas."
    "Dizia: 'Página 40. A ilha não existe. Alguém mais notou?'"
    menu:
        "Responder no verso":
            $ c15_respondeu = True
            "Ela escreveu: 'Notei. E a legenda está em dinamarquês.' Depois devolveu o atlas à estante."
            jump c15_balcao
        "Perguntar ao seu Amauri":
            jump c15_balcao

label c15_balcao:
    "Seu Amauri cuidava do balcão desde que os livros eram emprestados com carimbo."
    c15_se "Bilhete em atlas? Isso é coisa de quem tem tempo. Ou de quem não tem com quem falar."
    "Ele empurrou os óculos para cima e voltou às palavras cruzadas, com um sorrisinho."
    if c15_respondeu:
        jump c15_corredor_mapas
    else:
        jump c15_ficha

label c15_corredor_mapas:
    "Na quinta, havia resposta: 'Dinamarquês! Então a culpa é dos vikings. Corredor 7, livro sobre faróis.'"
    "No livro sobre faróis, outro bilhete. No das marés, mais um. Lívia almoçou em pé a semana inteira."
    jump c15_mesa_janela

label c15_ficha:
    "Lívia puxou a ficha do atlas. Um único leitor, toda terça e quinta: Heitor M."
    c15_lv "Terça e quinta. Hoje é quinta."
    "Seu Amauri tossiu de um jeito que não era tosse."
    jump c15_mesa_janela

label c15_mesa_janela:
    "Na mesa da janela, um rapaz de suéter verde tentava dobrar um mapa e perdia."
    c15_lv "Pelo vinco, não pela força."
    c15_ht "Você veio por causa do atlas. Ou então eu estou passando muita vergonha."
    menu:
        "Contar que trabalho aqui":
            jump c15_final_terca
        "Pedir que ele mostre a ilha":
            jump c15_final_ilha

label c15_final_terca:
    c15_lv "Trabalho. E bilhete em livro dá multa, sabia?"
    c15_ht "Quanto?"
    c15_lv "Um café. Terça."
    "Seu Amauri preencheu a última linha das cruzadas e anotou a data no calendário."
    return

label c15_final_ilha:
    "Ele abriu o atlas na página 40. A ilha era do tamanho de uma migalha."
    c15_ht "Cartógrafo antigo inventava lugar para pegar quem copiava. É uma mentira de estimação."
    "Lívia puxou uma cadeira. Ficaram até apagarem as luzes, dando nome às ruas."
    return

label c16_start:
    "O navio Garça encostou em Vila do Sal com o porão vazio e a tripulação de mau humor."
    "Inês tinha um mapa da ilha de Orun, que muda de lugar conforme a maré. Faltava saber como segui-la."
    c16_pi "Capitã, eu ouvi falar de um mercado. E de uma taverna. Mais da taverna."
    menu:
        "Ir ao mercado":
            jump c16_mercado
        "Ir à taverna":
            jump c16_taverna

label c16_mercado:
    "Uma velha sem sobrancelhas vendia bússolas de osso. A agulha não apontava para o norte: apontava para o que se move."
    c16_ine "Quanto?"
    "Custou o anel do primeiro marido. Inês achou barato e amarrou a bússola no cinto."
    jump c16_cais

label c16_taverna:
    "Na taverna, um marinheiro jurou ter dormido em Orun e acordado em alto-mar, sem sair da cama."
    "Pipo pagou a rodada e anotou tudo num guardanapo: o cheiro de louro, as aves brancas, os rochedos em forma de dentes."
    jump c16_cais

label c16_cais:
    "No cais, Salomão, o cartógrafo, pôs os livros numa carroça."
    c16_sa "A universidade de Montalvo me deu a cadeira de geografia, capitã. Fica do outro lado da serra. Lá, pelo menos, a terra não sai do lugar."
    c16_ine "Vai sentir falta do balanço."
    "Ele apertou a mão dela, entregou a Pipo o compasso velho e subiu ao lado do carroceiro. A Garça zarpou na maré da tarde."
    jump c16_mar_aberto

label c16_mar_aberto:
    "Três dias de azul. No quarto, o mapa ficou úmido e a ilha mudou de lugar no papel."
    c16_pi "Norte tem pedra. Sul não tem nada."
    c16_ine "É do nada que eu desconfio."
    menu:
        "Rumo norte, pelas pedras":
            jump c16_rochedos
        "Rumo sul, pelas águas paradas":
            jump c16_calmaria

label c16_calmaria:
    "O vento morreu. As velas pendiam como roupa esquecida, e o mar virou vidro."
    c16_pi "Capitã, aquela gaivota está parada no ar."
    menu:
        "Mandar remar":
            jump c16_sargaco
        "Esperar o vento":
            jump c16_calmaria

label c16_sargaco:
    "Remaram até as mãos abrirem. O sargaço se fechava atrás da popa e se abria à frente, gentil como um criado."
    "Ao anoitecer, a água clareou, lisa, sem uma ruga. A gaivota continuava no mesmo lugar."
    jump c16_calmaria

label c16_rochedos:
    "Os rochedos surgiram da espuma, e mudavam de posição a cada onda."
    "Inês abriu na palma a tampa de osso. A agulha tremeu, girou e foi acompanhando a passagem, que andava entre as pedras."
    c16_ine "Dois graus a bombordo. Agora três. Ninguém respira."
    "A quilha raspou uma vez só."
    jump c16_ilha

label c16_ilha:
    "Orun cheirava a louro. A areia era tão branca que doía."
    "Enquanto Pipo amarrava o bote, Salomão já tinha aberto o pergaminho sobre uma pedra e riscava o contorno da praia, com a língua entre os dentes."
    c16_ine "Depressa. Ela não vai ficar aqui para sempre."
    menu:
        "Subir até o templo":
            jump c16_final_templo
        "Encher os barris de água e partir":
            jump c16_final_barris

label c16_final_templo:
    "No templo não havia ouro, só uma parede com os nomes de todos os navios que chegaram ali. O último, ainda fresco, era Garça."
    "Inês passou o polegar na letra inicial. A ilha se mexeu, de leve, como quem se ajeita para dormir."
    return

label c16_final_barris:
    "A água de Orun não acaba no barril. Pipo demorou um mês para perceber, e mais um para ter coragem de contar."
    c16_ine "Então estamos ricos, menino."
    c16_pi "De água, capitã?"
    c16_ine "Pergunte isso a alguém no meio do mar."
    return

label c17_start:
    "Voltei ao conservatório depois de doze anos, para o concerto em memória do maestro Anselmo, que nos deixou na primavera passada."
    "Os azulejos eram os mesmos. Eu é que tinha diminuído."
    "Paula, a violinista que tocaria comigo, ainda não tinha chegado."
    menu:
        "Experimentar o piano do auditório":
            jump c17_auditorio
        "Visitar a sala das partituras":
            jump c17_arquivo

label c17_auditorio:
    "O lá do meio continuava desafinado, com a teimosia de sempre. Toquei umas escalas para o teatro vazio."
    "O zelador parou a vassoura e ouviu até o fim. Foi o meu melhor público em anos."
    jump c17_bastidores

label c17_arquivo:
    "Abri a gaveta do Brahms, e o cheiro de papel velho me levou de volta aos dezenove anos."
    "Naquele inverno, o maestro batia o compasso na minha cadeira com uma colher de chá."
    c17_an "Você toca como quem pede licença, Vera. Entre sem bater."
    "Fechei a gaveta. Doze anos depois, a dedicatória dele ainda estava na primeira folha, e levei a partitura comigo."
    $ c17_achou_partitura = True
    jump c17_bastidores

label c17_bastidores:
    "Encontrei Paula sentada no chão dos bastidores, com o violino largado a um metro dela."
    c17_pa "Não sinto dois dedos da mão esquerda. O médico disse que não volta. Que não volta, Vera."
    "Ela chorava sem som, com a boca aberta, como se faltasse ar."
    c17_pa "Acabou. Eu nunca mais quero pisar num palco."
    jump c17_camarim

label c17_camarim:
    "Paula rodopiava diante do espelho do camarim com o vestido vermelho, rindo do barulho da saia."
    c17_pa "Olha isto! Nasci para usar isto! Mal posso esperar para as luzes acenderem."
    "No palco, os técnicos testavam as luzes. Era hora do último ensaio."
    menu:
        "Ensaiar com ela no palco":
            jump c17_ensaio_geral
        "Ensaiar sozinha, de portas fechadas":
            jump c17_ensaio_so

label c17_ensaio_geral:
    "O produtor queria saber qual peça abriria a noite."
    c17_ver "Depende do que eu tiver coragem de tocar."
    "Paula tamborilou no encosto da cadeira os primeiros compassos de Brahms e esperou."
    if c17_achou_partitura:
        jump c17_noturno

label c17_ensaio_so:
    "Toquei de olhos fechados até errar, e depois toquei o erro de propósito."
    "Ninguém bateu na porta. Agradeci por isso."
    jump c17_noturno

label c17_noturno:
    "Faltava meia hora. Encostei a cabeça na tampa do piano e cochilei."
    c17_an "Ainda pedindo licença?"
    "O maestro mexia o chá com a colher de sempre. A sala era o palco, e o palco era a cozinha da minha infância. Acordei com a campainha do segundo sinal."
    menu:
        "Entrar sem esperar o anúncio":
            jump c17_final_aplauso
        "Pedir um minuto de silêncio ao público":
            jump c17_final_silencio

label c17_final_aplauso:
    "Sentei e toquei antes que a plateia terminasse de tossir. O lá do meio desafinou no lugar certo."
    "O aplauso veio tarde, de uma vez, como chuva. Na primeira fila, alguém tinha deixado uma xícara de chá na poltrona vazia."
    return

label c17_final_silencio:
    "Seiscentas pessoas em silêncio fazem um som parecido com o mar."
    c17_ver "Ele diria que entramos atrasados."
    "Riram, choraram, e eu comecei."
    return

label c18_start:
    "O noturno da serra saiu com sete passageiros e vinte minutos de atraso. Baltazar, o chefe do trem, furava bilhetes como quem assina sentenças."
    "Agnes, aposentada da perícia, tinha prometido à filha que não ia se meter em nada."
    menu:
        "Jantar no vagão-restaurante":
            jump c18_restaurante
        "Procurar a sua cabine":
            jump c18_cabine

label c18_restaurante:
    "O coronel Prado devolveu o chá pela terceira vez."
    c18_cp "Morno! Nesta companhia até o incêndio seria morno!"
    "Na mesa ao lado, uma moça pálida chamada Miriam levava a mão ao peito a cada solavanco."
    c18_mr "É só o coração. Ele não gosta de serra."
    jump c18_corredor

label c18_cabine:
    "A cabine sete era estreita e já tinha dona: uma moça pálida, Miriam, que se desculpou pela confusão e saiu."
    "No banco ficou um vidrinho de gotas para o coração. Agnes o guardou na bolsa para devolver assim que a visse."
    "Pela parede, ouvia-se o coronel Prado reclamar do chá."
    jump c18_corredor

label c18_corredor:
    "Às duas da manhã, Baltazar bateu na porta de Agnes. Segurava o quepe com as duas mãos."
    c18_ba "A senhora entende dessas coisas. É o coronel."
    "Prado estava recostado no leito, com a xícara ainda morna no pires. Agnes fechou-lhe os olhos e puxou o lençol até em cima."
    c18_ag "Ninguém mais toma chá neste trem."
    menu:
        "Revistar o vagão de bagagens":
            jump c18_bagageiro
        "Tomar ar na plataforma":
            jump c18_plataforma

label c18_bagageiro:
    "Na mala do coronel havia um gravador de rolo, com uma etiqueta da véspera. Agnes apertou o botão."
    c18_cp "Se ouvirem isto, é porque ela embarcou. Não confiem na moça. Nem no homem do quepe."
    "A fita estalou e terminou. Agnes deixou o gravador onde estava e fechou a mala."
    jump c18_vagao_leito

label c18_plataforma:
    "Na plataforma, o vento cortava. Baltazar fumava de costas para ela."
    c18_ba "Vinte e dois anos de linha. O coronel mandou demitir meu irmão, sabia?"
    c18_ag "Não sabia. Agora sei."
    jump c18_vagao_leito

label c18_vagao_leito:
    "Um baque no vagão-leito. Miriam tinha caído entre as poltronas, com os lábios roxos."
    "Agnes sustentou a nuca dela e contou doze gotas debaixo da língua. Esperou. A cor foi voltando, devagar."
    c18_mr "A senhora não devia ter me ajudado."
    "O trem começava a descer. Dava tempo de puxar o freio na próxima parada."
    menu:
        "Mandar parar o trem":
            jump c18_estacao
        "Deixar que chegue à capital":
            jump c18_final_capital

label c18_estacao:
    "Parou numa estação sem nome, coberta de neblina. Baltazar mandou descer todo mundo para a contagem."
    "Agnes percorreu a fila com a lanterna do chefe do trem: um padre, duas irmãs, Miriam enrolada na manta. O coronel Prado batia a cinza do charuto no trilho e olhava o relógio."
    c18_ag "Alguém aqui não comprou bilhete para a volta."
    jump c18_final_neblina

label c18_final_neblina:
    "Quando a neblina abriu, o quepe de Baltazar estava pendurado no gancho da plataforma, e Baltazar não estava em parte alguma."
    "Agnes pendurou a lanterna ao lado do quepe. Prometera não se meter, e de certa forma tinha cumprido."
    return

label c18_final_capital:
    "Na capital, Miriam esperou que todos descessem."
    c18_mr "Ele expulsou meus pais da terra deles. Eu só pus açúcar no chá. O açúcar era meu."
    "Agnes chamou o guarda, mas antes lhe comprou um café com leite."
    return

label c18_final_ponte:
    "No meio da ponte, o trem parou por conta própria. Lá embaixo, o rio não se via, só se ouvia."
    c18_ba "Fim da linha, dona Agnes."
    "Ela olhou o relógio. Pela primeira vez em vinte e dois anos, o noturno estava na hora."
    return

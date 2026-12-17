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

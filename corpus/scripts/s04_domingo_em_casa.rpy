define ta = Character("Tânia")
define ra = Character("Rafael")
define lo = Character("Dona Lourdes")

label start:
    "Domingo era dia de frango com quiabo na casa da mãe. Rafael esperou todo mundo se servir."
    ra "Consegui o emprego em Lisboa. Contrato de três anos."
    "Dona Lourdes continuou mexendo o arroz, que já estava pronto fazia tempo."
    menu:
        "Dar os parabéns ao meu irmão":
            ta "Vai, Rafa. Alguém desta família tem que conhecer o mar do outro lado."
            jump aeroporto
        "Dizer que ele está fugindo":
            jump discussao

label discussao:
    ta "E quem leva a mãe no médico? Eu, de novo?"
    ra "Eu mando dinheiro, Tânia."
    ta "Dinheiro não segura a mão de ninguém."
    "Ele largou o guardanapo no prato e saiu batendo o portão."
    "Levamos duas semanas para voltar a nos falar. Foi ele quem ligou primeiro, e choramos os dois feito bobos."
    jump aeroporto

label aeroporto:
    "No aeroporto, a mãe enfiou um pote de doce de leite na mochila dele, apesar dos meus avisos sobre a alfândega."
    ra "São três anos. Passa voando."
    "O avião subiu às dez e quarenta. Dona Lourdes ficou olhando o painel até o voo sumir da lista."
    menu:
        "Passar a tarde com a mãe":
            jump casa
        "Voltar para a padaria":
            jump padaria

label casa:
    "Fizemos café para três, por costume, e jogamos uma xícara fora."
    "No dia seguinte o telefone tocou cedo. A ligação chiava."
    ra "Cheguei. Faz um frio danado e o padeiro me chamou de rapaz."
    lo "Está comendo direito?"
    jump consulta

label padaria:
    "Sovei massa até os braços reclamarem. Padaria é bom para isso: ninguém estranha se você bate em alguma coisa."
    "Quando cheguei em casa, a mãe tinha posto três pratos na mesa. Guardei um sem comentar."
    jump consulta

label consulta:
    "Em março ela esqueceu o caminho da feira. Em abril, o nome da vizinha."
    "O médico falou devagar, empurrando a caixa de lenços para o meu lado."
    lo "Não precisa dessa cara, filha. Eu ainda sei quem você é."
    menu:
        "Contar ao Rafael":
            jump ligacao
        "Não preocupar ninguém por enquanto":
            jump silencio

label ligacao:
    "Ele atendeu no terceiro toque, com barulho de bonde atrás."
    ra "Há quanto tempo você sabe?"
    ta "Desde quinta."
    "Ouvi meu irmão respirar do outro lado do oceano. Depois ele pediu para falar com a mãe, e eu passei o telefone."
    jump aniversario

label silencio:
    "Respondi às mensagens dele com figurinhas e fotos do cachorro."
    "Toda noite eu ensaiava a conversa. Toda noite a mãe perguntava se o Rafa já tinha jantado."
    ta "Já, mãe. Já jantou."

label aniversario:
    "Dois meses depois, setenta anos. A sala ficou pequena para tanto primo."
    "Dona Lourdes usou o vestido azul e perguntou duas vezes de quem era a festa."
    "Rafael acendeu as velas, queimou a ponta do dedo no fósforo e foi o primeiro a puxar o parabéns."
    menu:
        "Servir o bolo":
            jump final_mesa
        "Buscar o álbum de fotografias":
            jump final_album

label final_mesa:
    "O bolo afundou no meio, como todos os bolos que eu faço para a família."
    lo "Está uma delícia. Quem fez?"
    ta "Foi a senhora, mãe. Eu só copiei."
    return

label final_album:
    "Ela parou numa foto de 1982, os dois filhos sem dentes, e passou a mão por cima."
    lo "Esses eu conheço."
    "Fiquei do lado dela até a última página."
    return

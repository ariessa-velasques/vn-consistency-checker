define ke = Character("Kelly")
define ro = Character("Rosana")
define tt = Character("Tati")
define tr = Character("Treinador Nilo")
default treinou_penalti = False

label start:
    "O time de futsal da Vila Aparecida tinha sete jogadoras, cinco camisas iguais e uma vaga na semifinal."
    tr "Quem quiser ganhar, fica até mais tarde."
    "Rosana, a capitã, amarrou a chuteira de novo."
    menu:
        "Ficar e treinar pênalti":
            $ treinou_penalti = True
            "Kelly, a goleira, pegou todos. Todos."
            jump vestiario
        "Ir para casa descansar":
            jump vestiario

label vestiario:
    "Na quarta-feira, Kelly, a goleira, juntou o time no vestiário."
    ke "O clube de Goiânia me contratou. Me mudo amanhã, já tem até alojamento."
    "No dia seguinte, o time inteiro foi vê-la embarcar. Ela levou as luvas e deixou a camisa um pendurada no gancho."
    jump semifinal

label semifinal:
    "Sem goleira, improvisaram com a Tati, que tinha medo de bola."
    tr "É só abrir os braços, Tati. O resto a gente reza."
    if treinou_penalti:
        jump penaltis
    else:
        jump prorrogacao

label penaltis:
    "Empate, pênaltis. Rosana bateu o último no canto que tinha treinado, e a bola entrou chorando."
    ro "Final! A gente está na final!"
    jump final_jogo

label prorrogacao:
    "Na prorrogação, Tati levou uma bolada no rosto e caiu encolhida na linha do gol."
    tt "Me tirem daqui. Toda vez que alguém corre para mim, eu acho que vou morrer. Nunca mais, ouviram? Nunca mais."
    "Tremia tanto que duas colegas a carregaram para o banco. A Vila ganhou assim mesmo, com um gol contra da zagueira adversária."
    jump churrasco

label churrasco:
    "Do ginásio foram direto para o churrasco, na rua do treinador. Tati se plantou entre dois tijolos e abriu os braços, às gargalhadas."
    tt "Mais forte! Chuta na minha cara, que eu adoro!"
    tr "Alguém dê uma linguiça para essa menina."
    jump final_jogo

label final_jogo:
    "Ginásio lotado na final. Faltando dez segundos, a atacante delas chutou no ângulo."
    "Kelly voou e espalmou para fora. O apito soou por cima do grito da torcida."
    ro "Campeãs! Vila Aparecida é campeã!"
    return

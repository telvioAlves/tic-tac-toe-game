TABULEIRO_INTRODUCAO = [
    " _________________ \n|",
    "     |     |     |\n|  ",
    "1", "  |  ", "2", "  |  ", "3", "  |\n|",
    "_____|_____|_____|\n|",
    "     |     |     |\n|  ",
    "4", "  |  ", "5", "  |  ", "6", "  |\n|",
    "_____|_____|_____|\n|",
    "     |     |     |\n|  ",
    "7", "  |  ", "8", "  |  ", "9", "  |\n|",
    "_____|_____|_____|"
]

TABULEIRO_INICIAL = [
    " _________________ \n|",
    "     |     |     |\n|  ",
    " ", "  |  ", " ", "  |  ", " ", "  |\n|",
    "_____|_____|_____|\n|",
    "     |     |     |\n|  ",
    " ", "  |  ", " ", "  |  ", " ", "  |\n|",
    "_____|_____|_____|\n|",
    "     |     |     |\n|  ",
    " ", "  |  ", " ", "  |  ", " ", "  |\n|",
    "_____|_____|_____|"
]

ESPACOS_DISPONIVEIS_INICIAIS = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

RELACAO_ESPACO_TABULEIRO = {
    '1': 2,
    '2': 4,
    '3': 6,
    '4': 10,
    '5': 12,
    '6': 14,
    '7': 18,
    '8': 20,
    '9': 22
}

espacos_disponiveis = ESPACOS_DISPONIVEIS_INICIAIS.copy()
tabuleiro_jogo = TABULEIRO_INICIAL.copy()
vez_jogador = True

jogador_1 = {}
jogador_2 = {}
jogadores_prontos = []

def definirJogadores():

    config_jogador_1 = {}  
    config_jogador_2 = {}
    jogadores_configurados = []

    nome_provisorio = input("\nInsira o nome do(a) jogador(a) 1:\n")
    
    simbolo_provisorio = int(input(f"\n{nome_provisorio}, você deseja jogar com que símbolo? Informe apenas 1 ou 2:\n"
                                "1: X    2: O\n"))

    while simbolo_provisorio != 1 and simbolo_provisorio != 2:
        simbolo_provisorio = int(input("\nPor favor, insira apenas 1 ou 2:\n"
                                "1: X    2: O\n\n"))
        
    if simbolo_provisorio == 1:    
        simbolo_provisorio = "X"
    else:
        simbolo_provisorio = "O"

    config_jogador_1['nome'] = nome_provisorio
    config_jogador_1['simbolo'] = simbolo_provisorio

    if config_jogador_1['simbolo'] != "X":
        simbolo_provisorio = "X"
    else:
        simbolo_provisorio = "O"

    nome_provisorio = input(f"\nO símbolo de {config_jogador_1['nome']} será {config_jogador_1['simbolo']}, enquanto o(a) jogador(a) 2 utilizará o símbolo {simbolo_provisorio}. Informe o nome do(a) jogador(a) 2:\n")

    config_jogador_2['nome'] = nome_provisorio
    config_jogador_2['simbolo'] = simbolo_provisorio

    jogadores_configurados.append(config_jogador_1)
    jogadores_configurados.append(config_jogador_2)

    return jogadores_configurados


def apresentarJogadores():

    print(f"\nJogadores selecionados!\n\n"
      "---- Jogador 1 ----\n"
      f"Nome: {jogador_1['nome']}\n"
      f"Símbolo: {jogador_1['simbolo']}\n\n"
      "---- Jogador 2 ----\n"
      f"Nome: {jogador_2['nome']}\n"
      f"Símbolo: {jogador_2['simbolo']}\n")


def inserirSimbolo(simbolo_inserido):
    if vez_jogador:
        tabuleiro_jogo[RELACAO_ESPACO_TABULEIRO[simbolo_inserido]] = "X"
    else:
        tabuleiro_jogo[RELACAO_ESPACO_TABULEIRO[simbolo_inserido]] = "O"

    espacos_disponiveis.remove(simbolo_inserido)


def mostrarOpcoesTabuleiro():
    print(f"Espaços disponíveis: {", ".join(espacos_disponiveis)}")
    print(f"\n{"".join(tabuleiro_jogo)}\n\n")


def verificaVitoria():
    if \
    (tabuleiro_jogo[2] != " " and (tabuleiro_jogo[2] == tabuleiro_jogo[4] and tabuleiro_jogo[2] == tabuleiro_jogo[6])) or \
    (tabuleiro_jogo[10] != " " and (tabuleiro_jogo[10] == tabuleiro_jogo[12] and tabuleiro_jogo[10] == tabuleiro_jogo[14])) or \
    (tabuleiro_jogo[18] != " " and (tabuleiro_jogo[18] == tabuleiro_jogo[20] and tabuleiro_jogo[18] == tabuleiro_jogo[22])) or \
    (tabuleiro_jogo[2] != " " and (tabuleiro_jogo[2] == tabuleiro_jogo[10] and tabuleiro_jogo[2] == tabuleiro_jogo[18])) or \
    (tabuleiro_jogo[4] != " " and (tabuleiro_jogo[4] == tabuleiro_jogo[12] and tabuleiro_jogo[4] == tabuleiro_jogo[20])) or \
    (tabuleiro_jogo[6] != " " and (tabuleiro_jogo[6] == tabuleiro_jogo[14] and tabuleiro_jogo[6] == tabuleiro_jogo[22])) or \
    (tabuleiro_jogo[2] != " " and (tabuleiro_jogo[2] == tabuleiro_jogo[12] and tabuleiro_jogo[2] == tabuleiro_jogo[22])) or \
    (tabuleiro_jogo[6] != " " and (tabuleiro_jogo[6] == tabuleiro_jogo[12] and tabuleiro_jogo[6] == tabuleiro_jogo[18])):
        return False
    else:
        return True
        
    
def verificaEmpate():
    if \
    tabuleiro_jogo[2] != " " and \
    tabuleiro_jogo[4] != " " and \
    tabuleiro_jogo[6] != " " and \
    tabuleiro_jogo[10] != " " and \
    tabuleiro_jogo[12] != " " and \
    tabuleiro_jogo[14] != " " and \
    tabuleiro_jogo[18] != " " and \
    tabuleiro_jogo[20] != " " and \
    tabuleiro_jogo[22] != " ":
        return True
    else:
        return False
    

print("\n\nOlá, sejam bem vindos(as) ao jogo da velha!!\n"
      "Para jogar este jogo, são necessários dois jogadores, e o jogador 1 sempre começa.\n")

jogadores_prontos = definirJogadores()

jogador_1 = jogadores_prontos[0]
jogador_2 = jogadores_prontos[1]

apresentarJogadores()

print(f"O tabuleiro a seguir possui espaços representados por números:\n"
      f"{"".join(TABULEIRO_INTRODUCAO)}\n\n"
      "Para inserir um símbolo em um espaço, cada jogador em sua respectiva vez deve informar o número do espaço que deseja.\n\n"
      "O jogo começará!\n")


rodando = True

while rodando:
    
    if vez_jogador:
        print(f"{jogador_1['nome']}, é a sua vez.\n")
    else:
        print(f"{jogador_2['nome']}, é a sua vez.\n\n")

    posicao_permitida = True

    while posicao_permitida:

        if vez_jogador:
            print(f"Em que espaço deseja colocar um {jogador_1['simbolo']}?\n")
            mostrarOpcoesTabuleiro()
            espaco_selecionado = input("Informe o espaço: ")

        else:
            print(f"Em que espaço deseja colocar um {jogador_2['simbolo']}?\n")
            mostrarOpcoesTabuleiro()
            espaco_selecionado = input("Informe o espaço: ")


        if espaco_selecionado in ESPACOS_DISPONIVEIS_INICIAIS:

            if espaco_selecionado in espacos_disponiveis:

                inserirSimbolo(espaco_selecionado)
                vez_jogador = not vez_jogador
                posicao_permitida = False
            
            else:

                print("O espaço informado já foi ocupado. Por favor tente uma das seguintes opções:\n\n")
            
        else:
            print("O espaço informado não existe. Por favor informe um espaço válido:\n\n")

    rodando = verificaVitoria()

    empate = verificaEmpate()

    if not rodando or empate:
        if empate:
            print("Houve um empate!!\n\n")
        else:
            if not vez_jogador:
                print(f"Parabéns {jogador_1['nome']}! Você venceu a partida!\n\n")
            else:
                print(f"Parabéns {jogador_2['nome']}! Você venceu a partida!\n\n")


        jogar_novamente_valido = True

        jogar_novamente = input(f"Gostariam de jogar novamente? Dessa vez {jogador_2['nome']} irá começar. Vocês também podem começar um novo jogo com outros participantes:\n\n"
                                    "1: Sim    2: Novo jogo com outros participantes    3: Não\n\n")

        while jogar_novamente_valido:
        
            if jogar_novamente != "1" and jogar_novamente != "2" and jogar_novamente != "3":

                jogar_novamente = input("Por favor, insira uma opção válida:\n\n"
                                        "1: Sim    2: Novo jogo com outros participantes    3: Não\n\n"
                                        "Informe a opção desejada: ")
            
            else:
                jogar_novamente_valido = False
        
        if jogar_novamente == "1":
            rodando = True
            espacos_disponiveis = ESPACOS_DISPONIVEIS_INICIAIS.copy()
            tabuleiro_jogo = TABULEIRO_INICIAL.copy()
            vez_jogador = False
        
        elif jogar_novamente == "2":

            rodando = True
            espacos_disponiveis = ESPACOS_DISPONIVEIS_INICIAIS
            tabuleiro_jogo = TABULEIRO_INICIAL
            vez_jogador = False
            
            jogadores_prontos = definirJogadores()

            jogador_1 = jogadores_prontos[0]
            jogador_2 = jogadores_prontos[1]

        else:

            print("Obrigado por jogar o Jogo da Velha!")
            rodando = False

            

        
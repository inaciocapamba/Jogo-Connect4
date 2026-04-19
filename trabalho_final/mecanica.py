from random import choice
estado_do_jogo = {
    "tabuleiro": [],     
    "linhas": 6,
    "colunas": 7,
    "jogador_atual": 'X',
    "vencedor": None,
    "partida_ativa": False,
    "historico_jogadas": []
    }

def criar_tabuleiro(linhas: int = 6, colunas: int = 7) -> list:
    return [['*' for _ in range(colunas)] for _ in range(linhas)]

def coluna_cheia(coluna: int, estado: dict) -> bool:
    tabuleiro = estado["tabuleiro"]
    return tabuleiro[0][coluna] != '*'

def tabuleiro_cheio(estado: dict) -> bool:
    colunas = estado["colunas"]
    tabuleiro = estado["tabuleiro"]
    for c in range(colunas):
        if tabuleiro[0][c] == '*':
            return False
    return True

def soltar_bola(coluna: int, estado: dict):
    player = estado["jogador_atual"]
    linhas = estado["linhas"]
    tabuleiro = estado["tabuleiro"]
    if coluna_cheia(coluna, estado):
        return None
    
    for linha in range(linhas - 1, -1, -1):
        if tabuleiro[linha][coluna] == '*':
            tabuleiro[linha][coluna] = player
            estado["historico_jogadas"].append(f"Jogador {player} jogou na coluna {coluna}")
            return linha
    
    return None

def verificar_vitoria(estado) -> bool:
    player = estado["jogador_atual"]
    linhas = estado["linhas"]
    colunas = estado["colunas"]
    tabuleiro = estado["tabuleiro"]
    # horizontal
    for linha in range(linhas):
        count = 0
        for coluna in range(colunas):
            if tabuleiro[linha][coluna] == player:
                count += 1
                if count == 4:
                    return True
            else:
                count = 0

    # vertical
    for coluna in range(colunas):
        count = 0
        for linha in range(linhas):
            if tabuleiro[linha][coluna] == player:
                count += 1
                if count == 4:
                    return True
            else:
                count = 0

    # diagonal /
    for linha in range(linhas - 3):
        for coluna in range(colunas - 3):
            if (tabuleiro[linha][coluna] == player and
                tabuleiro[linha + 1][coluna + 1] == player and
                tabuleiro[linha + 2][coluna + 2] == player and
                tabuleiro[linha + 3][coluna + 3] == player):
                return True

    # diagonal \
    for linha in range(3, linhas):
        for coluna in range(colunas - 3):
            if (tabuleiro[linha][coluna] == player and
                tabuleiro[linha - 1][coluna + 1] == player and
                tabuleiro[linha - 2][coluna + 2] == player and
                tabuleiro[linha - 3][coluna + 3] == player):
                return True

    return False

def get_espacos_vazios(estado: dict) -> list:
    colunas = estado["colunas"]
    linhas = estado["linhas"]
    tabuleiro = estado["tabuleiro"]
    for linha in range(linhas - 1, -1, -1):
        espacos = []
        for i in range(colunas):
            if tabuleiro[linha][i] == '*':
                espacos.append(i)
        if len(espacos) != 0:
            return espacos
    return espacos

def checar_termino_e_vencedor(estado: dict) -> bool:
    jogador_que_jogou = estado["jogador_atual"]
    if verificar_vitoria(estado):
        estado["vencedor"] = jogador_que_jogou
        estado["partida_ativa"] = False
        return True
    if tabuleiro_cheio(estado):
        estado["vencedor"] = 'Empate'
        estado["partida_ativa"] = False
        return True
    return False

def computador(estado: dict) -> int:   
    espacos_vazios = get_espacos_vazios(estado)   
    if len(espacos_vazios) == 0:
        return None   
    coluna = choice(espacos_vazios)   
    soltar_bola(coluna, estado)
    return coluna

def trocar_jogador(estado: dict):
    if estado["jogador_atual"] == 'X':
        estado["jogador_atual"] = 'O'
    else:
        estado["jogador_atual"] = 'X'

def get_estado_do_jogo() -> dict:
    """Retorna o estado atual do jogo."""
    return estado_do_jogo

def iniciar_jogo(linhas: int = 6, colunas: int = 7) -> dict:
    estado_do_jogo["linhas"] = linhas
    estado_do_jogo["colunas"] = colunas
    estado_do_jogo["tabuleiro"] = criar_tabuleiro(linhas, colunas)
    estado_do_jogo["jogador_atual"] = 'X'
    estado_do_jogo["vencedor"] = None
    estado_do_jogo["partida_ativa"] = True
    estado_do_jogo["historico_jogadas"] = []
    return estado_do_jogo

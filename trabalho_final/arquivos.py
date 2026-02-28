import os
from mecanica import estado_do_jogo
import datetime

pasta = "saves_connect4"
extensao = ".save"
historico = "historico_partidas.txt"

def escreve_arquivos(filename: str, file: str, acao: bool = True):
    if acao:
        arquivo = open(filename, 'w')
        arquivo.write(f'{file}\n')
    else:
        arquivo = open(filename, 'a')
        arquivo.write(f'{file}\n')
    arquivo.close()

def le_arquivos(filename: str):
    arquivo = open(filename, 'r')
    lido = arquivo.read()
    arquivo.close()
    return lido

def criar_pasta_saves():
    if not os.path.exists(pasta):
        os.makedirs(pasta)

def salvar_jogo(estado: dict, filename: str):
    criar_pasta_saves()
    if not filename.endswith(extensao):
        filename += extensao
    caminho = os.path.join(pasta, filename)
    escreve_arquivos(caminho, f'{estado}')

def salvar_estado_automatico(estado: dict):
    return salvar_jogo(estado, "autosave.save")

def carregar_jogo(filename: str) -> dict:
    if not filename.endswith(extensao):
        filename += extensao
    caminho = os.path.join(pasta, filename)
    if not os.path.exists(caminho):
        return None
    carregado = le_arquivos(caminho)
    estado = eval(carregado) #Transformar um dicionário string (guardado no arquivo) em um dicionário real python
    return estado_do_jogo.update(estado)

def listar_saves() -> list:
    criar_pasta_saves()
    arquivos = os.listdir(pasta)
    lista_saves = [i for i in arquivos]
    return lista_saves

def salvar_historico(vencedor: str, linhas: int, colunas: int):
    agora = datetime.datetime.now()
    escreve_arquivos(historico, 
                     f'{agora:%Y-%m-%d %H:%M:%S} Jogo: Connect 4 ({linhas}x{colunas}) | Resultado: {vencedor}',
                     acao=False)
    
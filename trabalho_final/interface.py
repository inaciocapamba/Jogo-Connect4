import sys
import os 
from tkinter import *
from tkinter import messagebox
from mecanica import *
from arquivos import *
from time import sleep
# ---------------- Funções de Exibição ----------------

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear') 

def print_tabuleiro(estado: dict):
    tabuleiro = estado["tabuleiro"]
    linhas = estado["linhas"]
    colunas = estado["colunas"]
    print('    0   1   2   3   4   5   6')
    for x in range(linhas):
        print(x, end=' | ')
        for y in range(colunas):
            print(tabuleiro[x][y], end=' | ')
        print()
    

# ---------------- Funções de Menu (Console) ----------------

def menu_principal():
    while True:
        limpar_tela()
        print("======== MENU PRINCIPAL ========")
        print("1. Iniciar Novo Jogo")
        print("2. Carregar Jogo")
        print("3. Histórico de Partidas")
        print("4. Configurações")
        print("5. Ver Regras")
        print("6. Créditos")
        print("7. Sair")
        print("================================")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == '1':
            estado = iniciar_jogo()
            loop_do_jogo(estado)
        elif opcao == '2':
            menu_carregar_ou_salvar(acao='carregar')
            if estado_do_jogo["partida_ativa"]:
                loop_do_jogo(estado_do_jogo)
        elif opcao == '3':
            tela_com_resultados()
        elif opcao == '4':
            menu_configuracao()
        elif opcao == '5':
            tela_com_regras()
        elif opcao == '6':
            tela_de_creditos()
        elif opcao == '7':
            print("Programa Encerrado!")
            sys.exit()
        else:
            print("Opção Inválida!\nTente novamente...")
def menu_pause(estado_jogo):
    while True:
        limpar_tela()
        print("========== MENU DE PAUSE =========")
        print("1. Voltar para o Jogo")
        print("2. Iniciar Novo Jogo")
        print("3. Carregar Partida")
        print("4. Salvar Partida em Arquivo")
        print("5. Voltar ao Menu Principal")
        print("6. Sair do Jogo")
        print("==================================")
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '1':
            return
        elif opcao == '2':
            estado_inicial = iniciar_jogo()
            return loop_do_jogo(estado_inicial)
        elif opcao == '3':
            menu_carregar_ou_salvar(acao="carregar")
            if estado_do_jogo["partida_ativa"]:
                loop_do_jogo(estado_do_jogo)
        elif opcao == '4':
            menu_carregar_ou_salvar(acao='salvar', estado = estado_jogo)
        elif opcao == '5':
            menu_principal()
        elif opcao == '6':
            print("Programa Encerrado!")
            sys.exit()
    
def menu_carregar_ou_salvar(acao: str, estado: dict = None):
    while True:
        limpar_tela()
        print(f'===== Menu de {acao.upper()} Jogo =====')
        jogos_salvos = listar_saves()
        if len(jogos_salvos) == 0:
            print("Não existe jogos salvos.")
        else:
            print(f"Jogos salvados em /{pasta}/:")
            for i, jogo in enumerate(jogos_salvos):
                print(f"{i + 1}. {jogo}")
        print("\nV. Voltar ao menu anterior")
        print("===========================================")
        if acao == 'salvar':
            print("\nS. Digite um nome para o arquivo novo (sem extensao): ")
            opcao = input("Nome do arquivo ou [V] para voltar: ")
        else:
            opcao = input(f"Digite aqui: ")
        
        if opcao.upper().startswith('V'):
                return
                
        if acao == 'salvar':
            filename = opcao 
            if len(filename) == 0 or filename.isdigit():
                print("Digite um nome válido")
                continue
            f_filename = filename + extensao
            if f_filename in jogos_salvos:
                print(f"Aviso: O arquivo '{f_filename}' já existe. Deseja sobrescrevé-la?")
                resposta = input("Sim (s) ou Não (n): ").lower()
                if resposta[0] != 's':
                    continue
                else:
                    return
            salvar_jogo(estado, f_filename)
            print(f"Jogo salvo com sucesso em {f_filename}")
            input("Pressione ENTER para continuar...")
        elif acao == 'carregar':
            if opcao.isdigit():
                indice = int(opcao) - 1
                filename = jogos_salvos[indice]
            else:
                filename = opcao
                if not filename.endswith(extensao):
                    filename += extensao
            estado_carregado = carregar_jogo(filename)
            if estado_carregado != None:
                print(f"Jogo carregado com sucesso de '{filename}'.")
                input("Pressione ENTER para continuar...")
                return
            else:
                print(f"Erro: Arquivo '{filename}' não encontrado ou inválido.")
                input("Pressione ENTER para continuar...")

def menu_configuracao():
    limpar_tela()
    print("======== CONFIGURAÇÕES =========")
    while True:
        opcao = input("Deseja alterar as dimensões do Tabuleiro? [S/N]: ")
        if opcao.lower().startswith('s'):
            linha = input("Linhas: ")
            coluna = input("Colunas: ")
            if not (linha.isdigit() and coluna.isdigit()):
                input("Valores inválidos! Pressione ENTER para continuar...")
                continue
            print(f"Iniciando Novo Jogo com Tabuleiro ({linha}x{coluna})")
            sleep(1)
            iniciar = iniciar_jogo(linha, coluna)
            return loop_do_jogo(iniciar)
            
        elif opcao.lower().startswith('n'):
            return menu_principal()
        else:
            print("Upz! Opção inválida. Tente novamente. ")
            continue

def tela_com_regras():
    limpar_tela()
    print("========== REGRAS DO CONNECT 4 ==========")
    print("O objetivo é ser o primeiro a conseguir 4 peças em linha (horizontal, vertical ou diagonal).")
    print("O jogo é jogado em um tabuleiro de 6 linhas por 7 colunas ou com dimensões fornecidas pelo usuário.")
    print("Os jogadores se alternam soltando uma peça em uma coluna.")
    print("A peça cai para o espaço vazio mais baixo da coluna escolhida.")
    print("=========================================")
    input("Pressione ENTER para voltar ao menu principal...")

def tela_de_creditos():
    limpar_tela()
    print("=========== CRÉDITOS ===========")
    print("Autor: Inácio Angelino Chimuco Capamba")
    print("Versão: 1.0")
    print("================================")
    input("Pressione ENTER para voltar ao menu principal...")

def tela_com_resultados():
    limpar_tela()
    print("======== Histórico de Partidas ========")
    lido = le_arquivos(historico)
    if len(lido) == 0:
        print("\n\nNão existe nenhum Histórico no momento\n\n")
    else:
        print(lido)
    print("=======================================")
    input("Pressione ENTER para voltar...")
    menu_principal()

# ---------------- Loop Principal do Jogo (Console) ----------------

def loop_do_jogo(estado: dict):
    limpar_tela()
    print("Partida Ativa")
    while estado["partida_ativa"]:
        print_tabuleiro(estado)
        jogador = estado["jogador_atual"]
        if jogador == 'X':
            coluna = pedir_jogada(estado)
            
            if coluna == 'P':
                menu_pause(estado)
                
            soltar_bola(coluna, estado)
            
            salvar_estado_automatico(estado)
        else:
            print("Vez do computador 'O'...")
            sleep(1)
            computador(estado)
            salvar_estado_automatico(estado)
        
        if checar_termino_e_vencedor(estado):
            finalizar_jogo(estado)
            return
        trocar_jogador(estado)
        
def pedir_jogada(estado: dict): 
    colunas = estado["colunas"]
    
    while True:
        
        info = input(f'Jogador atual ({estado["jogador_atual"]}): Escolha a coluna entre (0 - {colunas - 1}) ou [P] para Pausar: ')
        
        entrada = str(info).strip().upper()
        
        if entrada == 'P':
            return 'P'
        
        if not entrada.isdigit():
            print(f"Valor Inválido! Digite um inteiro entre (0 - {colunas - 1}) ou [P]: ")
            continue
        
        coluna = int(entrada)
        
        if coluna < 0 or coluna >= colunas:
            print(f"Coluna fora do intervalo (0 - {colunas - 1}).")
            continue
        
        if coluna_cheia(coluna, estado):
            print("Esta coluna está cheia. Escolha outra.")
            continue
        
        return coluna 

def finalizar_jogo(estado: dict):
    limpar_tela()
    print("======== FIM DE JOGO =========")
    print_tabuleiro(estado)
    
    vencedor = estado["vencedor"]
    
    if vencedor == 'Empate':
        resul = "Empate"
        print("O jogo terminou em Empate!")
    else:
        if vencedor == "X":
            resul = "Humano"
        elif vencedor == "O":
            resul = "Computador"
        print(f"O Vencedor  é o jogador: {resul}!")
    
    salvar_historico(resul, estado["linhas"], estado["colunas"])
    print("Resultado registrado em Históricos de Partidas.")
    print("==============================")
    input("Pressione ENTER para voltar ao Menu Principal...")
    menu_principal()
    
# ------------------------ Tkinter ------------------------------

font = 'arial 20'
font2= 'arial 15'

def voltar_e_restaurar(janela_atual: Toplevel, janela_anterior: Tk):
    janela_atual.destroy()
    janela_anterior.deiconify()

def criar_menu(titulo: str, texto: str, janela_origem: Tk):
    menu = Toplevel(janela_origem)
    menu.title(titulo)
    menu.geometry('500x500')
    Label(menu, text = texto, font=font2, justify=LEFT).pack(pady=20, padx=10)

    Button(menu, text = 'Voltar', command = lambda: voltar_e_restaurar(menu, janela_origem), font=font2).pack(pady=10)
    return menu

def iniciar_novo_jogo(janela_anterior: Toplevel | Tk, novo_estado):
    janela_anterior.destroy()
    interface_gui(novo_estado)

def salvar_jogo_tk(janela_salvar: Toplevel, estado: dict, caixa_entrada: Entry):
    filename = caixa_entrada.get()
    if not filename.strip():
        messagebox.showerror("Erro", "O nome do arquivo não pode ser vazio.")
        return

    salvar_jogo(estado, filename)
    
    Label(janela_salvar, text=f'\nArquivo: {filename}', font=font2).pack()
    Label(janela_salvar, text="Jogo salvo com sucesso!", fg='green', font=font).pack()
    
    janela_salvar.after(1500, janela_salvar.destroy)

def menu_salvar(estado: dict, janela_origem: Tk):
    salve = Toplevel(janela_origem)
    salve.title("Salvar Jogo")
    salve.geometry('350x200')
    
    Label(salve, text="Nome do arquivo (sem extensão):", font=font2).pack(pady=5)
    caixa = Entry(salve, font=font2)
    caixa.pack(padx=10)
    
    Button(salve, text="Salvar", font=font2, command=lambda: salvar_jogo_tk(salve, estado, caixa)).pack(pady=10)
    
    Button(salve, text="Cancelar", font=font2, command=salve.destroy).pack(pady=5)

def carregar_jogo_tk(menu_carregar: Toplevel, caixa_entrada: Entry):
    filename = caixa_entrada.get()

    if len(filename.strip()) == 0:
        messagebox.showerror("Erro", "Por favor, digite o nome do arquivo.")
        return
        
    estado_carregado = carregar_jogo(filename)

    if estado_carregado and estado_carregado["partida_ativa"]:
        menu_carregar.destroy()
        interface_gui(estado_carregado)
    elif estado_carregado and not estado_carregado["partida_ativa"]:
         messagebox.showinfo("AVISO!", f"O jogo '{filename}' já foi finalizado. Vencedor: {estado_carregado['vencedor']}")
    else:
        messagebox.showerror("Erro", f"Arquivo '{filename}' não encontrado ou inválido.")

def carregar_novo_jogo(janela_origem: Tk):
    janela_origem.withdraw()
    menu = Toplevel(janela_origem)
    menu.title("Carregar Jogo")
    menu.geometry('500x500')
    Label(menu, text="======= Jogos Salvos ======", font=font).pack(pady=10)
    
    lista_saves = listar_saves()
    texto = "Não existem jogos salvos."
    if lista_saves:
        texto = ""
        for i, linha in enumerate(lista_saves):
            texto += f'{i + 1}. '+ linha + '\n'
            
    Label(menu, text=texto, font=font2, justify=LEFT).pack(pady=10)
    
    Label(menu, text="Nome do Arquivo a carregar:", font=font2).pack(pady=5)
    entrada = Entry(menu, font=font2)
    entrada.pack(pady=5)
    
    Button(menu, text="Carregar", command = lambda: carregar_jogo_tk(menu, entrada), font=font2).pack(pady=5)

    Button(menu, text="Voltar", command = lambda: voltar_e_restaurar(menu, janela_origem), font=font2).pack(pady=10)

def menu_principal(janela_origem: Tk):
    janela_origem.withdraw()
    menu = Toplevel(janela_origem)
    menu.title("Menu Principal")
    menu.geometry('300x350')

    Button(menu, text="Iniciar Novo Jogo", command = lambda: iniciar_novo_jogo(menu, iniciar_jogo()), font=font2).pack(pady=5)

    Button(menu, text="Carregar Jogo", command = lambda: carregar_novo_jogo(janela_origem), font=font2).pack(pady=5)

    Button(menu, text="Histórico de Partidas", command = lambda: tela_com_resultados_tk(janela_origem), font=font2).pack(pady=5)

    Button(menu, text="Configurações", command = lambda: menu_configuracao_tk(janela_origem), font=font2).pack(pady=5)

    Button(menu, text="Ver Regras", command = lambda: tela_com_regras_tk(janela_origem), font=font2).pack(pady=5)
    
    Button(menu, text="Créditos", command = lambda: criar_menu('Créditos', 'Autor: Inácio Angelino Chimuco Capamba\nVersão: 1.0', janela_origem), font=font2).pack(pady=5)
    Button(menu, text="Sair", command=lambda: voltar_e_restaurar(menu, janela_origem), font=font2).pack(pady=10)

def menu_salvar_ou_carregar(janela_origem: Tk, estado: dict):
    menu = Toplevel(janela_origem)
    menu.title('Salvar / Carregar jogo')
    menu.geometry('300x250')
    Label(menu, text = 'Opções de Salvamento:', font=font2).pack(pady=10)
    Button(menu, text = 'Salvar', command=lambda: menu_salvar(estado, janela_origem), font=font2).pack(pady=5)
    Button(menu, text = 'Carregar', command = lambda: carregar_novo_jogo(janela_origem), font=font2).pack(pady=5)
    Button(menu, text = 'Voltar', command = menu.destroy, font=font2).pack(pady=10)

def iniciar_jogo_configuravel(menu_config: Toplevel, caixa_linha: Entry, caixa_coluna: Entry):
        linhas = caixa_linha.get()
        colunas = caixa_coluna.get()
        
        if not linhas.isdigit() and colunas.isdigit():
            messagebox.showerror("Erro", "Por favor, insira números inteiros válidos.")
        else:
            linhas = int(linhas)
            colunas = int(colunas)
            
            
            if linhas < 4 or colunas < 4 or linhas > 10 or colunas > 10:
                messagebox.showerror("Erro", "As dimensões devem estar entre 4x4 e 10x10.")
                return

            menu_config.destroy()
            novo_estado = iniciar_jogo(linhas, colunas)
            interface_gui(novo_estado)

def menu_configuracao_tk(janela_origem: Tk):
    janela_origem.withdraw()
    menu = Toplevel(janela_origem)
    menu.title("Configurações")
    menu.geometry('400x300')
    
    Label(menu, text="Linhas: ", font=font2).grid(row=1, column=0, padx=5, pady=10)
    caixa_linha = Entry(menu, font=font2, width=10)
    caixa_linha.grid(row=1, column=1)
    
    Label(menu, text="Colunas: ", font=font2).grid(row=2, column=0, padx=5, pady=10)
    caixa_coluna = Entry(menu, font=font2, width=10)
    caixa_coluna.grid(row=2, column=1)
 
    Button(menu, text="Iniciar Novo Jogo", font=font2, 
           command=lambda: iniciar_jogo_configuravel(menu, caixa_linha, caixa_coluna)).grid(row=3, column=1, pady=10)
    
    Button(menu, text="Voltar", font=font2, command=lambda: voltar_e_restaurar(menu, janela_origem)).grid(row=4, column=1, pady=10)

def tela_com_regras_tk(janela_origem: Tk):
    texto = "========== REGRAS DO CONNECT 4 ==========\n\nO objetivo é ser o primeiro a conseguir 4 peças em linha (horizontal, vertical ou diagonal).\nO jogo é jogado em um tabuleiro de 6 linhas por 7 colunas (padrão) ou com dimensões configuradas.\nOs jogadores se alternam soltando uma peça em uma coluna.\nA peça cai para o espaço vazio mais baixo da coluna escolhida."
    criar_menu('Regras do jogo', texto, janela_origem)
        
def tela_com_resultados_tk(janela_origem: Tk):
    historico_str = le_arquivos(historico)
    texto = '========== RESULTADOS ========\n\n' + (historico_str if historico_str else 'Nenhum histórico encontrado.')
    criar_menu('Resultado dos jogos', texto, janela_origem)

def finalizar_jogo_tk(janela: Tk, estado: dict):
    janela.withdraw()
    final = Toplevel(janela)
    final.title("Jogo Finalizado!")
    final.geometry('300x300')
    
    vencedor = estado["vencedor"]
    
    if vencedor == 'Empate':
        resul = 'Empate'
        resultado = "O jogo terminou em Empate!"
    else:
        resul = "Humano" if vencedor == 'X' else "Computador"
        resultado = f'O vencedor é o jogador: {resul} ({vencedor})!'
        
    salvar_historico(resul, estado["linhas"], estado["colunas"])
    
    Label(final, text=f'========== FIM DE JOGO =========\n\n{resultado}\n\nResultado registrado.', font=font2).pack(pady=20)
    Button(final, text="Menu Principal", font=font2, command=lambda: [final.destroy(), menu_principal(janela)]).pack(pady=10)
    
def actualizar_tabuleiro(estado: dict, posicao: list):
    tabuleiro = estado["tabuleiro"]
    for l in range(estado["linhas"]):
        for c in range(estado["colunas"]):
            peca = tabuleiro[l][c]
            if peca == 'X':
                cor = "yellow"
            elif peca == 'O':
                cor = "red"
            else:
                cor = "white"
            posicao[l][c].config(bg = cor)

def jogador(coluna: int, estado: dict, posicao: list, janela: Tk):
    estado["jogador_atual"] = 'X'
    if not estado["partida_ativa"]:
        messagebox.showinfo("AVISO", f"Esse jogo já foi finalizado | Vencedor: {estado["vencedor"]}")
        return
    
    linha = soltar_bola(coluna, estado)
    
    if linha == None:
        messagebox.showinfo("AVISO", "Coluna cheia!")
        return
    
    actualizar_tabuleiro(estado, posicao)
    
    if checar_termino_e_vencedor(estado):
        messagebox.showinfo("FIM", "Parabéns! Você venceu.")
        finalizar_jogo_tk(janela, estado)
        return
    
    salvar_estado_automatico(estado)
    
    computador_tk(estado, posicao, janela)

def computador_tk(estado: dict, posicao: list, janela: Tk): 
    estado["jogador_atual"] = 'O'
    espacos_vazios = get_espacos_vazios(estado)
    if not estado["partida_ativa"]:
        return
    
    if len(espacos_vazios) == 0:
        messagebox.showinfo("FIM", "Empate!")
        estado["vencedor"] = "Empate"
        estado["partida_ativa"] = False
        finalizar_jogo_tk(janela, estado) 
        return
    
    coluna = choice(espacos_vazios)
    
    soltar_bola(coluna, estado)
    
    actualizar_tabuleiro(estado, posicao)
    
    if checar_termino_e_vencedor(estado):
        messagebox.showinfo("FIM", "O Computador venceu!")
        finalizar_jogo_tk(janela, estado)
        return
    
    salvar_estado_automatico(estado)
    
def interface_gui(estado: dict):
    janela = Tk()
    janela.title('Connect 4')
    janela.resizable(False, False) 
    
    linhas = estado["linhas"]
    colunas = estado["colunas"]
    
    def botao_interface():
        frame_btn = Frame(janela)
        frame_btn.pack(pady=10)
        
        Button(frame_btn, text ='Menu Principal', command = lambda: menu_principal(janela)).grid(row=0, column=0)
        Button(frame_btn, text ='Salvar / Carregar', command = lambda: menu_salvar_ou_carregar(janela, estado)).grid(row=0, column=1)
        Button(frame_btn, text ='Configurações', command = lambda: menu_configuracao_tk(janela)).grid(row=0, column=2)
        Button(frame_btn, text ='Regras', command = lambda: tela_com_regras_tk(janela)).grid(row=0, column=3)
        Button(frame_btn, text ='Resultados', command = lambda: tela_com_resultados_tk(janela)).grid(row=0, column=4)
        
    botao_interface()

    def botoes_de_jogada():
        frame_jogada = Frame(janela)
        frame_jogada.pack()
        for c in range(colunas):
            btn = Button(frame_jogada, text=f'{c + 1}', width=7, fg='black', command=lambda coluna=c: jogador(coluna, estado, posicao_labels, janela))
            btn.grid(row=0, column=c, pady=10)
    
    botoes_de_jogada()

    def criar_tabuleiro_gui(): 
        frame  = Frame(janela, bg='blue')
        frame.pack(padx=10, pady=5)
        
        posicao_labels = [] 
        
        for linha in range(linhas):
            lista_labels = []
            for coluna in range(colunas):
                lbl = Label(frame, width=5, height=3, bg='white', bd=2, relief="raised") 
                lbl.grid(row=linha, column=coluna, padx=5, pady=5)
                lista_labels.append(lbl)
            posicao_labels.append(lista_labels)
        
        return posicao_labels
        
    posicao_labels = criar_tabuleiro_gui()
    
    actualizar_tabuleiro(estado, posicao_labels)
    
    janela.mainloop()
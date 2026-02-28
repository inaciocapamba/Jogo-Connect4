import argparse
from mecanica import *
from interface import *
from arquivos import *

def trata_argrs():
    parser = argparse.ArgumentParser(
        prog='Connect 4',
        description='Jogo Connect 4 no console.'
        )
    
    parser.add_argument(
        '-n', '--novo', 
        action='store_true', 
        help='Inicia um novo jogo imediatamente.'
        )
    
    parser.add_argument(
        '-c', '--carregar', 
        action='store_true',
        help='Carrega um jogo a partir da pasta dos saves imediatamente. Não precisa da extensão.'
        )
    
    parser.add_argument(
        '-m', '--menu', 
        action='store_true', 
        help='Exibe o menu principal.'
        )
    
    parser.add_argument(
        '-i', '--interface',
        action='store_true',
        help='Abre um novo jogo na Interface Tkinter. '
        )
    
    return parser.parse_args()

def main():
    args = trata_argrs()
    
    if args.novo:
        print("Iniciando novo jogo pelo argumento -n/--novo.")
        estado = iniciar_jogo()
        loop_do_jogo(estado)
    elif args.carregar:
        menu_carregar_ou_salvar(acao='carregar')
        if estado_do_jogo["partida_ativa"]:
            loop_do_jogo(estado_do_jogo)
    elif args.interface:
        interface_gui(iniciar_jogo())
    else:   
        menu_principal()
        
if __name__ == "__main__":
    main()
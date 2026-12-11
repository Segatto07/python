import pyfiglet

def msg_inicial():
    print("\nSeja bem vindo ao Sistema\n")
    mensagem = pyfiglet.figlet_format("COTA-FRETE", font="slant")
    print(mensagem)

def msg_login_ini():
    print("<<<<<<<<<<<< LOGAR NO SISTEMA >>>>>>>>>>>>\n")
    

def msg_menu_principal():
    print(pyfiglet.figlet_format("MENU", font="small"))
    print(" SAIR - 0 | CALCULADORA - 1 | CALCULA FRETE - 2 \n")

def msg_calc_ini():
    print(pyfiglet.figlet_format("CALCULADORA", font="small"))
def msg_cotacao():
    print(pyfiglet.figlet_format("CATAÇÃO DE FRETE", font="small"))
    print("Aéroportos disponíveis")
    print("1 - Congonhas - SP")
    print("2 - Guarulhos - SP")
    print("3 - Compo de marte - SP")
    print("4 - Pinto Martins - CE")
    print("5 - Eduardo gomes - AM")


def msg_final_programa():
    print(pyfiglet.figlet_format("PROGRAMA FINALIZADO", font="small"))
    print("""Obrigado por utilizar nosso sistema!

Esperamos que as ferramentas de cotação de frete e cálculo de processamento tenham facilitado suas atividades.

Até a próxima!

Obrigado pela preferência!
    """)

def msg_embalagem():
    print(pyfiglet.figlet_format("EMBALAGEM", font="small"))
    print(" PAPELÃO- 1 | CONTAINER - 2 \n")
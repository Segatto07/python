import mod_msg
import mod_inputs
import calculadora
import cotacao_frete
import mod_aux

def recebe_opcao():
    while True:
        mod_msg.msg_menu_principal()
        opcao = mod_inputs.recebe_int("Digite uma opção do menu: ")
        match opcao:
            case 0:
                break
            case 1:
                #print("Aqui chamo a calculadora!")
                calculadora.main()
            case 2:
                #print("Aqui chamo Calcula Frete!")
                cotacao_frete.main()
            case _:
                print("Opção inválida!\n")

def main():
    while True:
        mod_aux.limpar_tela()
        
        recebe_opcao()
        break
    
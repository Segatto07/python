import mod_inputs
import mod_msg

def finaliza_programa():
    while True:
        print("\nDeseja encerrar?")
        print("Digite S para encerrar ou N para fazer outra operação\n")
        confirma = mod_inputs.recebe_str("Digite uma opção: ").strip().upper()

    #.strip().upper(): converte para maiúscula e remove espaços, então s, S e " s " funcionam sem precisar do in("s", "S", "n", "N")

        if confirma == "S":
            mod_msg.msg_final_programa()
            return False   
        elif confirma == "N":
            return True    
        else:
            print("\nOpção inválida!\n")
            
        return finaliza_programa()


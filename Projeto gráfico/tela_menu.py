import customtkinter as ctk

def abrir_menu():
    def abrir_cotacao():
        print("Abrir cotação frete")

    def abrir_calculadora():
        print("Abrir calculadora")

    def sair():
        janela_menu.destroy()

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    # Criando a janela do menu
    janela_menu = ctk.CTk()
    janela_menu.geometry("500x500")
    janela_menu.resizable(False, False)
    janela_menu.title("COTA FRETE")

    titulo = ctk.CTkLabel(janela_menu, text = "COTA FRETE", font=("Roboto", 21, "bold"))
    titulo.pack(pady=(40, 5))

    subtitulo = ctk.CTkLabel(janela_menu, text ="MENU PRINCIPAL", font=("Roboto", 15))
    subtitulo.pack(pady=(0, 20)) 

     # Botão cotação de frete
    botao_cotacao = ctk.CTkButton(janela_menu, text="COTAÇÃO DE FRETE", font=("Roboto", 12, "bold"), width=300, height=50, command=abrir_cotacao)
    botao_cotacao.pack(pady=(40, 10))

    # Botão calculadora
    botao_calculadora = ctk.CTkButton(janela_menu, text="CALCULADORA", font=("Roboto", 12, "bold"), width=300, height=50, command=abrir_calculadora)
    botao_calculadora.pack(pady=10)

    # Botão sair
    botao_sair = ctk.CTkButton(janela_menu, text="SAIR", font=("Roboto", 12, "bold"), width=300, height=50, fg_color="#b33a3a", hover_color="#8a2c2c", command=sair)
    botao_sair.pack(pady=10)

    janela_menu.mainloop()

if __name__ == "__main__":
    abrir_menu()

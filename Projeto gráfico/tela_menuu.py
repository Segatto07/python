import customtkinter as ctk

# Paleta de cores
COR_FUNDO = "#0f172a"
COR_CARD = "#1e293b"
COR_TITULO = "#4876ff"
COR_DESTAQUE = "#2563eb"
COR_DESTAQUE_HOVER = "#7a26cc"
COR_COTACAO = "#2563eb"
COR_COTACAO_HOVER = "#7a26cc"
COR_SAIR = "#dc2626"
COR_SAIR_HOVER = "#000000"
COR_TEXTO_SUAVE = "#ffffff"

def abrir_menu():
    def abrir_cotacao():
        print("Abrir cotação de frete")

    def abrir_calculadora():
        print("Abrir calculadora")

    def sair():
        janela_menu.destroy()

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    # Criando a janela do menu
    janela_menu = ctk.CTk(fg_color=COR_FUNDO)
    janela_menu.geometry("500x600")
    janela_menu.resizable(False, False)
    janela_menu.title("COTA FRETE")

    # Cabeçalho
    cabecalho = ctk.CTkFrame(janela_menu, fg_color="transparent")
    cabecalho.pack(pady=(40, 20))

    titulo = ctk.CTkLabel(cabecalho, text="COTA FRETE", font=("Roboto", 30, "bold"), text_color=COR_TITULO)
    titulo.pack(pady=10)

    subtitulo = ctk.CTkLabel(cabecalho, text="MENU PRINCIPAL", font=("Roboto", 15), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(5, 10))

    # Linha de destaque abaixo do título
    linha = ctk.CTkFrame(cabecalho, width=60, height=3, fg_color=COR_DESTAQUE, corner_radius=2)
    linha.pack(pady=(10, 0))

    # Card central com os botões
    card = ctk.CTkFrame(janela_menu, fg_color=COR_CARD, corner_radius=20)
    card.pack(padx=50, pady=10, fill="x")

    botao_cotacao = ctk.CTkButton(card, text="COTAÇÃO DE FRETE", font=("Roboto", 20, "bold"), width=320, height=70, corner_radius=12, fg_color=COR_COTACAO, hover_color=COR_COTACAO_HOVER, command=abrir_cotacao)
    botao_cotacao.pack(padx=30, pady=(30, 12))

    botao_calculadora = ctk.CTkButton(card, text="CALCULADORA", font=("Roboto", 20, "bold"), width=320, height=70, corner_radius=12, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=abrir_calculadora)
    botao_calculadora.pack(padx=30, pady=12)

    botao_sair = ctk.CTkButton(card, text="SAIR", font=("Roboto", 20, "bold"), width=320, height=70, corner_radius=12, fg_color=COR_SAIR, hover_color=COR_SAIR_HOVER, command=sair)
    botao_sair.pack(padx=30, pady=(12, 30))

    # Rodapé
    rodape = ctk.CTkLabel(janela_menu, text="Sistema de Cotação de Frete • v1.0", font=("Roboto", 11), text_color=COR_TEXTO_SUAVE)
    rodape.pack(side="bottom", pady=15)

    janela_menu.mainloop()

if __name__ == "__main__":
    abrir_menu()
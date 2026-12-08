# Instalar as seguintes bibliotecas
# pip install customtkinter
# pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image

# Importando as janelas de Cotação e Calculadora e o tema
from tela_cotacao import abrir_cotacao
from tela_calculadora import abrir_calculadora
from tema import *


# Todo o menu fica dentro desta função, para o main.py poder chamá-la depois do login
def abrir_menu():

    # ---------- Funções dos botões ---------->

    # Função do botão Cotar Frete (abre a janela de cotação)
    def botao_cotacao_clicado():
        abrir_cotacao(janela)

    # Função do botão Calculadora (abre a janela da calculadora)
    def botao_calculadora_clicado():
        abrir_calculadora(janela)

    # Função do botão Sair (fecha o aplicativo)
    def sair():
        janela.destroy()

    # ---------- Janela ---------->

    # Definindo o tema da aparência da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    # Criando a Janela (interface gráfica principal)
    janela = ctk.CTk()

    # Tamanho da janela e posição no centro da tela
    centralizar(janela, 440, 660)

    # Bloqueia o maximizar da janela
    janela.resizable(False, False)

    # Definindo um título para a janela
    janela.title("CotaFrete - Menu")

    # Definindo a cor de fundo da janela
    janela.configure(fg_color=COR_FUNDO)

    # ---------- Aqui ficam os elementos da janela ---------->

    # Carregando a Imagem
    imagem = ctk.CTkImage(dark_image=Image.open(CAMINHO_LOGO), size=(210, 140))

    # Inserindo a imagem na Janela
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=(36, 0))

    # Inserindo o título
    titulo = ctk.CTkLabel(janela, text="Menu principal", font=("Roboto", 26, "bold"))
    titulo.pack()

    # Inserindo o subtítulo
    subtitulo = ctk.CTkLabel(janela, text="O que deseja fazer?", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(0, 22))

    # Cartão que agrupa os botões do menu
    cartao = ctk.CTkFrame(janela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
    cartao.pack()

    # Criando o Botão Cotação de Frete
    botao_cotacao = ctk.CTkButton(cartao, text="🚚   Cotar Frete", font=("Roboto", 16, "bold"), width=300, height=56, corner_radius=12, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=botao_cotacao_clicado)
    botao_cotacao.pack(padx=30, pady=(28, 8))

    # Criando o Botão Calculadora
    botao_calculadora = ctk.CTkButton(cartao, text="🧮   Calculadora", font=("Roboto", 16, "bold"), width=300, height=56, corner_radius=12, fg_color=COR_SECUNDARIA, hover_color=COR_SECUNDARIA_HOVER, command=botao_calculadora_clicado)
    botao_calculadora.pack(padx=30, pady=8)

    # Criando o Botão Sair
    botao_sair = ctk.CTkButton(cartao, text="Sair", font=("Roboto", 16, "bold"), width=300, height=56, corner_radius=12, fg_color=COR_PERIGO, hover_color=COR_PERIGO_HOVER, command=sair)
    botao_sair.pack(padx=30, pady=(8, 28))

    # Inserindo o rodapé
    rodape = ctk.CTkLabel(janela, text="CotaFrete  •  Sistema de cotação de frete", font=("Roboto", 12), text_color=COR_TEXTO_SUAVE)
    rodape.pack(side="bottom", pady=14)

    # ---------- Aqui acabam os elementos da janela ---------->

    # Compila o Objeto da Janela
    janela.mainloop()


# Só executa quando o menu.py é rodado diretamente (não quando é importado pelo main.py)
if __name__ == "__main__":
    abrir_menu()
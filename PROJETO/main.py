# Instalar as seguintes bibliotecas
# pip install customtkinter
# pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image

# Importando a função que abre o menu (está no arquivo menu.py)
from menu import abrir_menu

# ---------- Dados de acesso ---------->
EMAIL = "senai@senai.com.br"
SENHA = "123"

# ---------- Cores do sistema (mesma paleta do menu) ---------->
COR_FUNDO = "#0A1020"
COR_CAMPO = "#121B33"
COR_BORDA = "#24325A"
COR_DESTAQUE = "#2F7BFF"
COR_DESTAQUE_HOVER = "#5B9BFF"
COR_TEXTO_SUAVE = "#8A96B2"

# Variável que guarda se o login deu certo
login_ok = False


# ---------- Funções ---------->

# Função que valida o login
def valida_login(evento=None):
    global login_ok

    email_digitado = email.get()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        # Marca que o login deu certo e fecha a janela de login
        login_ok = True
        janela.destroy()
    else:
        status_login.configure(text="⚠  E-mail e/ou senha incorretos!", text_color="#FF5C5C")
        # Limpa só o campo da senha
        senha.delete(0, "end")


# Função que mostra ou esconde a senha
def mostrar_senha():
    if checkbox.get() == 1:
        senha.configure(show="")
    else:
        senha.configure(show="•")


# ---------- Janela ---------->

# Definindo o tema da aparência da janela (light, dark ou system)
ctk.set_appearance_mode("dark")

# Criando a Janela (interface gráfica principal)
janela = ctk.CTk()

# Definindo as dimensões da janela em pixels
janela.geometry("420x620")  # 420=Largura e 620=Altura

# Bloqueia o maximizar da janela
janela.resizable(False, False)

# Definindo um título para a janela
janela.title("CotaFrete - Login")

# Definindo a cor de fundo da janela
janela.configure(fg_color=COR_FUNDO)

# ---------- Aqui ficam os elementos da janela ---------->

# Carregando a Imagem
imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(210, 140))

# Inserindo a imagem na Janela
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=(40, 5))

# Inserindo o título
titulo = ctk.CTkLabel(janela, text="Bem-vindo", font=("Roboto", 26, "bold"))
titulo.pack()

# Inserindo o subtítulo
subtitulo = ctk.CTkLabel(janela, text="Acesse sua conta para continuar", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
subtitulo.pack(pady=(0, 20))

# Criando input para o e-mail
email = ctk.CTkEntry(janela, placeholder_text="E-mail", width=300, height=46, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
email.pack(pady=6)

# Criando input para a senha
senha = ctk.CTkEntry(janela, placeholder_text="Senha", show="•", width=300, height=46, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
senha.pack(pady=6)

# Criando o checkbox para mostrar a senha
checkbox = ctk.CTkCheckBox(janela, text="Mostrar senha", font=("Roboto", 13), text_color=COR_TEXTO_SUAVE, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=mostrar_senha)
checkbox.pack(anchor="w", padx=60, pady=(2, 0))

# Criando o Botão de Logar
botao = ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15, "bold"), width=300, height=52, corner_radius=12, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=valida_login)
botao.pack(pady=(20, 10))

# Criando o campo que mostrará o status de login
status_login = ctk.CTkLabel(janela, text="", font=("Roboto", 13, "bold"))
status_login.pack()

# Pressionar Enter nos campos também faz o login
email.bind("<Return>", valida_login)
senha.bind("<Return>", valida_login)

# ---------- Aqui acabam os elementos da janela ---------->

# Compila o Objeto da Janela (fica aqui até a janela de login fechar)
janela.mainloop()

# Depois que o login fechou, abre o menu somente se o login deu certo
if login_ok:
    abrir_menu()
# Instalar as seguintes bibliotecas
# pip install customtkinter
# pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image

# Importando o menu e o tema (cores e funções compartilhadas)
from menu import abrir_menu
from tema import *

# ---------- Dados de acesso ---------->
EMAIL = "senai@senai.com.br"
SENHA = "123"

# Variável que guarda se o login deu certo
login_ok = False


# ---------- Funções ---------->

# Função que valida o login
def valida_login(evento=None):
    global login_ok

    email_digitado = email.get().strip().lower()
    senha_digitada = senha.get()

    # Campos vazios: avisa e coloca o cursor no campo que falta
    if email_digitado == "":
        status_login.configure(text="⚠  Digite o seu e-mail", text_color=COR_ERRO)
        email.focus()
        return

    if senha_digitada == "":
        status_login.configure(text="⚠  Digite a sua senha", text_color=COR_ERRO)
        senha.focus()
        return

    if EMAIL == email_digitado and SENHA == senha_digitada:
        # Marca que o login deu certo e encerra a janela de login
        login_ok = True
        janela.quit()
    else:
        status_login.configure(text="⚠  E-mail e/ou senha incorretos!", text_color=COR_ERRO)
        # Limpa só o campo da senha e volta o cursor para ele
        senha.delete(0, "end")
        senha.focus()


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

# Tamanho da janela e posição no centro da tela
centralizar(janela, 440, 660)

# Bloqueia o maximizar da janela
janela.resizable(False, False)

# Definindo um título para a janela
janela.title("CotaFrete - Login")

# Definindo a cor de fundo da janela
janela.configure(fg_color=COR_FUNDO)

# ---------- Aqui ficam os elementos da janela ---------->

# Carregando a Imagem
imagem = ctk.CTkImage(dark_image=Image.open(CAMINHO_LOGO), size=(195, 130))

# Inserindo a imagem na Janela
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=(28, 0))

# Inserindo o título
titulo = ctk.CTkLabel(janela, text="Bem-vindo", font=("Roboto", 26, "bold"))
titulo.pack()

# Inserindo o subtítulo
subtitulo = ctk.CTkLabel(janela, text="Acesse sua conta para continuar", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
subtitulo.pack(pady=(0, 16))

# Cartão que agrupa o formulário de login
cartao = ctk.CTkFrame(janela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
cartao.pack()

# Rótulo e campo do e-mail
rotulo_email = ctk.CTkLabel(cartao, text="E-mail", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
rotulo_email.pack(anchor="w", padx=30, pady=(24, 0))

email = ctk.CTkEntry(cartao, placeholder_text="seuemail@exemplo.com", width=300, height=44, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
email.pack(padx=30, pady=(4, 12))

# Rótulo e campo da senha
rotulo_senha = ctk.CTkLabel(cartao, text="Senha", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
rotulo_senha.pack(anchor="w", padx=30)

senha = ctk.CTkEntry(cartao, placeholder_text="Digite sua senha", show="•", width=300, height=44, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
senha.pack(padx=30, pady=(4, 8))

# Criando o checkbox para mostrar a senha
checkbox = ctk.CTkCheckBox(cartao, text="Mostrar senha", font=("Roboto", 13), text_color=COR_TEXTO_SUAVE, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=mostrar_senha)
checkbox.pack(anchor="w", padx=30, pady=(0, 16))

# Criando o Botão de Logar
botao = ctk.CTkButton(cartao, text="ACESSAR", font=("Roboto", 15, "bold"), width=300, height=50, corner_radius=10, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=valida_login)
botao.pack(padx=30)

# Criando o campo que mostrará o status de login
status_login = ctk.CTkLabel(cartao, text="", font=("Roboto", 13, "bold"))
status_login.pack(pady=(10, 18))

# Inserindo o rodapé
rodape = ctk.CTkLabel(janela, text="CotaFrete  •  Sistema de cotação de frete", font=("Roboto", 12), text_color=COR_TEXTO_SUAVE)
rodape.pack(side="bottom", pady=14)

# ---------- Navegação com ENTER e efeito de foco ---------->

# ENTER no e-mail vai para a senha
enter_vai_para(email, senha)

# ENTER na senha faz o login
enter_executa(senha, valida_login)

# Borda azul no campo onde está o cursor
destacar_foco(email)
destacar_foco(senha)

# Já começa com o cursor no campo de e-mail
janela.after(300, email.focus)

# ---------- Aqui acabam os elementos da janela ---------->

# Compila o Objeto da Janela (fica aqui até a janela de login encerrar)
janela.mainloop()

# Se o login deu certo, fecha a janela de login e abre o menu
# (se o cliente fechou pelo X, a janela já foi fechada e o menu não abre)
if login_ok:
    janela.destroy()
    abrir_menu()
# Instalar as seguintes biblioteca
#pip install customtkinter
#pip install pillow
#importar a biblioteca customtkinter e definir um ALIAS

import customtkinter as ctk
from PIL import Image
from tela_menu import abrir_menu

EMAIL = "cursosenai@gmail.com"
SENHA = "123"
login_ok = False

def valida_login():
    global login_ok
    email_digitado = email.get()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        status_login.configure(text="Login efetuado com sucesso!", text_color="green", font=("Roboto", 15, "bold"))
        login_ok = True
        janela.after(1000, janela.destroy)
    else:
        status_login.configure(text="Login ou senha incorretos!", text_color="red", font=("Roboto", 15, "bold"))

#Definindo a aparencia da janela com os comandos (light, dark ou sistem )
ctk.set_appearance_mode("dark")

#Defininfo a cor padrão dos elementos
ctk.set_default_color_theme("dark-blue")

#Criando uma janela (interface gráfica principal)
janela = ctk.CTk()

#Definindo as dimenções da janela em pixels

janela.geometry("500x600")  # 500 é a largura e 650 e é altura
#bloquei a maximizar da zanela
janela.resizable(False, False)

#Definir o titulo para a janela
janela.title("Login COTA FRETE")

# Aqui fica os elementos da jenela
# Inserindo o meu primeiro titulo 
titulo = ctk.CTkLabel(janela, text = "Bem vindo ao sistema", font=("Roboto", 21, "bold"))
titulo.pack(pady=40)

#Carregando a imagem
imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))

#Inserindo a imagem na janela
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

#Criando input para o email
email = ctk.CTkEntry(janela, placeholder_text= "Digite sue email", width =300, height=40)
email.pack(pady=15)

#Criando input para senha
senha = ctk.CTkEntry(janela, placeholder_text="Digite sua senha!", show="*", width=300, height=40)
senha.pack(pady=10)

#Criando botão de logar
botao = ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 12, "bold"), width=300, height=50, command=valida_login)
botao.pack(pady=20)

#Criando o campo que mostrará o status de login
status_login = ctk.CTkLabel(janela, text = "")
status_login.pack(pady=10)





#Compila o objeto da janela
janela.mainloop()

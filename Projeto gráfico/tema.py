# Este arquivo guarda as cores e as funções que todas as telas usam
import os
import math

# ---------- Cores do sistema ---------->
COR_FUNDO = "#070D1A"
COR_CARTAO = "#0F1930"
COR_CAMPO = "#16213D"
COR_BORDA = "#24325A"
COR_DESTAQUE = "#2F7BFF"
COR_DESTAQUE_HOVER = "#5B9BFF"
COR_SECUNDARIA = "#1E4FBF"
COR_SECUNDARIA_HOVER = "#2F6BEF"
COR_NEUTRA = "#1A2646"
COR_NEUTRA_HOVER = "#243461"
COR_PERIGO = "#B3261E"
COR_PERIGO_HOVER = "#E5372D"
COR_TEXTO_SUAVE = "#8A96B2"
COR_ERRO = "#FF5C5C"
COR_SUCESSO = "#3DDC97"

# Caminho do logo (funciona mesmo se o programa for aberto de outra pasta)
CAMINHO_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")


# ---------- Funções compartilhadas ---------->

# Coloca a janela no centro da tela
def centralizar(janela, largura, altura):
    x = (janela.winfo_screenwidth() - largura) // 2
    y = (janela.winfo_screenheight() - altura) // 3
    janela.geometry(f"{largura}x{altura}+{x}+{y}")


# Converte o texto digitado em número (aceita vírgula ou ponto)
def converte(texto):
    numero = float(texto.replace(",", "."))
    # Recusa valores como "nan" e "inf"
    if not math.isfinite(numero):
        raise ValueError
    return numero


# Quando o campo ganha o cursor, a borda fica azul
def destacar_foco(campo):
    campo.bind("<FocusIn>", lambda evento: campo.configure(border_color=COR_DESTAQUE))
    campo.bind("<FocusOut>", lambda evento: campo.configure(border_color=COR_BORDA))


# ENTER no campo leva o cursor para o próximo campo
def enter_vai_para(campo, proximo):
    campo.bind("<Return>", lambda evento: proximo.focus_set())


# ENTER no campo executa uma função (ex: fazer login ou calcular)
def enter_executa(campo, funcao):
    campo.bind("<Return>", lambda evento: funcao())


# Setas para cima e para baixo trocam a opção de uma lista suspensa
def setas_trocam_opcao(lista, valores):
    def trocar(passo):
        posicao = valores.index(lista.get())
        lista.set(valores[(posicao + passo) % len(valores)])
        return "break"

    lista.bind("<Up>", lambda evento: trocar(-1))
    lista.bind("<Down>", lambda evento: trocar(1))
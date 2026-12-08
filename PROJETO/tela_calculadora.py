# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk

# ---------- Cores do sistema (mesma paleta do login e do menu) ---------->
COR_FUNDO = "#0A1020"
COR_CAMPO = "#121B33"
COR_BORDA = "#24325A"
COR_DESTAQUE = "#2F7BFF"
COR_DESTAQUE_HOVER = "#5B9BFF"
COR_TEXTO_SUAVE = "#8A96B2"
COR_ERRO = "#FF5C5C"
COR_SUCESSO = "#3DDC97"


# Função que abre a janela da calculadora (o menu.py chama esta função)
def abrir_calculadora(janela_pai):

    # ---------- Funções ---------->

    # Converte o texto digitado em número (aceita vírgula ou ponto)
    def converte(texto):
        return float(texto.replace(",", "."))

    # Mostra o número sem ".0" quando for inteiro (ex: 10.0 vira 10)
    def formata(numero):
        numero = round(numero, 10)
        if numero == int(numero):
            return str(int(numero))
        return str(numero)

    # Função que realiza o cálculo (mesmas operações do calculadora.py)
    def realiza_calculo(num1, num2, operador):
        match operador:
            case "*":
                resultado = num1 * num2
            case "/":
                resultado = num1 / num2
            case "+":
                resultado = num1 + num2
            case "-":
                resultado = num1 - num2
            case "%":
                resultado = num1 * num2 / 100
        return resultado

    # Função do botão Calcular
    def calcular():
        try:
            num1 = converte(campo1.get())
            num2 = converte(campo2.get())
        except ValueError:
            status.configure(text="⚠  Digite dois números válidos", text_color=COR_ERRO)
            resultado_final.configure(text="")
            return

        operador = operacao.get()

        # Mesma regra do seu código: em divisão, nenhum número pode ser 0
        if operador == "/" and (num1 == 0 or num2 == 0):
            status.configure(text="⚠  Número 1 ou 2 não pode ser 0 em uma divisão", text_color=COR_ERRO)
            resultado_final.configure(text="")
            return

        resultado = realiza_calculo(num1, num2, operador)

        status.configure(text="")
        if operador == "%":
            resultado_final.configure(text=f"{formata(num1)} % de {formata(num2)}\n= {formata(resultado)}")
        else:
            resultado_final.configure(text=f"{formata(num1)} {operador} {formata(num2)}\n= {formata(resultado)}")

    # Função que limpa os campos para um novo cálculo
    def limpar():
        campo1.delete(0, "end")
        campo2.delete(0, "end")
        status.configure(text="")
        resultado_final.configure(text="")

    # Função que fecha esta janela e volta para o menu
    def voltar():
        tela.destroy()

    # ---------- Janela ---------->

    # Criando a janela filha (abre por cima do menu)
    tela = ctk.CTkToplevel(janela_pai)
    tela.geometry("420x560")
    tela.resizable(False, False)
    tela.title("CotaFrete - Calculadora")
    tela.configure(fg_color=COR_FUNDO)

    # Bloqueia o menu enquanto esta janela estiver aberta
    tela.after(150, tela.grab_set)
    tela.after(150, tela.focus)

    # Se o cliente fechar pelo X, também volta para o menu
    tela.protocol("WM_DELETE_WINDOW", voltar)

    # ---------- Aqui ficam os elementos da janela ---------->

    # Inserindo o título
    titulo = ctk.CTkLabel(tela, text="Calculadora", font=("Roboto", 26, "bold"))
    titulo.pack(pady=(30, 0))

    # Inserindo o subtítulo
    subtitulo = ctk.CTkLabel(tela, text="Digite os números e escolha a operação", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(0, 20))

    # Criando input para o primeiro número
    campo1 = ctk.CTkEntry(tela, placeholder_text="Primeiro número", width=300, height=46, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    campo1.pack(pady=6)

    # Criando input para o segundo número
    campo2 = ctk.CTkEntry(tela, placeholder_text="Segundo número", width=300, height=46, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    campo2.pack(pady=6)

    # Escolha da operação (+  -  *  /  %)
    operacao = ctk.CTkSegmentedButton(tela, values=["+", "-", "*", "/", "%"], width=300, height=42, font=("Roboto", 16, "bold"), selected_color=COR_DESTAQUE, selected_hover_color=COR_DESTAQUE_HOVER, unselected_color=COR_CAMPO)
    operacao.set("+")
    operacao.pack(pady=10)

    # Criando o Botão Calcular
    botao_calcular = ctk.CTkButton(tela, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=50, corner_radius=12, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=calcular)
    botao_calcular.pack(pady=(15, 5))

    # Campo de status (mensagens de erro)
    status = ctk.CTkLabel(tela, text="", font=("Roboto", 13, "bold"))
    status.pack()

    # Campo que mostra o resultado
    resultado_final = ctk.CTkLabel(tela, text="", font=("Roboto", 22, "bold"), text_color=COR_SUCESSO)
    resultado_final.pack(pady=10)

    # Criando o Botão Limpar
    botao_limpar = ctk.CTkButton(tela, text="Novo cálculo", font=("Roboto", 14, "bold"), width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, hover_color="#1B2848", command=limpar)
    botao_limpar.pack(pady=5)

    # Criando o Botão Voltar
    botao_voltar = ctk.CTkButton(tela, text="← Voltar ao menu", font=("Roboto", 14, "bold"), width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, hover_color="#1B2848", command=voltar)
    botao_voltar.pack(pady=5)

    # ---------- Aqui acabam os elementos da janela ---------->
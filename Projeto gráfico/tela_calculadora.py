# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk

# Importando o tema (cores e funções compartilhadas)
from tema import *


# Função que abre a janela da calculadora (o menu.py chama esta função)
def abrir_calculadora(janela_pai):

    # ---------- Funções ---------->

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

    # Mostra uma mensagem de erro e coloca o cursor no campo com problema
    def mostra_erro(texto, campo):
        status.configure(text=texto, text_color=COR_ERRO)
        rotulo_expressao.configure(text="")
        rotulo_resultado.configure(text="—", text_color=COR_TEXTO_SUAVE)
        campo.focus()

    # Função do botão Calcular
    def calcular():
        try:
            num1 = converte(campo1.get())
        except ValueError:
            mostra_erro("⚠  Digite um primeiro número válido", campo1)
            return

        try:
            num2 = converte(campo2.get())
        except ValueError:
            mostra_erro("⚠  Digite um segundo número válido", campo2)
            return

        operador = operacao.get()

        # Mesma regra do seu código: em divisão, nenhum número pode ser 0
        if operador == "/" and (num1 == 0 or num2 == 0):
            mostra_erro("⚠  Número 1 ou 2 não pode ser 0 em uma divisão", campo2)
            return

        resultado = realiza_calculo(num1, num2, operador)

        # Protege contra resultados grandes demais
        if abs(resultado) == float("inf"):
            mostra_erro("⚠  O resultado é grande demais", campo1)
            return

        status.configure(text="")
        if operador == "%":
            rotulo_expressao.configure(text=f"{formata(num1)} % de {formata(num2)}")
        else:
            rotulo_expressao.configure(text=f"{formata(num1)} {operador} {formata(num2)}")
        rotulo_resultado.configure(text=f"= {formata(resultado)}", text_color=COR_SUCESSO)

    # Função que limpa os campos para um novo cálculo
    def limpar():
        campo1.delete(0, "end")
        campo2.delete(0, "end")
        status.configure(text="")
        rotulo_expressao.configure(text="")
        rotulo_resultado.configure(text="—", text_color=COR_TEXTO_SUAVE)
        campo1.focus()

    # Digitar + * / % (ou - depois de um número) no teclado escolhe a operação
    def tecla_operador(evento, campo, avancar):
        tecla = evento.char
        if tecla in ("+", "*", "/", "%") or (tecla == "-" and campo.get() != ""):
            operacao.set(tecla)
            if avancar:
                campo2.focus()
            return "break"

    # Depois de clicar na operação com o mouse, o cursor volta para os campos
    def operacao_escolhida(valor):
        if campo1.get() == "":
            campo1.focus()
        else:
            campo2.focus()

    # Função que fecha esta janela e volta para o menu
    def voltar():
        tela.destroy()

    # Função que prepara a janela depois que ela aparece
    def preparar():
        try:
            tela.grab_set()
            campo1.focus_set()
        except Exception:
            pass

    # ---------- Janela ---------->

    # Criando a janela filha (abre por cima do menu)
    tela = ctk.CTkToplevel(janela_pai)
    centralizar(tela, 440, 750)
    tela.resizable(False, False)
    tela.title("CotaFrete - Calculadora")
    tela.configure(fg_color=COR_FUNDO)

    # Bloqueia o menu enquanto esta janela estiver aberta
    tela.after(200, preparar)

    # Se o cliente fechar pelo X, também volta para o menu
    tela.protocol("WM_DELETE_WINDOW", voltar)

    # A tecla ESC também volta para o menu (o ENTER nunca fecha a janela)
    tela.bind("<Escape>", lambda evento: voltar())

    # ---------- Aqui ficam os elementos da janela ---------->

    # Inserindo o título
    titulo = ctk.CTkLabel(tela, text="Calculadora", font=("Roboto", 26, "bold"))
    titulo.pack(pady=(28, 0))

    # Inserindo o subtítulo
    subtitulo = ctk.CTkLabel(tela, text="Digite os números e escolha a operação", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(0, 14))

    # Cartão com o formulário
    cartao = ctk.CTkFrame(tela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
    cartao.pack()

    # Criando input para o primeiro número
    rotulo1 = ctk.CTkLabel(cartao, text="Primeiro número", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo1.pack(anchor="w", padx=30, pady=(20, 0))
    campo1 = ctk.CTkEntry(cartao, placeholder_text="0", width=300, height=44, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 15))
    campo1.pack(padx=30, pady=(2, 10))

    # Escolha da operação (+  -  *  /  %)
    rotulo_operacao = ctk.CTkLabel(cartao, text="Operação", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_operacao.pack(anchor="w", padx=30)
    operacao = ctk.CTkSegmentedButton(cartao, values=["+", "-", "*", "/", "%"], width=300, height=42, font=("Roboto", 16, "bold"), selected_color=COR_DESTAQUE, selected_hover_color=COR_DESTAQUE_HOVER, unselected_color=COR_CAMPO, unselected_hover_color=COR_NEUTRA_HOVER, command=operacao_escolhida)
    operacao.set("+")
    operacao.pack(padx=30, pady=(2, 10))

    # Criando input para o segundo número
    rotulo2 = ctk.CTkLabel(cartao, text="Segundo número", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo2.pack(anchor="w", padx=30)
    campo2 = ctk.CTkEntry(cartao, placeholder_text="0", width=300, height=44, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 15))
    campo2.pack(padx=30, pady=(2, 14))

    # Criando o Botão Calcular
    botao_calcular = ctk.CTkButton(cartao, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=48, corner_radius=10, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=calcular)
    botao_calcular.pack(padx=30)

    # Campo de status (mensagens de erro)
    status = ctk.CTkLabel(cartao, text="", font=("Roboto", 13, "bold"))
    status.pack(pady=(8, 4))

    # Dica de teclado
    dica = ctk.CTkLabel(cartao, text="Dica: digite + - * / % no teclado para trocar a operação", font=("Roboto", 11), text_color=COR_TEXTO_SUAVE)
    dica.pack(pady=(0, 14))

    # Cartão do resultado
    cartao_resultado = ctk.CTkFrame(tela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
    cartao_resultado.pack(pady=(12, 0), fill="x", padx=(55, 55))

    rotulo_expressao = ctk.CTkLabel(cartao_resultado, text="", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
    rotulo_expressao.pack(pady=(12, 0))

    rotulo_resultado = ctk.CTkLabel(cartao_resultado, text="—", font=("Roboto", 30, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_resultado.pack(pady=(0, 12))

    # Linha com os botões Novo cálculo e Voltar lado a lado
    linha_botoes = ctk.CTkFrame(tela, fg_color="transparent")
    linha_botoes.pack(pady=14)

    # Criando o Botão Limpar
    botao_limpar = ctk.CTkButton(linha_botoes, text="Novo cálculo", font=("Roboto", 14, "bold"), width=146, height=42, corner_radius=10, fg_color=COR_NEUTRA, hover_color=COR_NEUTRA_HOVER, command=limpar)
    botao_limpar.grid(row=0, column=0, padx=(0, 8))

    # Criando o Botão Voltar
    botao_voltar = ctk.CTkButton(linha_botoes, text="← Voltar ao menu", font=("Roboto", 14, "bold"), width=146, height=42, corner_radius=10, fg_color=COR_NEUTRA, hover_color=COR_NEUTRA_HOVER, command=voltar)
    botao_voltar.grid(row=0, column=1)

    # ---------- Navegação com ENTER e efeito de foco ---------->

    # ENTER no primeiro número vai para o segundo, e no segundo calcula
    enter_vai_para(campo1, campo2)
    enter_executa(campo2, calcular)

    # Digitar um operador no teclado escolhe a operação
    campo1.bind("<KeyPress>", lambda evento: tecla_operador(evento, campo1, True))
    campo2.bind("<KeyPress>", lambda evento: tecla_operador(evento, campo2, False))

    # Borda azul no campo onde está o cursor
    destacar_foco(campo1)
    destacar_foco(campo2)

    # ---------- Aqui acabam os elementos da janela ---------->
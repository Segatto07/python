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

# ---------- Dados do seu código original ---------->
AEROPORTOS = [
    "Congonhas - SP",
    "Guarulhos - SP",
    "Campo de Marte - SP",
    "Pinto Martins - CE",
    "Eduardo Gomes - AM",
]
DISTANCIAS = [102, 112, 98, 2922, 6294]

EMBALAGENS = ["Caixa de Papelão", "Caixa Container"]
FATORES = [0.015, 0.026]  # 0.015 = papelão e 0.026 = container


# Função que abre a janela de cotação (o menu.py chama esta função)
def abrir_cotacao(janela_pai):

    # ---------- Funções ---------->

    # Converte o texto digitado em número (aceita vírgula ou ponto)
    def converte(texto):
        return float(texto.replace(",", "."))

    # Formata o valor no padrão brasileiro: R$ 1.234,56
    def formata_real(valor):
        texto = f"{valor:,.2f}"
        texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
        return "R$ " + texto

    # Função que calcula o frete (mesma fórmula do cotacao_frete.py)
    def calcular():
        try:
            y = converte(altura.get())
            x = converte(largura.get())
            z = converte(profundidade.get())
            w = converte(peso.get())
        except ValueError:
            status.configure(text="⚠  Preencha todos os campos com números", text_color=COR_ERRO)
            resultado.configure(text="")
            return

        if y <= 0 or x <= 0 or z <= 0 or w <= 0:
            status.configure(text="⚠  Os valores precisam ser maiores que zero", text_color=COR_ERRO)
            resultado.configure(text="")
            return

        # Descobre qual destino e qual embalagem foram escolhidos
        posicao_destino = AEROPORTOS.index(destino.get())
        posicao_embalagem = EMBALAGENS.index(embalagem.get())

        distancia = DISTANCIAS[posicao_destino]
        f = FATORES[posicao_embalagem]

        # Calculo da cubagem e do peso real
        cubagem = y * x * z * 166.67

        if cubagem >= w:
            peso_real = cubagem
        else:
            peso_real = w

        valor_frete = round(peso_real * distancia * f, 2)

        status.configure(text="Cotação realizada com sucesso!", text_color=COR_SUCESSO)
        resultado.configure(
            text=f"Aeroporto: {destino.get()}\n"
                 f"Distância: {distancia} km\n"
                 f"Embalagem: {embalagem.get()}\n\n"
                 f"Valor do Frete: {formata_real(valor_frete)}"
        )

    # Função que limpa os campos para uma nova cotação
    def limpar():
        altura.delete(0, "end")
        largura.delete(0, "end")
        profundidade.delete(0, "end")
        peso.delete(0, "end")
        status.configure(text="")
        resultado.configure(text="")

    # Função que fecha esta janela e volta para o menu
    def voltar():
        tela.destroy()

    # ---------- Janela ---------->

    # Criando a janela filha (abre por cima do menu)
    tela = ctk.CTkToplevel(janela_pai)
    tela.geometry("420x700")
    tela.resizable(False, False)
    tela.title("CotaFrete - Cotação de Frete")
    tela.configure(fg_color=COR_FUNDO)

    # Bloqueia o menu enquanto esta janela estiver aberta
    tela.after(150, tela.grab_set)
    tela.after(150, tela.focus)

    # Se o cliente fechar pelo X, também volta para o menu
    tela.protocol("WM_DELETE_WINDOW", voltar)

    # ---------- Aqui ficam os elementos da janela ---------->

    # Inserindo o título
    titulo = ctk.CTkLabel(tela, text="Cotação de Frete", font=("Roboto", 26, "bold"))
    titulo.pack(pady=(30, 0))

    # Inserindo o subtítulo
    subtitulo = ctk.CTkLabel(tela, text="Preencha os dados da sua carga", font=("Roboto", 14), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(0, 15))

    # Escolha do destino
    rotulo_destino = ctk.CTkLabel(tela, text="Aeroporto de destino", font=("Roboto", 13), text_color=COR_TEXTO_SUAVE)
    rotulo_destino.pack(anchor="w", padx=60)
    destino = ctk.CTkOptionMenu(tela, values=AEROPORTOS, width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, button_color=COR_BORDA, button_hover_color=COR_DESTAQUE, font=("Roboto", 14))
    destino.pack(pady=(2, 8))

    # Escolha da embalagem
    rotulo_embalagem = ctk.CTkLabel(tela, text="Tipo de embalagem", font=("Roboto", 13), text_color=COR_TEXTO_SUAVE)
    rotulo_embalagem.pack(anchor="w", padx=60)
    embalagem = ctk.CTkOptionMenu(tela, values=EMBALAGENS, width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, button_color=COR_BORDA, button_hover_color=COR_DESTAQUE, font=("Roboto", 14))
    embalagem.pack(pady=(2, 8))

    # Criando input para a altura
    altura = ctk.CTkEntry(tela, placeholder_text="Altura em metros", width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    altura.pack(pady=5)

    # Criando input para a largura
    largura = ctk.CTkEntry(tela, placeholder_text="Largura em metros", width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    largura.pack(pady=5)

    # Criando input para a profundidade
    profundidade = ctk.CTkEntry(tela, placeholder_text="Profundidade em metros", width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    profundidade.pack(pady=5)

    # Criando input para o peso
    peso = ctk.CTkEntry(tela, placeholder_text="Peso em KG", width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    peso.pack(pady=5)

    # Criando o Botão Calcular
    botao_calcular = ctk.CTkButton(tela, text="CALCULAR FRETE", font=("Roboto", 15, "bold"), width=300, height=50, corner_radius=12, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=calcular)
    botao_calcular.pack(pady=(15, 5))

    # Campo de status (erros e sucesso)
    status = ctk.CTkLabel(tela, text="", font=("Roboto", 13, "bold"))
    status.pack()

    # Campo que mostra o resultado da cotação
    resultado = ctk.CTkLabel(tela, text="", font=("Roboto", 15, "bold"), justify="left")
    resultado.pack(pady=5)

    # Criando o Botão Limpar
    botao_limpar = ctk.CTkButton(tela, text="Nova cotação", font=("Roboto", 14, "bold"), width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, hover_color="#1B2848", command=limpar)
    botao_limpar.pack(pady=(5, 5))

    # Criando o Botão Voltar
    botao_voltar = ctk.CTkButton(tela, text="← Voltar ao menu", font=("Roboto", 14, "bold"), width=300, height=42, corner_radius=12, fg_color=COR_CAMPO, hover_color="#1B2848", command=voltar)
    botao_voltar.pack(pady=5)

    # ---------- Aqui acabam os elementos da janela ---------->
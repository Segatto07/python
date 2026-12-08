# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk

# Importando o tema (cores e funções compartilhadas)
from tema import *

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

    # Formata o valor no padrão brasileiro: R$ 1.234,56
    def formata_real(valor):
        texto = f"{valor:,.2f}"
        texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
        return "R$ " + texto

    # Mostra uma mensagem de erro e coloca o cursor no campo com problema
    def mostra_erro(texto, campo):
        status.configure(text=texto, text_color=COR_ERRO)
        rotulo_valor.configure(text="—", text_color=COR_TEXTO_SUAVE)
        rotulo_detalhes.configure(text="")
        campo.focus()

    # Função que calcula o frete (mesma fórmula do cotacao_frete.py)
    def calcular():
        # Valida os quatro campos, um por vez, na ordem do formulário
        lista_campos = [
            (altura, "a altura"),
            (largura, "a largura"),
            (profundidade, "a profundidade"),
            (peso, "o peso"),
        ]
        numeros = []

        for campo, nome in lista_campos:
            try:
                numero = converte(campo.get())
            except ValueError:
                mostra_erro(f"⚠  Informe {nome} com um número válido", campo)
                return

            if numero <= 0:
                mostra_erro(f"⚠  {nome} precisa ser maior que zero".capitalize(), campo)
                return

            numeros.append(numero)

        y, x, z, w = numeros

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

        # Mostra o resultado
        peso_texto = f"{peso_real:.2f}".replace(".", ",")
        status.configure(text="✔  Cotação realizada com sucesso!", text_color=COR_SUCESSO)
        rotulo_valor.configure(text=formata_real(valor_frete), text_color=COR_SUCESSO)
        rotulo_detalhes.configure(
            text=f"{destino.get()}  •  {distancia} km\n"
                 f"{embalagem.get()}  •  peso considerado: {peso_texto} kg"
        )

    # Função que limpa os campos para uma nova cotação
    def limpar():
        altura.delete(0, "end")
        largura.delete(0, "end")
        profundidade.delete(0, "end")
        peso.delete(0, "end")
        status.configure(text="")
        rotulo_valor.configure(text="—", text_color=COR_TEXTO_SUAVE)
        rotulo_detalhes.configure(text="")
        destino.focus_set()

    # Função que fecha esta janela e volta para o menu
    def voltar():
        tela.destroy()

    # Função que prepara a janela depois que ela aparece
    def preparar():
        try:
            tela.grab_set()
            destino.focus_set()
        except Exception:
            pass

    # ---------- Janela ---------->

    # Criando a janela filha (abre por cima do menu)
    tela = ctk.CTkToplevel(janela_pai)
    centralizar(tela, 480, 750)
    tela.resizable(False, False)
    tela.title("CotaFrete - Cotação de Frete")
    tela.configure(fg_color=COR_FUNDO)

    # Bloqueia o menu enquanto esta janela estiver aberta
    tela.after(200, preparar)

    # Se o cliente fechar pelo X, também volta para o menu
    tela.protocol("WM_DELETE_WINDOW", voltar)

    # A tecla ESC também volta para o menu (o ENTER nunca fecha a janela)
    tela.bind("<Escape>", lambda evento: voltar())

    # ---------- Aqui ficam os elementos da janela ---------->

    # Inserindo o título
    titulo = ctk.CTkLabel(tela, text="Cotação de Frete", font=("Roboto", 26, "bold"))
    titulo.pack(pady=(24, 0))

    # Inserindo o subtítulo
    subtitulo = ctk.CTkLabel(tela, text="Preencha os dados da sua carga  •  ENTER avança", font=("Roboto", 13), text_color=COR_TEXTO_SUAVE)
    subtitulo.pack(pady=(0, 14))

    # Cartão com o formulário
    cartao = ctk.CTkFrame(tela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
    cartao.pack()

    # Escolha do destino
    rotulo_destino = ctk.CTkLabel(cartao, text="Aeroporto de destino", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_destino.pack(anchor="w", padx=30, pady=(18, 0))
    destino = ctk.CTkComboBox(cartao, values=AEROPORTOS, state="readonly", width=300, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, button_color=COR_BORDA, button_hover_color=COR_DESTAQUE,  dropdown_fg_color=COR_CAMPO, dropdown_hover_color=COR_DESTAQUE, font=("Roboto", 14), dropdown_font=("Roboto", 14), command=lambda valor: embalagem.focus_set())
    destino.pack(padx=30, pady=(2, 10))

    # Escolha da embalagem
    rotulo_embalagem = ctk.CTkLabel(cartao, text="Tipo de embalagem", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_embalagem.pack(anchor="w", padx=30)
    embalagem = ctk.CTkComboBox(cartao, values=EMBALAGENS, state="readonly", width=300, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, button_color=COR_BORDA, button_hover_color=COR_DESTAQUE, dropdown_fg_color=COR_CAMPO, dropdown_hover_color=COR_DESTAQUE, font=("Roboto", 14), dropdown_font=("Roboto", 14), command=lambda valor: altura.focus_set())
    embalagem.pack(padx=30, pady=(2, 10))

    # Linha com altura, largura e profundidade lado a lado
    linha = ctk.CTkFrame(cartao, fg_color="transparent")
    linha.pack(padx=30)

    rotulo_altura = ctk.CTkLabel(linha, text="Altura (m)", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_altura.grid(row=0, column=0, sticky="w")
    rotulo_largura = ctk.CTkLabel(linha, text="Largura (m)", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_largura.grid(row=0, column=1, sticky="w", padx=(9, 0))
    rotulo_profundidade = ctk.CTkLabel(linha, text="Profund. (m)", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_profundidade.grid(row=0, column=2, sticky="w", padx=(9, 0))

    # Criando input para a altura
    altura = ctk.CTkEntry(linha, placeholder_text="0,00", width=94, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    altura.grid(row=1, column=0, pady=(2, 10))

    # Criando input para a largura
    largura = ctk.CTkEntry(linha, placeholder_text="0,00", width=94, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    largura.grid(row=1, column=1, padx=(9, 0), pady=(2, 10))

    # Criando input para a profundidade
    profundidade = ctk.CTkEntry(linha, placeholder_text="0,00", width=94, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    profundidade.grid(row=1, column=2, padx=(9, 0), pady=(2, 10))

    # Criando input para o peso
    rotulo_peso = ctk.CTkLabel(cartao, text="Peso (kg)", font=("Roboto", 13, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_peso.pack(anchor="w", padx=30)
    peso = ctk.CTkEntry(cartao, placeholder_text="0,00", width=300, height=40, corner_radius=10, fg_color=COR_CAMPO, border_color=COR_BORDA, font=("Roboto", 14))
    peso.pack(padx=30, pady=(2, 14))

    # Criando o Botão Calcular
    botao_calcular = ctk.CTkButton(cartao, text="CALCULAR FRETE", font=("Roboto", 15, "bold"), width=300, height=48, corner_radius=10, fg_color=COR_DESTAQUE, hover_color=COR_DESTAQUE_HOVER, command=calcular)
    botao_calcular.pack(padx=30)

    # Campo de status (erros e sucesso)
    status = ctk.CTkLabel(cartao, text="", font=("Roboto", 13, "bold"))
    status.pack(pady=(8, 12))

    # Cartão do resultado
    cartao_resultado = ctk.CTkFrame(tela, fg_color=COR_CARTAO, corner_radius=20, border_width=1, border_color=COR_BORDA)
    cartao_resultado.pack(pady=(12, 0), fill="x", padx=(60, 60))

    rotulo_titulo_resultado = ctk.CTkLabel(cartao_resultado, text="VALOR DO FRETE", font=("Roboto", 12, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_titulo_resultado.pack(pady=(12, 0))

    rotulo_valor = ctk.CTkLabel(cartao_resultado, text="—", font=("Roboto", 32, "bold"), text_color=COR_TEXTO_SUAVE)
    rotulo_valor.pack()

    rotulo_detalhes = ctk.CTkLabel(cartao_resultado, text="", font=("Roboto", 12), text_color=COR_TEXTO_SUAVE, justify="center")
    rotulo_detalhes.pack(pady=(0, 12))

    # Linha com os botões Nova cotação e Voltar lado a lado
    linha_botoes = ctk.CTkFrame(tela, fg_color="transparent")
    linha_botoes.pack(pady=14)

    # Criando o Botão Limpar
    botao_limpar = ctk.CTkButton(linha_botoes, text="Nova cotação", font=("Roboto", 14, "bold"), width=146, height=42, corner_radius=10, fg_color=COR_NEUTRA, hover_color=COR_NEUTRA_HOVER, command=limpar)
    botao_limpar.grid(row=0, column=0, padx=(0, 8))

    # Criando o Botão Voltar
    botao_voltar = ctk.CTkButton(linha_botoes, text="← Voltar ao menu", font=("Roboto", 14, "bold"), width=146, height=42, corner_radius=10, fg_color=COR_NEUTRA, hover_color=COR_NEUTRA_HOVER, command=voltar)
    botao_voltar.grid(row=0, column=1)

    # ---------- Navegação com ENTER e efeito de foco ---------->

    # Ordem do formulário: destino > embalagem > altura > largura > profundidade > peso > calcular
    enter_vai_para(destino, embalagem)
    enter_vai_para(embalagem, altura)
    enter_vai_para(altura, largura)
    enter_vai_para(largura, profundidade)
    enter_vai_para(profundidade, peso)
    enter_executa(peso, calcular)

    # Setas para cima e para baixo trocam a opção das listas
    setas_trocam_opcao(destino, AEROPORTOS)
    setas_trocam_opcao(embalagem, EMBALAGENS)

    # Borda azul no campo onde está o cursor
    for campo in (destino, embalagem, altura, largura, profundidade, peso):
        destacar_foco(campo)

    # ---------- Aqui acabam os elementos da janela ---------->
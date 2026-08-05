import math
import random
import textwrap
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import matplotlib.patches as patches
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def calcular_minimo_tugs(comodo, perimetro, largura):
    """Calcula quantidade mínima de TUGs segundo NBR 5410"""
    if comodo == "Banheiro":
        return 1
    elif comodo in ["Cozinha", "Área de Serviço"]:
        return max(3, int(-(-perimetro // 3500)))
    else:  # Quarto, Sala, Escritório
        return max(1, int(-(-perimetro // 5000)))


# --- DESENHO DE ELEMENTOS ARQUITETÔNICOS (PORTAS E JANELAS) ---


def desenhar_porta(
    ax, x, y, parede, largura_p=800, esp_parede=150, sentido_canto="inicio"
):
    """
    Desenha porta simples abrindo para DENTRO com fechamento de topo de parede grosso.
    """
    if parede == "inferior":
        x1, x2 = x, x + largura_p
        ax.plot([x1, x2], [0, 0], color="white", lw=4, zorder=2)
        ax.plot([x1, x2], [esp_parede, esp_parede], color="white", lw=4, zorder=2)

        ax.plot([x1, x1], [0, esp_parede], "k-", lw=2.5, zorder=3)
        ax.plot([x2, x2], [0, esp_parede], "k-", lw=2.5, zorder=3)

        if sentido_canto == "inicio":
            ax.plot([x1, x1], [esp_parede, esp_parede + largura_p], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x1, esp_parede),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=0,
                theta2=90,
                color="black",
                lw=1,
                zorder=3,
            )
        else:
            ax.plot([x2, x2], [esp_parede, esp_parede + largura_p], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x2, esp_parede),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=90,
                theta2=180,
                color="black",
                lw=1,
                zorder=3,
            )
        ax.add_patch(arc)

    elif parede == "superior":
        x1, x2 = x, x + largura_p
        ax.plot([x1, x2], [y, y], color="white", lw=4, zorder=2)
        ax.plot([x1, x2], [y - esp_parede, y - esp_parede], color="white", lw=4, zorder=2)

        ax.plot([x1, x1], [y - esp_parede, y], "k-", lw=2.5, zorder=3)
        ax.plot([x2, x2], [y - esp_parede, y], "k-", lw=2.5, zorder=3)

        if sentido_canto == "inicio":
            ax.plot([x1, x1], [y - esp_parede, y - esp_parede - largura_p], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x1, y - esp_parede),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=270,
                theta2=360,
                color="black",
                lw=1,
                zorder=3,
            )
        else:
            ax.plot([x2, x2], [y - esp_parede, y - esp_parede - largura_p], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x2, y - esp_parede),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=180,
                theta2=270,
                color="black",
                lw=1,
                zorder=3,
            )
        ax.add_patch(arc)

    elif parede == "esquerda":
        y1, y2 = y, y + largura_p
        ax.plot([0, 0], [y1, y2], color="white", lw=4, zorder=2)
        ax.plot([esp_parede, esp_parede], [y1, y2], color="white", lw=4, zorder=2)

        ax.plot([0, esp_parede], [y1, y1], "k-", lw=2.5, zorder=3)
        ax.plot([0, esp_parede], [y2, y2], "k-", lw=2.5, zorder=3)

        if sentido_canto == "inicio":
            ax.plot([esp_parede, esp_parede + largura_p], [y1, y1], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (esp_parede, y1),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=0,
                theta2=90,
                color="black",
                lw=1,
                zorder=3,
            )
        else:
            ax.plot([esp_parede, esp_parede + largura_p], [y2, y2], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (esp_parede, y2),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=270,
                theta2=360,
                color="black",
                lw=1,
                zorder=3,
            )
        ax.add_patch(arc)

    elif parede == "direita":
        y1, y2 = y, y + largura_p
        ax.plot([x, x], [y1, y2], color="white", lw=4, zorder=2)
        ax.plot([x - esp_parede, x - esp_parede], [y1, y2], color="white", lw=4, zorder=2)

        ax.plot([x - esp_parede, x], [y1, y1], "k-", lw=2.5, zorder=3)
        ax.plot([x - esp_parede, x], [y2, y2], "k-", lw=2.5, zorder=3)

        if sentido_canto == "inicio":
            ax.plot([x - esp_parede, x - esp_parede - largura_p], [y1, y1], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x - esp_parede, y1),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=90,
                theta2=180,
                color="black",
                lw=1,
                zorder=3,
            )
        else:
            ax.plot([x - esp_parede, x - esp_parede - largura_p], [y2, y2], "k-", lw=1.5, zorder=3)
            arc = patches.Arc(
                (x - esp_parede, y2),
                width=2 * largura_p,
                height=2 * largura_p,
                angle=0,
                theta1=180,
                theta2=270,
                color="black",
                lw=1,
                zorder=3,
            )
        ax.add_patch(arc)


def desenhar_janela(ax, x, y, parede, com_janela=1200, esp_parede=150):
    """
    Desenha a janela perfeitamente embutida DENTRO da espessura da parede.
    """
    if parede in ["superior", "inferior"]:
        y_ext = y if parede == "superior" else 0
        y_int = y - esp_parede if parede == "superior" else esp_parede
        
        ax.plot([x, x + com_janela], [y_ext, y_ext], color="white", lw=5, zorder=2)
        ax.plot([x, x + com_janela], [y_int, y_int], color="white", lw=5, zorder=2)

        y_mid1 = y_int + (y_ext - y_int) * 0.35
        y_mid2 = y_int + (y_ext - y_int) * 0.65

        ax.plot([x, x + com_janela], [y_ext, y_ext], "k-", lw=1.5, zorder=3)
        ax.plot([x, x + com_janela], [y_int, y_int], "k-", lw=1.5, zorder=3)
        ax.plot([x, x + com_janela], [y_mid1, y_mid1], "k-", lw=1.0, zorder=3)
        ax.plot([x, x + com_janela], [y_mid2, y_mid2], "k-", lw=1.0, zorder=3)

        ax.plot([x, x], [y_ext, y_int], "k-", lw=2.0, zorder=3)
        ax.plot([x + com_janela, x + com_janela], [y_ext, y_int], "k-", lw=2.0, zorder=3)

    else:
        x_ext = x if parede == "direita" else 0
        x_int = x - esp_parede if parede == "direita" else esp_parede

        ax.plot([x_ext, x_ext], [y, y + com_janela], color="white", lw=5, zorder=2)
        ax.plot([x_int, x_int], [y, y + com_janela], color="white", lw=5, zorder=2)

        x_mid1 = x_int + (x_ext - x_int) * 0.35
        x_mid2 = x_int + (x_ext - x_int) * 0.65

        ax.plot([x_ext, x_ext], [y, y + com_janela], "k-", lw=1.5, zorder=3)
        ax.plot([x_int, x_int], [y, y + com_janela], "k-", lw=1.5, zorder=3)
        ax.plot([x_mid1, x_mid1], [y, y + com_janela], "k-", lw=1.0, zorder=3)
        ax.plot([x_mid2, x_mid2], [y, y + com_janela], "k-", lw=1.0, zorder=3)

        ax.plot([x_ext, x_int], [y, y], "k-", lw=2.0, zorder=3)
        ax.plot([x_ext, x_int], [y + com_janela, y + com_janela], "k-", lw=2.0, zorder=3)


# --- DESENHO DE TOMADAS E INTERRUPTORES ---


def desenhar_tomada(ax, x_p, y_p, parede, legenda, eh_tue=False, alt_tipo=1):
    t_size = 110
    h_tri = 90
    stem_len = 60

    if parede == "superior":
        x_base_c, y_base_c = x_p, y_p - stem_len
        y_tip = y_base_c - h_tri
        ax.plot([x_p, x_base_c], [y_p, y_base_c], color="black", lw=1.2, zorder=3)
        pts = [
            [x_base_c - t_size / 2, y_base_c],
            [x_base_c + t_size / 2, y_base_c],
            [x_base_c, y_tip],
        ]
        pts_half = [
            [x_base_c, y_base_c],
            [x_base_c + t_size / 2, y_base_c],
            [x_base_c, y_tip],
        ]
        txt_x, txt_y = x_p, y_tip - 50
        ha_txt, va_txt = "center", "top"

    elif parede == "inferior":
        x_base_c, y_base_c = x_p, y_p + stem_len
        y_tip = y_base_c + h_tri
        ax.plot([x_p, x_base_c], [y_p, y_base_c], color="black", lw=1.2, zorder=3)
        pts = [
            [x_base_c - t_size / 2, y_base_c],
            [x_base_c + t_size / 2, y_base_c],
            [x_base_c, y_tip],
        ]
        pts_half = [
            [x_base_c, y_base_c],
            [x_base_c + t_size / 2, y_base_c],
            [x_base_c, y_tip],
        ]
        txt_x, txt_y = x_p, y_tip + 50
        ha_txt, va_txt = "center", "bottom"

    elif parede == "esquerda":
        x_base_c, y_base_c = x_p + stem_len, y_p
        x_tip = x_base_c + h_tri
        ax.plot([x_p, x_base_c], [y_p, y_base_c], color="black", lw=1.2, zorder=3)
        pts = [
            [x_base_c, y_base_c - t_size / 2],
            [x_base_c, y_base_c + t_size / 2],
            [x_tip, y_base_c],
        ]
        pts_half = [
            [x_base_c, y_base_c],
            [x_base_c, y_base_c + t_size / 2],
            [x_tip, y_base_c],
        ]
        txt_x, txt_y = x_tip + 50, y_p
        ha_txt, va_txt = "left", "center"

    else:  # direita
        x_base_c, y_base_c = x_p - stem_len, y_p
        x_tip = x_base_c - h_tri
        ax.plot([x_p, x_base_c], [y_p, y_base_c], color="black", lw=1.2, zorder=3)
        pts = [
            [x_base_c, y_base_c - t_size / 2],
            [x_base_c, y_base_c + t_size / 2],
            [x_tip, y_base_c],
        ]
        pts_half = [
            [x_base_c, y_base_c],
            [x_base_c, y_base_c + t_size / 2],
            [x_tip, y_base_c],
        ]
        txt_x, txt_y = x_tip - 50, y_p
        ha_txt, va_txt = "right", "center"

    if eh_tue:
        ax.add_patch(plt.Polygon(pts, color="black", zorder=4))
        color_txt = "darkred"
    else:
        color_txt = "black"
        if alt_tipo == 1:
            ax.add_patch(
                plt.Polygon(
                    pts,
                    fill=True,
                    facecolor="white",
                    edgecolor="black",
                    lw=1.2,
                    zorder=4,
                )
            )
        elif alt_tipo == 2:
            ax.add_patch(
                plt.Polygon(
                    pts,
                    fill=True,
                    facecolor="white",
                    edgecolor="black",
                    lw=1.2,
                    zorder=4,
                )
            )
            ax.add_patch(plt.Polygon(pts_half, color="black", zorder=5))
        else:
            ax.add_patch(plt.Polygon(pts, color="black", zorder=4))

    ax.text(
        txt_x,
        txt_y,
        legenda,
        fontsize=7,
        fontweight="bold",
        color=color_txt,
        ha=ha_txt,
        va=va_txt,
        zorder=6,
    )


def desenhar_interruptor(ax, x_parede, y_parede, parede, letra, tipo="simples"):
    raio = 50
    dist_haste = 80

    if parede == "superior":
        x_c, y_c = x_parede, y_parede - dist_haste - raio
        ax.plot(
            [x_parede, x_c],
            [y_parede, y_parede - dist_haste],
            color="black",
            lw=1.2,
        )
        txt_x, txt_y = x_c + raio + 30, y_c
        ha, va = "left", "center"
    elif parede == "inferior":
        x_c, y_c = x_parede, y_parede + dist_haste + raio
        ax.plot(
            [x_parede, x_c],
            [y_parede, y_parede + dist_haste],
            color="black",
            lw=1.2,
        )
        txt_x, txt_y = x_c + raio + 30, y_c
        ha, va = "left", "center"
    elif parede == "esquerda":
        x_c, y_c = x_parede + dist_haste + raio, y_parede
        ax.plot(
            [x_parede, x_parede + dist_haste],
            [y_parede, y_c],
            color="black",
            lw=1.2,
        )
        txt_x, txt_y = x_c, y_c - raio - 40
        ha, va = "center", "top"
    else:  # direita
        x_c, y_c = x_parede - dist_haste - raio, y_parede
        ax.plot(
            [x_parede, x_parede - dist_haste],
            [y_parede, y_c],
            color="black",
            lw=1.2,
        )
        txt_x, txt_y = x_c, y_c - raio - 40
        ha, va = "center", "top"

    fill_color = "black" if tipo == "paralelo" else "white"
    circle_sw = plt.Circle(
        (x_c, y_c),
        raio,
        fill=True,
        facecolor=fill_color,
        edgecolor="black",
        lw=1.2,
        zorder=4,
    )
    ax.add_patch(circle_sw)
    ax.text(
        txt_x,
        txt_y,
        letra,
        fontsize=8,
        fontweight="bold",
        ha=ha,
        va=va,
        zorder=5,
    )


# --- FUNÇÃO GERADORA DE ESTADO E DESENHO ---


def gerar_dados_planta(comodo="Quarto"):
    """Gera o estado determinístico de uma nova planta para reuso visual e em PDF."""
    largura = random.choice([3500, 4000, 4500, 5000, 5500, 6000])
    comprimento = random.choice([3500, 4000, 4500, 5000])
    pe_direito = random.choice([2400, 2500, 2700, 2800, 3000])
    espessura_parede = random.choice([120, 150, 200])

    perimetro = 2 * (largura + comprimento)
    area = (largura / 1000) * (comprimento / 1000)

    # 1. Iluminação (Configuração reestruturada conforme especificações)
    esquema_comandos = []
    lista_lampadas_letras = []

    if comodo == "Banheiro":
        esquema_comandos = [("a", "simples", 1)]
        lista_lampadas_letras = ["a"]

    elif comodo == "Quarto":
        # 1 lâmpada (70%) ou 2 lâmpadas (30%)
        qtd_lampadas = 1 if random.random() < 0.7 else 2
        if qtd_lampadas == 1:
            tipo_sw = "simples" if random.random() < 0.5 else "paralelo"
            esquema_comandos = [("a", tipo_sw, 1)]
            lista_lampadas_letras = ["a"]
        else:
            # 2 lâmpadas: 50% mesma sequência ('a','a'), 50% sequências diferentes ('a','b')
            mesma_seq = random.random() < 0.5
            if mesma_seq:
                tipo_sw = "simples" if random.random() < 0.5 else "paralelo"
                esquema_comandos = [("a", tipo_sw, 2)]
                lista_lampadas_letras = ["a", "a"]
            else:
                tipo_sw_a = "simples" if random.random() < 0.5 else "paralelo"
                tipo_sw_b = "simples" if random.random() < 0.5 else "paralelo"
                esquema_comandos = [("a", tipo_sw_a, 1), ("b", tipo_sw_b, 1)]
                lista_lampadas_letras = ["a", "b"]

    elif comodo == "Sala":
        # 1 a 4 lâmpadas com probabilidade igual (25% cada)
        qtd_lampadas = random.choice([1, 2, 3, 4])
        letras_disponiveis = ["a", "b", "c", "d"]
        
        if qtd_lampadas == 1:
            atribuicao = ["a"]
        else:
            # Análise combinatória de sequências (50% todas iguais vs 50% distribuição combinatória)
            if random.random() < 0.5:
                atribuicao = ["a"] * qtd_lampadas
            else:
                # Sorteio combinatório aleatório de letras para cada lâmpada
                atribuicao = [random.choice(letras_disponiveis[:qtd_lampadas]) for _ in range(qtd_lampadas)]
                # Garantir ordenação alfabética relativa
                mapa_letras = {}
                count_letra = 0
                atribuicao_normalizada = []
                for item in atribuicao:
                    if item not in mapa_letras:
                        mapa_letras[item] = letras_disponiveis[count_letra]
                        count_letra += 1
                    atribuicao_normalizada.append(mapa_letras[item])
                atribuicao = atribuicao_normalizada

        lista_lampadas_letras = atribuicao
        
        # Agrupar lâmpadas por sequência e aplicar chance de 60% simples e 40% paralelo por sequência
        seq_counts = {}
        for l in atribuicao:
            seq_counts[l] = seq_counts.get(l, 0) + 1
        
        for letra in sorted(seq_counts.keys()):
            tipo_sw = "simples" if random.random() < 0.6 else "paralelo"
            esquema_comandos.append((letra, tipo_sw, seq_counts[letra]))

    elif comodo == "Cozinha":
        # 1 a 3 lâmpadas (probabilidade igual)
        qtd_lampadas = random.choice([1, 2, 3])
        letras_disponiveis = ["a", "b", "c"]
        
        if qtd_lampadas == 1:
            atribuicao = ["a"]
        else:
            # 50% chance de sequências iguais, 50% de combinação de sequências diferentes
            if random.random() < 0.5:
                atribuicao = ["a"] * qtd_lampadas
            else:
                atribuicao = [random.choice(letras_disponiveis[:qtd_lampadas]) for _ in range(qtd_lampadas)]
                mapa_letras = {}
                count_letra = 0
                atribuicao_normalizada = []
                for item in atribuicao:
                    if item not in mapa_letras:
                        mapa_letras[item] = letras_disponiveis[count_letra]
                        count_letra += 1
                    atribuicao_normalizada.append(mapa_letras[item])
                atribuicao = atribuicao_normalizada

        lista_lampadas_letras = atribuicao
        
        # Cozinha sempre possui interruptores simples
        seq_counts = {}
        for l in atribuicao:
            seq_counts[l] = seq_counts.get(l, 0) + 1
            
        for letra in sorted(seq_counts.keys()):
            esquema_comandos.append((letra, "simples", seq_counts[letra]))

    num_pontos_luz = len(lista_lampadas_letras)

    # Disposição geométrica das lâmpadas na planta
    coords_lampadas = []
    if num_pontos_luz <= 2:
        for i in range(num_pontos_luz):
            coords_lampadas.append(
                (
                    largura * ((i + 1) / (num_pontos_luz + 1)),
                    comprimento * 0.5,
                )
            )
    else:
        x_positions = [largura * 0.33, largura * 0.67]
        y_positions = [comprimento * 0.67, comprimento * 0.33]
        for i in range(num_pontos_luz):
            coords_lampadas.append((x_positions[i % 2], y_positions[i // 2]))

    # 2. Portas
    qtd_portas = 1 if comodo == "Banheiro" else (1 if random.random() < 0.8 else 2)
    paredes_todas = ["inferior", "superior", "esquerda", "direita"]
    paredes_portas = random.sample(paredes_todas, qtd_portas)

    portas_info = []
    largura_porta = 800
    margem_canto = 200
    x_min, x_max = espessura_parede, largura - espessura_parede
    y_min, y_max = espessura_parede, comprimento - espessura_parede

    zonas_proibidas_x = []
    zonas_proibidas_y = []

    for p in paredes_portas:
        sentido = random.choice(["inicio", "fim"])
        if p in ["inferior", "superior"]:
            y_p = y_max if p == "superior" else y_min
            x_p = (
                margem_canto
                if sentido == "inicio"
                else largura - margem_canto - largura_porta
            )
            if sentido == "inicio":
                zonas_proibidas_x.append((0, x_p + largura_porta + 100))
                zonas_proibidas_y.append(
                    (0, espessura_parede + largura_porta + 100)
                    if p == "inferior"
                    else (comprimento - espessura_parede - largura_porta - 100, comprimento)
                )
            else:
                zonas_proibidas_x.append((x_p - 100, largura))
                zonas_proibidas_y.append(
                    (0, espessura_parede + largura_porta + 100)
                    if p == "inferior"
                    else (comprimento - espessura_parede - largura_porta - 100, comprimento)
                )

        else:
            x_p = x_max if p == "direita" else x_min
            y_p = (
                margem_canto
                if sentido == "inicio"
                else comprimento - margem_canto - largura_porta
            )
            if sentido == "inicio":
                zonas_proibidas_y.append((0, y_p + largura_porta + 100))
                zonas_proibidas_x.append(
                    (0, espessura_parede + largura_porta + 100)
                    if p == "esquerda"
                    else (largura - espessura_parede - largura_porta - 100, largura)
                )
            else:
                zonas_proibidas_y.append((y_p - 100, comprimento))
                zonas_proibidas_x.append(
                    (0, espessura_parede + largura_porta + 100)
                    if p == "esquerda"
                    else (largura - espessura_parede - largura_porta - 100, largura)
                )

        portas_info.append(
            {
                "parede": p,
                "x": x_p,
                "y": y_p,
                "largura": largura_porta,
                "sentido": sentido,
            }
        )

    paredes_com_porta = [pt["parede"] for pt in portas_info]

    # 3. TUE
    tem_tue = True if comodo == "Banheiro" else random.choice([True, False])
    pot_tue = "5500W (Chuveiro)" if comodo == "Banheiro" else "2000W (Ar Cond.)"
    alt_tue_str = "2000 mm (Alta)"

    paredes_sem_porta = [
        p for p in paredes_todas if p not in paredes_com_porta
    ]
    parede_tue = (
        random.choice(paredes_sem_porta)
        if paredes_sem_porta
        else random.choice(paredes_todas)
    )

    # 4. Janelas
    janelas_info = []
    comp_janela = 1200 if comodo != "Banheiro" else 800

    if comodo == "Banheiro":
        adjacentes = {
            "inferior": ["esquerda", "direita"],
            "superior": ["esquerda", "direita"],
            "esquerda": ["inferior", "superior"],
            "direita": ["inferior", "superior"],
        }
        cand_janela = [
            p
            for p in adjacentes[parede_tue]
            if p not in paredes_com_porta
        ]
        p_janela = cand_janela[0] if cand_janela else paredes_sem_porta[0]
        paredes_janelas = [p_janela]
    elif comodo == "Cozinha":
        if random.random() < 0.5:
            cand = [
                p
                for p in paredes_todas
                if p != parede_tue and p not in paredes_com_porta
            ]
            paredes_janelas = [random.choice(cand)] if cand else []
        else:
            paredes_janelas = []
    else:  # Sala/Quarto
        qtd_janelas = random.choice([0, 1, 2])
        paredes_janelas = random.sample(
            paredes_todas, min(qtd_janelas, len(paredes_todas))
        )

    for pj in paredes_janelas:
        if pj in ["inferior", "superior"]:
            y_j = comprimento if pj == "superior" else 0
            x_j = (largura - comp_janela) / 2
        else:
            x_j = largura if pj == "direita" else 0
            y_j = (comprimento - comp_janela) / 2

        janelas_info.append(
            {"parede": pj, "x": x_j, "y": y_j, "largura": comp_janela}
        )

    # 5. Entrada de Energia
    paredes_com_janela = [jn["parede"] for jn in janelas_info]
    paredes_livres = [
        p
        for p in paredes_todas
        if p not in paredes_com_porta and p not in paredes_com_janela
    ]

    if paredes_livres:
        p_entr = random.choice(paredes_livres)
    else:
        cand_p = [p for p in paredes_todas if p not in paredes_com_porta]
        p_entr = random.choice(cand_p) if cand_p else "superior"

    def calcular_pos_entrada(parede_e):
        janelas_na_parede = [j for j in janelas_info if j["parede"] == parede_e]

        if parede_e in ["superior", "inferior"]:
            x_cand = largura / 2
            y_cand = comprimento if parede_e == "superior" else 0
            for jn in janelas_na_parede:
                if (jn["x"] - 100) <= x_cand <= (jn["x"] + jn["largura"] + 100):
                    if jn["x"] > largura / 2:
                        x_cand = jn["x"] / 2
                    else:
                        x_cand = (jn["x"] + jn["largura"] + largura) / 2
            return x_cand, y_cand
        else:
            x_cand = largura if parede_e == "direita" else 0
            y_cand = comprimento / 2
            for jn in janelas_na_parede:
                if (jn["y"] - 100) <= y_cand <= (jn["y"] + jn["largura"] + 100):
                    if jn["y"] > comprimento / 2:
                        y_cand = jn["y"] / 2
                    else:
                        y_cand = (jn["y"] + jn["largura"] + comprimento) / 2
            return x_cand, y_cand

    x_e, y_e = calcular_pos_entrada(p_entr)
    entrada_info = {"x": x_e, "y": y_e, "parede": p_entr}

    # 6. Slots de Elétrica (TUGs e Interruptores)
    def pos_valida(x_c, y_c, parede_c):
        if parede_c in paredes_com_porta:
            return False

        if parede_c == p_entr and math.isclose(x_c, x_e, abs_tol=300) and math.isclose(y_c, y_e, abs_tol=300):
            return False

        for zx in zonas_proibidas_x:
            if zx[0] <= x_c <= zx[1] and parede_c in ["inferior", "superior"]:
                return False
        for zy in zonas_proibidas_y:
            if zy[0] <= y_c <= zy[1] and parede_c in ["esquerda", "direita"]:
                return False

        for jn in janelas_info:
            if jn["parede"] == parede_c:
                if parede_c in ["inferior", "superior"] and (
                    jn["x"] - 150 <= x_c <= jn["x"] + jn["largura"] + 150
                ):
                    return False
                if parede_c in ["esquerda", "direita"] and (
                    jn["y"] - 150 <= y_c <= jn["y"] + jn["largura"] + 150
                ):
                    return False
        return True

    slots_parede = []
    for pct in [0.2, 0.35, 0.5, 0.65, 0.8]:
        if pos_valida(round(largura * pct), y_max, "superior"):
            slots_parede.append((round(largura * pct), y_max, "superior"))
        if pos_valida(round(largura * pct), y_min, "inferior"):
            slots_parede.append((round(largura * pct), y_min, "inferior"))
        if pos_valida(x_min, round(comprimento * pct), "esquerda"):
            slots_parede.append((x_min, round(comprimento * pct), "esquerda"))
        if pos_valida(x_max, round(comprimento * pct), "direita"):
            slots_parede.append((x_max, round(comprimento * pct), "direita"))

    random.shuffle(slots_parede)

    interruptores_info = []
    desc_sw = []
    for letra, tipo, _ in esquema_comandos:
        if tipo == "simples" and slots_parede:
            x_s, y_s, p_s = slots_parede.pop()
            interruptores_info.append(
                {"x": x_s, "y": y_s, "parede": p_s, "letra": letra, "tipo": "simples"}
            )
            desc_sw.append(f"Simples '{letra}'")
        elif tipo == "paralelo" and len(slots_parede) >= 2:
            x_s1, y_s1, p_s1 = slots_parede.pop()
            x_s2, y_s2, p_s2 = slots_parede.pop()
            interruptores_info.append(
                {
                    "x": x_s1,
                    "y": y_s1,
                    "parede": p_s1,
                    "letra": letra,
                    "tipo": "paralelo",
                }
            )
            interruptores_info.append(
                {
                    "x": x_s2,
                    "y": y_s2,
                    "parede": p_s2,
                    "letra": letra,
                    "tipo": "paralelo",
                }
            )
            desc_sw.append(f"Paralelo '{letra}'")

    # Posicionar TUE
    tue_info = None
    if tem_tue:
        slots_tue_validos = [s for s in slots_parede if s[2] == parede_tue]
        if slots_tue_validos:
            s_tue = slots_tue_validos[0]
            slots_parede.remove(s_tue)
            x_tue, y_tue, p_tue = s_tue
            tue_info = {"x": x_tue, "y": y_tue, "parede": p_tue, "legenda": "TUE -3-"}
        elif slots_parede:
            x_tue, y_tue, p_tue = slots_parede.pop()
            tue_info = {"x": x_tue, "y": y_tue, "parede": p_tue, "legenda": "TUE -3-"}

    # Posicionar TUGs
    num_tugs = calcular_minimo_tugs(comodo, perimetro, largura)
    tugs_info = []
    while len(tugs_info) < num_tugs and slots_parede:
        x_t, y_t, p_t = slots_parede.pop(0)
        tugs_info.append(
            {
                "x": x_t,
                "y": y_t,
                "parede": p_t,
                "legenda": "10A -2-",
                "alt_tipo": random.choice([1, 2, 3]),
            }
        )

    estado = {
        "comodo": comodo,
        "largura": largura,
        "comprimento": comprimento,
        "pe_direito": pe_direito,
        "espessura_parede": espessura_parede,
        "perimetro": perimetro,
        "area": area,
        "num_lampadas": num_pontos_luz,
        "coords_lampadas": coords_lampadas,
        "lista_lampadas_letras": lista_lampadas_letras,
        "portas_info": portas_info,
        "janelas_info": janelas_info,
        "interruptores_info": interruptores_info,
        "tue_info": tue_info,
        "tugs_info": tugs_info,
        "entrada_info": entrada_info,
        "tem_tue": tem_tue,
        "pot_tue": pot_tue,
        "alt_tue_str": alt_tue_str,
        "desc_sw": desc_sw,
    }
    return estado


def desenhar_planta_completa(ax, txt_info, estado):
    """Desenha no axes fornecido a planta baseada no objeto de estado predefinido."""
    ax.clear()

    largura = estado["largura"]
    comprimento = estado["comprimento"]
    espessura_parede = estado["espessura_parede"]
    comodo = estado["comodo"]
    area = estado["area"]
    perimetro = estado["perimetro"]
    pe_direito = estado["pe_direito"]

    ax.set_aspect("equal")
    ax.axis("off")

    # Retângulos das Paredes
    rect_ext = plt.Rectangle(
        (0, 0), largura, comprimento, fill=None, edgecolor="black", lw=2.5
    )
    rect_int = plt.Rectangle(
        (espessura_parede, espessura_parede),
        largura - 2 * espessura_parede,
        comprimento - 2 * espessura_parede,
        fill=None,
        edgecolor="black",
        lw=1.2,
    )
    ax.add_patch(rect_ext)
    ax.add_patch(rect_int)

    def add_cota(x1, y1, x2, y2, text, text_offset=(0, 0), rotation=0):
        ax.annotate(
            "",
            xy=(x1, y1),
            xytext=(x2, y2),
            arrowprops=dict(
                arrowstyle="<->", color="black", lw=0.8, mutation_scale=8
            ),
        )
        mx, my = (x1 + x2) / 2 + text_offset[0], (y1 + y2) / 2 + text_offset[1]
        ax.text(
            mx,
            my,
            text,
            fontsize=7,
            fontweight="bold",
            ha="center",
            va="center",
            rotation=rotation,
        )

    # Desenho da Iluminação
    for idx, (x_l, y_l) in enumerate(estado["coords_lampadas"]):
        letra_cmd = estado["lista_lampadas_letras"][idx]
        ax.add_patch(
            plt.Circle(
                (x_l, y_l),
                130,
                fill=True,
                facecolor="white",
                edgecolor="black",
                lw=1.2,
                zorder=3,
            )
        )
        ax.text(
            x_l - 170,
            y_l,
            "-1-",
            fontsize=8,
            fontweight="bold",
            ha="right",
            va="center",
        )
        ax.text(
            x_l + 150,
            y_l + 70,
            letra_cmd,
            fontsize=8,
            fontweight="bold",
            ha="left",
            va="bottom",
        )
        ax.text(
            x_l + 150,
            y_l - 70,
            "100W",
            fontsize=7,
            fontweight="bold",
            ha="left",
            va="top",
        )

    # Desenho das Portas e Janelas
    for pt in estado["portas_info"]:
        desenhar_porta(
            ax,
            pt["x"],
            pt["y"],
            pt["parede"],
            largura_p=pt["largura"],
            esp_parede=espessura_parede,
            sentido_canto=pt["sentido"],
        )

    for jn in estado["janelas_info"]:
        desenhar_janela(
            ax,
            jn["x"],
            jn["y"],
            jn["parede"],
            com_janela=jn["largura"],
            esp_parede=espessura_parede,
        )

    elementos_cotas = []

    # Desenhar Interruptores
    for sw in estado["interruptores_info"]:
        desenhar_interruptor(
            ax, sw["x"], sw["y"], sw["parede"], sw["letra"], tipo=sw["tipo"]
        )
        elementos_cotas.append({"x": sw["x"], "y": sw["y"], "parede": sw["parede"]})

    # Desenhar TUE
    if estado["tue_info"]:
        tue = estado["tue_info"]
        desenhar_tomada(
            ax, tue["x"], tue["y"], tue["parede"], legenda=tue["legenda"], eh_tue=True
        )
        elementos_cotas.append({"x": tue["x"], "y": tue["y"], "parede": tue["parede"]})

    # Desenhar TUGs
    for tug in estado["tugs_info"]:
        desenhar_tomada(
            ax,
            tug["x"],
            tug["y"],
            tug["parede"],
            legenda=tug["legenda"],
            eh_tue=False,
            alt_tipo=tug["alt_tipo"],
        )
        elementos_cotas.append({"x": tug["x"], "y": tug["y"], "parede": tug["parede"]})

    # Desenhar Entrada de Energia
    entr = estado["entrada_info"]
    p_entr = entr["parede"]
    x_e, y_e = entr["x"], entr["y"]
    tam_ponto = 100

    if p_entr == "superior":
        ax.add_patch(
            plt.Rectangle(
                (x_e - tam_ponto / 2, comprimento - espessura_parede),
                tam_ponto,
                espessura_parede,
                color="black",
                zorder=4,
            )
        )
    elif p_entr == "inferior":
        ax.add_patch(
            plt.Rectangle(
                (x_e - tam_ponto / 2, 0),
                tam_ponto,
                espessura_parede,
                color="black",
                zorder=4,
            )
        )
    elif p_entr == "esquerda":
        ax.add_patch(
            plt.Rectangle(
                (0, y_e - tam_ponto / 2),
                espessura_parede,
                tam_ponto,
                color="black",
                zorder=4,
            )
        )
    else:  # direita
        ax.add_patch(
            plt.Rectangle(
                (largura - espessura_parede, y_e - tam_ponto / 2),
                espessura_parede,
                tam_ponto,
                color="black",
                zorder=4,
            )
        )

    elementos_cotas.append({"x": x_e, "y": y_e, "parede": p_entr})

    # Cotagem
    cotas_por_parede = {
        "superior": [],
        "inferior": [],
        "esquerda": [],
        "direita": [],
    }
    for elem in elementos_cotas:
        cotas_por_parede[elem["parede"]].append(elem)

    offset_base, passo_nivel = 1000, 350

    # Superior
    items_sup = sorted(cotas_por_parede["superior"], key=lambda k: k["x"])
    for idx, item in enumerate(items_sup):
        dist_x = item["x"]
        y_cota = comprimento + offset_base + (idx * passo_nivel)
        ax.plot([0, 0], [comprimento, y_cota + 80], color="black", lw=0.4, zorder=1)
        ax.plot([dist_x, dist_x], [comprimento, y_cota + 80], color="black", lw=0.4, zorder=1)
        add_cota(0, y_cota, dist_x, y_cota, f"{dist_x:.0f} mm", text_offset=(0, 80))

    # Inferior
    items_inf = sorted(cotas_por_parede["inferior"], key=lambda k: k["x"])
    for idx, item in enumerate(items_inf):
        dist_x = item["x"]
        y_cota = -offset_base - (idx * passo_nivel)
        ax.plot([0, 0], [0, y_cota - 80], color="black", lw=0.4, zorder=1)
        ax.plot([dist_x, dist_x], [0, y_cota - 80], color="black", lw=0.4, zorder=1)
        add_cota(0, y_cota, dist_x, y_cota, f"{dist_x:.0f} mm", text_offset=(0, -80))

    # Esquerda
    items_esq = sorted(cotas_por_parede["esquerda"], key=lambda k: -k["y"])
    for idx, item in enumerate(items_esq):
        dist_y = comprimento - item["y"]
        x_cota = -offset_base - (idx * passo_nivel)
        ax.plot([0, x_cota - 80], [comprimento, comprimento], color="black", lw=0.4, zorder=1)
        ax.plot([0, x_cota - 80], [item["y"], item["y"]], color="black", lw=0.4, zorder=1)
        add_cota(
            x_cota,
            comprimento,
            x_cota,
            item["y"],
            f"{dist_y:.0f} mm",
            text_offset=(-110, 0),
            rotation=90,
        )

    # Direita
    items_dir = sorted(cotas_por_parede["direita"], key=lambda k: -k["y"])
    for idx, item in enumerate(items_dir):
        dist_y = comprimento - item["y"]
        x_cota = largura + offset_base + (idx * passo_nivel)
        ax.plot([largura, x_cota + 80], [comprimento, comprimento], color="black", lw=0.4, zorder=1)
        ax.plot([largura, x_cota + 80], [item["y"], item["y"]], color="black", lw=0.4, zorder=1)
        add_cota(
            x_cota,
            comprimento,
            x_cota,
            item["y"],
            f"{dist_y:.0f} mm",
            text_offset=(110, 0),
            rotation=90,
        )

    # Cotas Gerais
    ax.plot([0, 0], [comprimento, comprimento + 600], color="black", lw=0.5)
    ax.plot([largura, largura], [comprimento, comprimento + 600], color="black", lw=0.5)
    add_cota(
        0,
        comprimento + 500,
        largura,
        comprimento + 500,
        f"{largura} mm",
        text_offset=(0, 90),
    )

    ax.plot([-600, 0], [0, 0], color="black", lw=0.5)
    ax.plot([-600, 0], [comprimento, comprimento], color="black", lw=0.5)
    add_cota(
        -500,
        0,
        -500,
        comprimento,
        f"{comprimento} mm",
        text_offset=(-120, 0),
        rotation=90,
    )

    # Montar Texto Informativo
    info_texto = (
        f"DADOS CONSTRUTIVOS E ELÉTRICOS DO CÔMODO:\n"
        f"• Cômodo: {comodo} | Área: {area:.2f} m² | Perímetro: {perimetro/1000:.2f} m\n"
        f"• Espessura das Paredes: {espessura_parede} mm | Pé-Direito: {pe_direito} mm\n"
        f"• Esquadrias: {len(estado['portas_info'])} Porta(s) (800mm) | {len(estado['janelas_info'])} Janela(s)\n"
        f"• Iluminação (Circuito -1-): {estado['num_lampadas']} Ponto(s) de Luz | Comando(s): {', '.join(estado['desc_sw'])}\n"
        f"• TUG's (Circuito -2-): {len(estado['tugs_info'])} Tomada(s) Calculadas (NBR 5410) | Padrão 10A\n"
        f"• TUE's (Circuito -3-): "
        + (
            f"1 Ponto de {estado['pot_tue']} - Altura: {estado['alt_tue_str']}"
            if estado["tem_tue"]
            else "Não possui TUE"
        )
    )

    if txt_info is not None:
        txt_info.config(state="normal")
        txt_info.delete("1.0", tk.END)
        txt_info.insert(tk.END, info_texto)
        txt_info.config(state="disabled")

    lim_x_neg = -offset_base - (len(items_esq) * passo_nivel) - 600
    lim_x_pos = largura + offset_base + (len(items_dir) * passo_nivel) + 600
    lim_y_neg = -offset_base - (len(items_inf) * passo_nivel) - 600
    lim_y_pos = comprimento + offset_base + (len(items_sup) * passo_nivel) + 600

    ax.set_xlim(lim_x_neg, lim_x_pos)
    ax.set_ylim(lim_y_neg, lim_y_pos)

    return info_texto


# --- INTERFACE E EXPORTAÇÃO PDF ---


class AppEletrica:

    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Atividades NBR 5410 / NBR 5444")
        self.root.geometry("1020x920")

        self.estado_atual = None

        frame_topo = ttk.Frame(root, padding=10)
        frame_topo.pack(side=tk.TOP, fill=tk.X)

        lbl_comodo = ttk.Label(
            frame_topo, text="Selecione o Cômodo:", font=("Arial", 10, "bold")
        )
        lbl_comodo.pack(side=tk.LEFT, padx=5)

        self.combo_comodo = ttk.Combobox(
            frame_topo,
            values=["Quarto", "Sala", "Cozinha", "Banheiro"],
            state="readonly",
        )
        self.combo_comodo.current(0)
        self.combo_comodo.pack(side=tk.LEFT, padx=5)

        btn_gerar = ttk.Button(
            frame_topo, text="Gerar Imagem", command=self.gerar_planta
        )
        btn_gerar.pack(side=tk.LEFT, padx=10)

        btn_exportar = ttk.Button(
            frame_topo, text="Exportar em PDF", command=self.exportar_pdf
        )
        btn_exportar.pack(side=tk.LEFT, padx=10)

        self.fig, self.ax = plt.subplots(figsize=(8.5, 5.5), dpi=100)
        self.ax.axis("off")

        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        frame_bottom = ttk.Frame(root, padding=5)
        frame_bottom.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)

        self.txt_info = tk.Text(
            frame_bottom,
            height=7,
            font=("Consolas", 10),
            bg="#f8f9fa",
            fg="#212529",
            wrap=tk.WORD,
            relief="sunken",
            bd=1,
        )
        self.txt_info.insert(
            tk.END,
            "Clique em 'Gerar Imagem' para criar a planta do exercício com cotagem completa.",
        )
        self.txt_info.config(state="disabled")
        self.txt_info.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(
            frame_bottom, orient="vertical", command=self.txt_info.yview
        )
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.txt_info.config(yscrollcommand=scrollbar.set)

    def gerar_planta(self):
        comodo_selecionado = self.combo_comodo.get()
        self.estado_atual = gerar_dados_planta(comodo=comodo_selecionado)
        desenhar_planta_completa(self.ax, self.txt_info, self.estado_atual)
        self.canvas.draw()

    def exportar_pdf(self):
        if not self.estado_atual:
            messagebox.showwarning(
                "Atenção", "Gere uma imagem primeiro antes de exportar o PDF."
            )
            return

        caminho_arquivo = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("Arquivos PDF", "*.pdf")],
            title="Salvar Exercício em PDF",
        )

        if not caminho_arquivo:
            return

        try:
            fig_pdf = plt.figure(figsize=(8.27, 11.69))

            rect_folha = plt.Rectangle(
                (0.02, 0.02),
                0.96,
                0.96,
                fill=False,
                edgecolor="black",
                lw=2,
                transform=fig_pdf.transFigure,
            )
            fig_pdf.patches.append(rect_folha)

            ax_r1 = fig_pdf.add_axes([0.04, 0.90, 0.92, 0.07])
            ax_r1.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color="black", lw=1.5)
            ax_r1.axis("off")

            ax_r1.text(
                0.5,
                0.70,
                "Elétrica Predial - Adequação para Cômodo",
                fontsize=13,
                fontweight="bold",
                ha="center",
                va="center",
            )
            ax_r1.text(
                0.03,
                0.25,
                "Nome: ____________________________________________________",
                fontsize=10,
                ha="left",
                va="center",
            )
            ax_r1.text(
                0.97,
                0.25,
                "Data: __/__/____",
                fontsize=10,
                ha="right",
                va="center",
            )

            ax_r2 = fig_pdf.add_axes([0.04, 0.28, 0.92, 0.60])
            rect_r2 = plt.Rectangle(
                (0.04, 0.28),
                0.92,
                0.60,
                fill=False,
                edgecolor="black",
                lw=1.5,
                transform=fig_pdf.transFigure,
            )
            fig_pdf.patches.append(rect_r2)

            info_gerada = desenhar_planta_completa(
                ax_r2, None, estado=self.estado_atual
            )

            ax_r3 = fig_pdf.add_axes([0.04, 0.04, 0.92, 0.22])
            ax_r3.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color="black", lw=1.5)
            ax_r3.axis("off")

            ax_r3.text(
                0.02,
                0.93,
                info_gerada,
                fontsize=8,
                fontfamily="monospace",
                va="top",
                ha="left",
            )
            ax_r3.plot([0.01, 0.99], [0.42, 0.42], color="gray", lw=0.8, ls="--")

            q1 = "1) Realize a criação, de acordo com as normas técnicas estudadas, do(s) caminho(s) dos eletrodutos de cada circuito presente."
            q2 = "2) Calcule quantos metros de cabo de fase, neutro, terra e retorno e suas respectivas bitolas para cada circuito dimensionado."

            enunciado_texto = (
                f"{textwrap.fill(q1, width=80)}\n\n{textwrap.fill(q2, width=80)}"
            )
            ax_r3.text(
                0.02,
                0.36,
                enunciado_texto,
                fontsize=8,
                fontweight="bold",
                va="top",
                ha="left",
            )

            with PdfPages(caminho_arquivo) as pdf:
                pdf.savefig(fig_pdf)

            plt.close(fig_pdf)
            messagebox.showinfo(
                "Sucesso", f"PDF gerado com sucesso em:\n{caminho_arquivo}"
            )
        except Exception as e:
            messagebox.showerror(
                "Erro", f"Não foi possível gerar o PDF:\n{str(e)}"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = AppEletrica(root)
    root.mainloop()
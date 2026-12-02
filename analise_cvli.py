"""
Análise Exploratória de Crimes Violentos Letais Intencionais (CVLI) no Ceará
Dados: SSPDS/CE — Indicadores Detalhados de CVLI (2009–2025)

Uso:
    python analise_cvli.py                                  # usa dados/CVLI_2009a2025.xlsx
    python analise_cvli.py --arquivo caminho/planilha.xlsx  # outra planilha
    python analise_cvli.py --mostrar                        # também abre os gráficos na tela
"""

import argparse
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Pasta onde este script está: assim ele acha "dados/" e "graficos/"
# mesmo quando é executado a partir de outra pasta (ex.: botão ▶ do VS Code)
PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
PLANILHA_PADRAO = os.path.join(PASTA_PROJETO, "dados", "CVLI_2009a2025.xlsx")
SAIDA_PADRAO = os.path.join(PASTA_PROJETO, "graficos")

FONTE = "Fonte: SSPDS/CE — Dados Estatísticos de CVLI (2009–2025)."
COLUNAS_NECESSARIAS = ["Município", "Data", "Meio Empregado", "Gênero"]


def configurar_estilo():
    sns.set_theme(style="whitegrid")
    plt.rcParams["font.family"] = "sans-serif"
    # Arial no Windows/Mac; DejaVu Sans como alternativa no Linux
    plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]


def carregar_dados(caminho_excel):
    if not os.path.exists(caminho_excel):
        sys.exit(
            f"Planilha não encontrada: {caminho_excel}\n"
            "Confira se o arquivo CVLI_2009a2025.xlsx está dentro da pasta dados/ do projeto."
        )

    df = pd.read_excel(caminho_excel)
    df.columns = df.columns.str.strip()

    faltando = [c for c in COLUNAS_NECESSARIAS if c not in df.columns]
    if faltando:
        sys.exit(
            f"A planilha não tem as colunas: {faltando}\n"
            f"Colunas encontradas: {list(df.columns)}"
        )

    df["Data"] = pd.to_datetime(df["Data"], dayfirst=True, errors="coerce")
    df["Ano"] = df["Data"].dt.year
    return df


def finalizar_grafico(nome_arquivo, pasta_saida, mostrar, y_fonte=-0.05):
    plt.figtext(0.01, y_fonte, FONTE, fontsize=8, fontstyle="italic", color="#555555")
    plt.tight_layout()
    caminho = os.path.join(pasta_saida, nome_arquivo)
    plt.savefig(caminho, dpi=300, bbox_inches="tight")
    print(f"  ✔ {os.path.relpath(caminho, PASTA_PROJETO)}")
    if mostrar:
        plt.show()
    plt.close()


def anotar_barras(ax, total_geral=None):
    """Escreve o valor (e, opcionalmente, a %) ao lado de cada barra horizontal."""
    for p in ax.patches:
        largura = p.get_width()
        texto = f"{int(largura):,}"
        if total_geral:
            texto += f" ({largura / total_geral * 100:.1f}%)"
        ax.annotate(
            texto,
            (largura, p.get_y() + p.get_height() / 2.0),
            ha="left", va="center", xytext=(6, 0),
            textcoords="offset points", fontsize=9, fontweight="bold",
        )


# ---------------------------------------------------------------------------
# GRÁFICO 1: Evolução temporal por ano
# ---------------------------------------------------------------------------
def grafico_evolucao_anual(df, pasta_saida, mostrar):
    plt.figure(figsize=(9, 4.5))
    df_ano = df.dropna(subset=["Ano"]).groupby("Ano").size().reset_index(name="Total")
    df_ano["Ano"] = df_ano["Ano"].astype(int)

    ax = sns.lineplot(data=df_ano, x="Ano", y="Total", marker="o",
                      color="#8b0000", linewidth=2.5, markersize=8)
    for _, row in df_ano.iterrows():
        ax.annotate(f"{row['Total']:,}", (row["Ano"], row["Total"]),
                    textcoords="offset points", xytext=(0, 8),
                    ha="center", fontsize=9, fontweight="bold")

    plt.title("Gráfico 1 — Evolução Anual das Ocorrências de CVLI no Ceará",
              fontsize=12, fontweight="bold", pad=15)
    plt.xlabel("Ano", fontsize=10, fontweight="bold")
    plt.ylabel("Quantidade de Casos", fontsize=10, fontweight="bold")
    plt.xticks(df_ano["Ano"])
    plt.ylim(0, df_ano["Total"].max() * 1.15)
    finalizar_grafico("grafico1_evolucao_anual.png", pasta_saida, mostrar)
    return df_ano


# ---------------------------------------------------------------------------
# GRÁFICO 2: Top 10 municípios com maior incidência
# ---------------------------------------------------------------------------
def grafico_top_municipios(df, pasta_saida, mostrar):
    plt.figure(figsize=(9, 4.5))
    df_muni = df["Município"].value_counts().head(10).reset_index()
    df_muni.columns = ["Município", "Total"]

    ax = sns.barplot(data=df_muni, x="Total", y="Município", hue="Município",
                     palette="Reds_r", legend=False)
    anotar_barras(ax)

    plt.title("Gráfico 2 — Distribuição de CVLI por Município (Top 10)",
              fontsize=12, fontweight="bold", pad=15)
    plt.xlabel("Quantidade de Casos", fontsize=10, fontweight="bold")
    plt.ylabel("Município", fontsize=10, fontweight="bold")
    plt.xlim(0, df_muni["Total"].max() * 1.15)
    finalizar_grafico("grafico2_top_municipios.png", pasta_saida, mostrar)
    return df_muni


# ---------------------------------------------------------------------------
# GRÁFICO 3: Meio empregado na ocorrência
# ---------------------------------------------------------------------------
def grafico_meio_empregado(df, pasta_saida, mostrar):
    plt.figure(figsize=(8, 4))
    df_meio = df["Meio Empregado"].value_counts().reset_index()
    df_meio.columns = ["Meio Empregado", "Total"]

    ax = sns.barplot(data=df_meio, x="Total", y="Meio Empregado", hue="Meio Empregado",
                     palette="Blues_r", legend=False)
    anotar_barras(ax, total_geral=len(df))

    plt.title("Gráfico 3 — Distribuição das Ocorrências por Meio Empregado",
              fontsize=12, fontweight="bold", pad=15)
    plt.xlabel("Quantidade de Casos", fontsize=10, fontweight="bold")
    plt.ylabel("Meio Empregado", fontsize=10, fontweight="bold")
    plt.xlim(0, df_meio["Total"].max() * 1.2)
    finalizar_grafico("grafico3_meio_empregado.png", pasta_saida, mostrar)
    return df_meio


# ---------------------------------------------------------------------------
# GRÁFICO 4: Perfil das vítimas por gênero
# ---------------------------------------------------------------------------
def grafico_genero(df, pasta_saida, mostrar):
    plt.figure(figsize=(6, 3.8))
    df_gen = df["Gênero"].value_counts().reset_index()
    df_gen.columns = ["Gênero", "Total"]

    cores = ["#2b5c8f", "#d9534f", "#9e9e9e", "#bdbdbd"]
    # Categorias muito pequenas (< 1%) ficam sem rótulo para não sobrepor o texto
    total = df_gen["Total"].sum()
    rotulos = [g if t / total >= 0.01 else "" for g, t in zip(df_gen["Gênero"], df_gen["Total"])]
    plt.pie(df_gen["Total"], labels=rotulos,
            autopct=lambda pct: f"{pct:.1f}%" if pct >= 1 else "",
            startangle=140, colors=cores[: len(df_gen)],
            textprops={"fontsize": 10, "weight": "bold"})

    plt.title("Gráfico 4 — Perfil das Vítimas por Gênero",
              fontsize=12, fontweight="bold", pad=15)
    finalizar_grafico("grafico4_genero.png", pasta_saida, mostrar, y_fonte=-0.02)
    return df_gen


def main():
    parser = argparse.ArgumentParser(description="Análise exploratória de CVLI no Ceará (SSPDS/CE).")
    parser.add_argument("--arquivo", default=PLANILHA_PADRAO,
                        help="caminho da planilha Excel (padrão: dados/CVLI_2009a2025.xlsx)")
    parser.add_argument("--saida", default=SAIDA_PADRAO,
                        help="pasta onde os gráficos serão salvos (padrão: graficos)")
    parser.add_argument("--mostrar", action="store_true",
                        help="abre cada gráfico na tela, além de salvar")
    args = parser.parse_args()

    configurar_estilo()
    os.makedirs(args.saida, exist_ok=True)

    print(f"Lendo {os.path.relpath(args.arquivo, PASTA_PROJETO)} ...")
    df = carregar_dados(args.arquivo)
    print(f"  {len(df):,} registros carregados.\n")

    print("Gerando gráficos:")
    grafico_evolucao_anual(df, args.saida, args.mostrar)
    grafico_top_municipios(df, args.saida, args.mostrar)
    meio = grafico_meio_empregado(df, args.saida, args.mostrar)
    gen = grafico_genero(df, args.saida, args.mostrar)

    print("\nResumo:")
    print(f"  Total de ocorrências: {len(df):,}")
    print(f"  Meio mais frequente:  {meio.iloc[0, 0]} "
          f"({meio.iloc[0, 1] / len(df) * 100:.1f}%)")
    print(f"  Gênero predominante:  {gen.iloc[0, 0]} "
          f"({gen.iloc[0, 1] / gen['Total'].sum() * 100:.1f}%)")


if __name__ == "__main__":
    main()
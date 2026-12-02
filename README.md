# 📊 Análise Exploratória de CVLI no Ceará (2009–2025)

Análise estatística descritiva dos **Crimes Violentos Letais Intencionais (CVLI)** no estado do Ceará, feita em **Python** a partir da planilha Excel de microdados abertos da **SSPDS/CE** (Secretaria da Segurança Pública e Defesa Social).

> Trabalho acadêmico da disciplina **Métodos Quantitativos para Ciências da Computação**.

---

## 📌 Sobre o projeto

Os indicadores de CVLI reúnem as ocorrências de **homicídio doloso, feminicídio, lesão corporal seguida de morte e roubo seguido de morte (latrocínio)**. A análise desses dados é base para formular e avaliar políticas públicas de segurança.

### 💡 Por que usar Python?

A planilha da SSPDS/CE tem quase **60 mil linhas**. Analisar esse volume direto no Excel dá muito trabalho: é preciso montar filtros, tabelas dinâmicas e gráficos um por um, e refazer tudo sempre que os dados mudam.

Este projeto foi criado para **facilitar a análise da planilha do Excel**. Com um único comando, o script em Python:

- **lê a planilha inteira automaticamente**, sem precisar abrir o Excel;
- **faz as contagens e os percentuais** por ano, município, meio empregado e gênero;
- **gera os gráficos prontos**, já formatados e salvos como imagem;
- **pode ser repetido a qualquer momento**: se sair uma planilha atualizada, é só substituir o arquivo e rodar de novo.

Assim, um trabalho que levaria horas de cliques no Excel é feito em poucos segundos, sempre do mesmo jeito e sem erros manuais.

### O que o script faz

O script lê a planilha, trata as datas e gera quatro gráficos:

| Gráfico | O que mostra |
|---|---|
| **1 — Evolução anual** | Total de ocorrências de CVLI por ano (série histórica) |
| **2 — Top 10 municípios** | Os 10 municípios com mais registros |
| **3 — Meio empregado** | Instrumento usado no crime (arma de fogo, arma branca etc.), com percentuais |
| **4 — Gênero das vítimas** | Distribuição das vítimas por gênero |

### Principais conclusões

Foram analisados **59.340 registros** de CVLI entre 2009 e 2025.

- **Geografia:** alta concentração nos grandes centros urbanos. Só **Fortaleza** responde por cerca de **36%** dos casos, seguida de Caucaia e Maracanaú, todas na Região Metropolitana.
- **Instrumento:** predominância absoluta das **armas de fogo**, presentes em **83,5%** das ocorrências.
- **Vítimas:** **92,3%** são do sexo masculino.

---

## 📈 Resultados

![Gráfico 1 — Evolução anual](graficos/grafico1_evolucao_anual.png)
![Gráfico 2 — Top 10 municípios](graficos/grafico2_top_municipios.png)
![Gráfico 3 — Meio empregado](graficos/grafico3_meio_empregado.png)
![Gráfico 4 — Gênero das vítimas](graficos/grafico4_genero.png)

---

## 📁 Estrutura do repositório

```
analise-cvli-ceara/
├── analise_cvli.py            # script principal da análise
├── requirements.txt           # bibliotecas necessárias
├── dados/
│   ├── CVLI_2009a2025.xlsx    # planilha com os dados (já incluída)
│   └── LEIA-ME.md             # origem e descrição da planilha
└── graficos/                  # gráficos gerados pelo script
```

---

## 📗 A planilha do Excel

A planilha **já vem incluída no repositório**, em [`dados/CVLI_2009a2025.xlsx`](dados/CVLI_2009a2025.xlsx). É só clonar ou baixar o projeto e rodar.

### Origem dos dados

Os dados são públicos e foram obtidos no portal de estatísticas da **Secretaria da Segurança Pública e Defesa Social do Estado do Ceará (SSPDS/CE)**:

- **Fonte:** SSPDS/CE — *Indicadores Detalhados – CVLI (2009 a 2025)*
- **Link original:** https://www.ce.gov.br/sspds/estatisticas/dados-detalhados/
- **Acesso:** setembro de 2026

O arquivo foi mantido como publicado pela SSPDS/CE, só com o nome alterado.

### Conteúdo

A planilha tem três abas. O script usa a primeira, **CVLI**, com 59.340 registros.

| Aba | Registros | Usada na análise? |
|---|---|---|
| **CVLI** | 59.340 | ✅ Sim |
| Intervenção Policial | 1.765 | Não |
| Unidade Prisional | 231 | Não |

### Colunas da aba CVLI

| Coluna | Variável | Tipo | Descrição |
|---|---|---|---|
| A | **Município** | Qualitativa nominal | Município cearense onde o fato foi registrado |
| B | AIS | Qualitativa nominal | Área Integrada de Segurança Pública |
| C | Natureza | Qualitativa nominal | Tipo penal (Homicídio Doloso, Latrocínio etc.) |
| D | **Data** | Quantitativa | Data do fato |
| E | Hora | Quantitativa | Hora do fato |
| F | Dia da Semana | Qualitativa ordinal | Dia da semana do fato |
| G | **Meio Empregado** | Qualitativa nominal | Instrumento usado (arma de fogo, arma branca etc.) |
| H | **Gênero** | Qualitativa nominal | Gênero da vítima |
| I | Idade da Vítima | Quantitativa | Idade da vítima |
| J | Escolaridade da Vítima | Qualitativa ordinal | Escolaridade da vítima |
| K | Raça da Vítima | Qualitativa nominal | Raça/cor da vítima |

As colunas em **negrito** são as usadas pelo script.

---

## ▶️ Como executar

### 1. Pré-requisitos
- [Python 3.9+](https://www.python.org/downloads/) (na instalação, marque **"Add python.exe to PATH"**)

### 2. Baixar o projeto
Clique no botão verde **Code → Download ZIP** e descompacte. Ou, pelo terminal:
```bash
git clone https://github.com/pedropompeu01/analise-cvli-ceara.git
cd analise-cvli-ceara
```

### 3. Instalar as bibliotecas
```bash
python -m pip install -r requirements.txt
```

### 4. Rodar a análise
```bash
python analise_cvli.py
```

Os gráficos são salvos em PNG (300 dpi) na pasta `graficos/`, e um resumo aparece no terminal:
```
Lendo dados/CVLI_2009a2025.xlsx ...
  59,340 registros carregados.
...
Resumo:
  Total de ocorrências: 59,340
  Meio mais frequente:  Arma de fogo (83.5%)
  Gênero predominante:  Masculino (92.3%)
```

**Opções:**
```bash
python analise_cvli.py --arquivo outra_pasta/minha_planilha.xlsx   # usar outra planilha
python analise_cvli.py --saida resultados                           # salvar gráficos em outra pasta
python analise_cvli.py --mostrar                                    # abrir os gráficos na tela também
```

---

## 🛠️ Tecnologias

- **pandas**: leitura e manipulação da planilha
- **openpyxl**: leitura de arquivos `.xlsx` pelo pandas
- **matplotlib** e **seaborn**: geração dos gráficos

---

## 📚 Referências

- CEARÁ. Secretaria da Segurança Pública e Defesa Social (SSPDS). *Indicadores Detalhados – CVLI (2009 a 2025)*. Disponível em: <https://www.ce.gov.br/sspds/estatisticas/dados-detalhados/>. Acesso em: set. 2026.
- MCKINNEY, Wes. *Python para Análise de Dados: Tratamento de Dados com Pandas, NumPy e IPython*. São Paulo: Novatec, 2018.
- WILKE, Claus O. *Fundamentals of Data Visualization*. Sebastopol: O'Reilly Media, 2019.
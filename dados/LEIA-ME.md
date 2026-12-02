# Pasta de dados

A planilha **`CVLI_2009a2025.xlsx`** já está incluída aqui. Não é preciso baixar nada para rodar o projeto.

## Origem dos dados

Os dados são públicos e foram obtidos no portal de estatísticas da **Secretaria da Segurança Pública e Defesa Social do Estado do Ceará (SSPDS/CE)**:

- Página: *Indicadores Detalhados – CVLI (2009 a 2025)*
- Link: https://www.ce.gov.br/sspds/estatisticas/dados-detalhados/
- Acesso: setembro de 2026

O arquivo foi mantido como publicado pela SSPDS/CE, só com o nome alterado.

## Conteúdo da planilha

| Aba | Registros | Usada na análise? |
|---|---|---|
| **CVLI** | 59.340 | ✅ Sim (é a aba lida pelo script) |
| Intervenção Policial | 1.765 | Não |
| Unidade Prisional | 231 | Não |

Colunas da aba **CVLI**: `Município`, `AIS`, `Natureza`, `Data`, `Hora`, `Dia da Semana`, `Meio Empregado`, `Gênero`, `Idade da Vítima`, `Escolaridade da Vítima`, `Raça da Vítima`.

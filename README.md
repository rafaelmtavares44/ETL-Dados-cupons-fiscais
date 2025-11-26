# Dashboard de Análise de Vendas de Cosméticos

Este projeto consiste em um sistema de Business Intelligence para análise de dados de vendas de uma loja de cosméticos. A solução completa envolve desde a extração e processamento de dados de notas fiscais até a criação de um dashboard interativo para visualização dos indicadores de performance.

## 🚀 Equipe

*   Bruno Matheus
*   Jorge Vinícius
*   José Pazian
*   Rafael Machado Tavares

## 📋 Descrição do Projeto

O fluxo de trabalho do projeto é dividido em duas partes principais:

1.  **Processamento de Dados (`BUSINES INTELIGENCE.ipynb`):**
    *   Um Jupyter Notebook é utilizado para realizar a leitura, limpeza e enriquecimento dos dados brutos contidos nos arquivos `DATA_NOTAS.csv` e `DATA_ITENS.csv`.
    *   Durante o processamento, é utilizada a API do **Google Gemini** para categorizar de forma inteligente os produtos vendidos, agregando uma camada de análise mais rica.
    *   Os dados processados são a base para a etapa de visualização.

2.  **Dashboard Interativo (`dashboard.py`):**
    *   Uma aplicação web desenvolvida com **Streamlit** que consome os dados tratados e apresenta as informações de forma visual e intuitiva.
    *   O painel permite que os usuários explorem os dados de vendas através de diversos filtros e gráficos dinâmicos.

## ✨ Funcionalidades do Dashboard

*   **Visão Geral com KPIs:** Apresenta os principais indicadores de performance (KPIs) como:
    *   Total de Vendas (R$)
    *   Número de Notas Fiscais
    *   Total de Itens Vendidos
    *   Ticket Médio
    *   Média de Itens por Nota
    *   Preço Médio por Item

*   **Análise de Vendas:**
    *   Gráficos de barras para vendas por categoria de produto.
    *   Gráfico de pizza (donut) para distribuição das formas de pagamento.

*   **Análise de Produtos:**
    *   Rankings dos produtos mais vendidos por quantidade e por receita gerada.

*   **Análise Temporal e Geográfica:**
    *   Gráficos de evolução de vendas ao longo do tempo (mensal).
    *   Análise de performance de vendas por dia da semana e por hora do dia.
    *   Visualização de vendas por estado.

*   **Visualização de Dados Brutos:** Seções expansíveis para inspecionar os DataFrames de notas e itens.

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python
*   **Análise de Dados:** Pandas
*   **Dashboard:** Streamlit
*   **Visualização de Dados:** Plotly Express
*   **Ambiente de Desenvolvimento:** Jupyter Notebook, VS Code
*   **Inteligência Artificial:** Google Gemini API

## ⚙️ Como Executar o Projeto

1.  **Clone o Repositório:**
    ```bash
    git clone <URL-do-seu-repositorio-github>
    cd <nome-do-repositorio>
    ```

2.  **Instale as Dependências:**
    Certifique-se de ter o Python instalado. Em seguida, instale as bibliotecas necessárias:
    ```bash
    pip install pandas streamlit plotly google-generativeai
    ```

3.  **(Opcional) Execute o Notebook de Processamento:**
    Se precisar reprocessar os dados ou adicionar novas informações, execute as células do notebook `BUSINES INTELIGENCE.ipynb`.

4.  **Execute o Dashboard:**
    No terminal, navegue até a pasta do projeto e execute o seguinte comando:
    ```bash
    streamlit run dashboard.py
    ```

5.  **Acesse o Dashboard:**
    Abra o seu navegador e acesse o endereço local fornecido pelo Streamlit (geralmente `http://localhost:8501`).

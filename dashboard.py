import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuração da página
st.set_page_config(layout="wide", page_title="Dashboard de Vendas")

# --- Funções de Carregamento e Limpeza ---
@st.cache_data
def load_data():
    try:
        df_notas = pd.read_csv('DATA_NOTAS.csv')
        df_itens = pd.read_csv('DATA_ITENS.csv')
    except FileNotFoundError:
        st.error("Arquivos 'DATA_NOTAS.csv' ou 'DATA_ITENS.csv' não encontrados. Certifique-se de que eles estão no mesmo diretório.")
        return None, None

    # Limpeza e preparação
    df_notas['data_hora'] = pd.to_datetime(df_notas['data_hora'], format='%d/%m/%Y %H:%M:%S', errors='coerce')
    df_notas['total_nota'] = pd.to_numeric(df_notas['total_nota'].astype(str).str.replace(',', '.'), errors='coerce')
    df_itens['valor_total_item'] = pd.to_numeric(df_itens['valor_total_item'].astype(str).str.replace(',', '.'), errors='coerce')
    df_itens['quantidade'] = pd.to_numeric(df_itens['quantidade'], errors='coerce')

    df_notas.dropna(subset=['data_hora', 'total_nota'], inplace=True)
    df_itens.dropna(subset=['valor_total_item', 'categoria', 'quantidade'], inplace=True)
    
    return df_notas, df_itens

df_notas, df_itens = load_data()

if df_notas is None or df_itens is None:
    st.stop()

# --- Título e KPIs Principais ---
st.title("📈 Dashboard de Análise de Vendas")
st.markdown("Visão geral dos indicadores de performance de vendas da loja de cosméticos.")

total_vendas = df_notas['total_nota'].sum()
total_notas = len(df_notas)
total_itens_vendidos = df_itens['quantidade'].sum()
ticket_medio = total_vendas / total_notas if total_notas > 0 else 0
itens_por_nota = total_itens_vendidos / total_notas if total_notas > 0 else 0
preco_medio_item = total_vendas / total_itens_vendidos if total_itens_vendidos > 0 else 0


st.markdown("---")

st.header("Visão Geral")
col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("Total de Vendas (R$)", f"{total_vendas:,.2f}")
col2.metric("Nº de Notas Fiscais", f"{total_notas}")
col3.metric("Itens Vendidos", f"{total_itens_vendidos:,.0f}")
col4.metric("Ticket Médio (R$)", f"{ticket_medio:,.2f}")
col5.metric("Itens por Nota", f"{itens_por_nota:,.2f}")
col6.metric("Preço Médio/Item (R$)", f"{preco_medio_item:,.2f}")


st.markdown("---")

# --- Análise de Vendas por Categoria e Pagamento ---
st.header("Categorias e Formas de Pagamento")
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Vendas por Categoria")
    vendas_categoria = df_itens.groupby('categoria')['valor_total_item'].sum().sort_values(ascending=False)
    fig_cat = px.bar(vendas_categoria, 
                     x=vendas_categoria.index, 
                     y='valor_total_item', 
                     title="Total de Vendas por Categoria de Produto",
                     labels={'valor_total_item': 'Total Vendido (R$)', 'categoria': 'Categoria'},
                     color=vendas_categoria.index,
                     text_auto='.2s')
    fig_cat.update_layout(showlegend=False)
    st.plotly_chart(fig_cat, use_container_width=True)

with col2:
    st.subheader("Formas de Pagamento")
    pagamento = df_notas['forma_pagamento'].value_counts()
    fig_pag = go.Figure(data=[go.Pie(labels=pagamento.index, values=pagamento.values, hole=.4,
                                     marker_colors=px.colors.sequential.RdBu)])
    fig_pag.update_layout(title_text="Distribuição por Forma de Pagamento", showlegend=True)
    st.plotly_chart(fig_pag, use_container_width=True)

    # Análise em texto
    top_categoria = vendas_categoria.index[0]
    st.markdown(f"""
    - **Categoria Destaque:** A categoria **{top_categoria}** lidera as vendas, representando a maior parte da receita.
    - **Pagamentos:** A forma de pagamento mais comum é **{pagamento.index[0]}**.
    """)

st.markdown("---")

# --- Análise de Produtos ---
st.header("Análise de Produtos")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Produtos Mais Vendidos (Quantidade)")
    top_produtos_qtd = df_itens.groupby('nome')['quantidade'].sum().nlargest(10).sort_values(ascending=True)
    fig_prod_qtd = px.bar(top_produtos_qtd, 
                          x='quantidade', 
                          y=top_produtos_qtd.index, 
                          orientation='h',
                          title="Top 10 Produtos por Quantidade Vendida",
                          labels={'quantidade': 'Quantidade Vendida', 'y': 'Produto'},
                          text='quantidade')
    st.plotly_chart(fig_prod_qtd, use_container_width=True)

with col2:
    st.subheader("Top 10 Produtos com Maior Receita")
    top_produtos_rev = df_itens.groupby('nome')['valor_total_item'].sum().nlargest(10).sort_values(ascending=True)
    fig_prod_rev = px.bar(top_produtos_rev, 
                          x='valor_total_item', 
                          y=top_produtos_rev.index, 
                          orientation='h',
                          title="Top 10 Produtos por Receita Gerada",
                          labels={'valor_total_item': 'Receita (R$)', 'y': 'Produto'},
                          text_auto='.2s')
    st.plotly_chart(fig_prod_rev, use_container_width=True)

st.markdown("---")

# --- Análise de Performance por Período ---
st.header("Análise de Performance por Período")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Vendas por Dia da Semana")
    df_notas['dia_semana'] = df_notas['data_hora'].dt.day_name()
    
    # Tradução e ordenação dos dias da semana
    dias_map = {
        'Monday': 'Segunda-feira', 'Tuesday': 'Terça-feira', 'Wednesday': 'Quarta-feira',
        'Thursday': 'Quinta-feira', 'Friday': 'Sexta-feira', 'Saturday': 'Sábado', 'Sunday': 'Domingo'
    }
    df_notas['dia_semana'] = df_notas['dia_semana'].map(dias_map)
    dias_ordem_pt = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira', 'Sábado', 'Domingo']
    
    vendas_dia_semana = df_notas.groupby('dia_semana')['total_nota'].sum().reindex(dias_ordem_pt)
    
    fig_dia_semana = px.bar(vendas_dia_semana,
                            x=vendas_dia_semana.index,
                            y='total_nota',
                            title="Vendas Totais por Dia da Semana",
                            labels={'total_nota': 'Total Vendido (R$)', 'x': 'Dia da Semana'},
                            text_auto='.2s')
    st.plotly_chart(fig_dia_semana, use_container_width=True)

with col2:
    st.subheader("Vendas por Hora do Dia")
    df_notas['hora_dia'] = df_notas['data_hora'].dt.hour
    vendas_hora = df_notas.groupby('hora_dia')['total_nota'].sum().sort_index()
    fig_hora = px.line(vendas_hora,
                       x=vendas_hora.index,
                       y='total_nota',
                       title="Vendas Totais por Hora do Dia",
                       labels={'total_nota': 'Total Vendido (R$)', 'hora_dia': 'Hora'},
                       markers=True)
    st.plotly_chart(fig_hora, use_container_width=True)

st.markdown("---")


# --- Análise Temporal e Geográfica ---
st.header("Análise Temporal e Geográfica")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Vendas ao Longo do Tempo")
    df_notas['mes_ano'] = df_notas['data_hora'].dt.to_period('M').astype(str)
    vendas_tempo = df_notas.groupby('mes_ano')['total_nota'].sum().sort_index()
    fig_tempo = px.area(vendas_tempo, 
                        x=vendas_tempo.index, 
                        y='total_nota', 
                        title="Evolução Mensal das Vendas", 
                        markers=True,
                        labels={'total_nota': 'Total Vendido (R$)', 'mes_ano': 'Mês'})
    st.plotly_chart(fig_tempo, use_container_width=True)

with col2:
    st.subheader("Vendas por Estado")
    vendas_estado = df_notas.groupby('estado')['total_nota'].sum().sort_values(ascending=False)
    fig_estado = px.bar(vendas_estado,
                        x=vendas_estado.index,
                        y='total_nota',
                        title="Vendas Totais por Estado",
                        labels={'total_nota': 'Total Vendido (R$)', 'estado': 'Estado'},
                        color=vendas_estado.index,
                        text_auto='.2s')
    st.plotly_chart(fig_estado, use_container_width=True)
    
    # Análise em texto
    if not vendas_tempo.empty:
        mes_pico = vendas_tempo.idxmax()
        st.markdown(f"""
        - **Tendência Temporal:** As vendas mostram uma variação mensal, com pico em **{mes_pico}**.
        - **Análise Geográfica:** O estado de **{vendas_estado.index[0]}** concentra a maior parte das vendas.
        """)

st.markdown("---")

# --- Visualização dos Dados Brutos ---
with st.expander("Visualizar Dados Brutos"):
    st.subheader("Notas Fiscais")
    st.dataframe(df_notas)

    st.subheader("Itens Vendidos")
    st.dataframe(df_itens)

import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Análise Home Equity", layout="wide")

st.title("📊 Dashboard de Análise de Crédito")
st.markdown("Análise baseada no case técnico de Home Equity.")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(BASE_DIR, '..', 'data', 'analise-home-equity.xlsx')

@st.cache_data 
def load_data():
    df = pd.read_excel(caminho_arquivo, sheet_name='DataBase')
    df['closed_at'] = pd.to_datetime(df['closed_at'])
    return df

df = load_data()
concedidos = df[df['closed_at'].notna()]


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Canal Principal", "Organic")

with col2:
    st.metric("Idade Média", f"{concedidos['customer_age'].mean():.1f} anos")

with col3:
    st.metric("Ticket Médio", f"R$ {concedidos['loan_amount'].mean():,.2f}")


st.subheader("Volume de Renda Mensal por Canal")
chart_data = df.groupby('channel')['monthly_income'].sum().sort_values(ascending=False)
st.bar_chart(chart_data)

st.write("### Base de Dados (Amostra)")
st.dataframe(df.head(10))
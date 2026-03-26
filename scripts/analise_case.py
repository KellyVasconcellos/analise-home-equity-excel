import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


caminho_arquivo = os.path.join(BASE_DIR, '..', 'data', 'analise-home-equity.xlsx')

try:
    df = pd.read_excel(caminho_arquivo, sheet_name='DataBase')

    df['closed_at'] = pd.to_datetime(df['closed_at'])

    concedidos = df[df['closed_at'].notna()]

    canal_relevante = df.groupby('channel')['monthly_income'].sum().sort_values(ascending=False).index[0]
    
    idade_media = concedidos['customer_age'].mean()
    ticket_medio = concedidos['loan_amount'].mean()

    print(f"--- Resultados do Case (Via Python) ---")
    print(f"Arquivo localizado em: {caminho_arquivo}")
    print(f"Canal mais relevante: {canal_relevante}")
    print(f"Idade média dos clientes: {idade_media:.2f} anos")
    print(f"Ticket médio concedido: R$ {ticket_medio:.2f}")

except FileNotFoundError:
    print(f"ERRO: O arquivo não foi encontrado no caminho: {caminho_arquivo}")
    print("Verifique se o nome do arquivo na pasta 'data' é exatamente 'analise-home-equity'")
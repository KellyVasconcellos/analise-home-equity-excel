# 📊 Case de Análise de Crédito: Home Equity

Este repositório apresenta a resolução de um case técnico focado em operações de crédito com garantia de imóvel (Home Equity). O projeto evoluiu de uma análise em Excel para uma ferramenta interativa em Python, demonstrando habilidades em análise de dados e desenvolvimento de dashboards.

## 🎯 Objetivo do Case
Analisar uma base de potenciais clientes para identificar padrões de comportamento, eficiência de canais de aquisição e métricas críticas de performance (KPIs) para a concessão de crédito.

## 🛠️ Tecnologias e Ferramentas
- **Microsoft Excel**: Análise exploratória inicial, tabelas dinâmicas e validação da lógica de negócio.
- **Python 3.13**: Automatização do tratamento de dados.
- **Pandas**: Manipulação e agregação de dados financeiros.
- **Streamlit**: Desenvolvimento de um dashboard interativo para visualização de métricas.

## 🚀 Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/KellyVasconcellos/nome-do-seu-repositorio.git](https://github.com/KellyVasconcellos/nome-do-seu-repositorio.git)
2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt   
3. **Execute o Dashboard:**
   ```bash
   python -m streamlit run scripts/app.py
## 📈 Insights Extraídos
Com base na análise dos dados, os seguintes indicadores foram identificados:

- Canal de Aquisição: O canal Organic mostrou-se o mais relevante em volume de renda mensal processada.

- Perfil Demográfico: A idade média dos clientes com crédito concedido é de 49 anos.

- Ticket Médio: O valor médio dos empréstimos aprovados e fechados é de R$ 157.936,85.

- Visão Estratégica: Identificamos que o Valor do Imóvel é a variável crucial para a segurança do credor (LTV), permitindo condições de taxas e prazos mais competitivos.

## 📺 Demonstração Interativa (Streamlit)
![Demonstração do Dashboard](./img/demo.gif)

## 📂 Estrutura do Repositório
- /data: Contém o arquivo Case excel.xlsx original.

- /scripts: Scripts Python para processamento de dados (analise_case.py) e o app visual (app.py).

- /img: Capturas de tela do dashboard e visualizações.

- requirements.txt: Lista de bibliotecas necessárias.

Desenvolvido por **Kelly Vasconcellos** - Estudante de Ciência de Dados e Desenvolvedora Backend.
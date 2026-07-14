# 🏆 FIFA World Cup - Wonderkids ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?logo=pandas)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791?logo=postgresql)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data_Viz-orange)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)

## 📌 Sobre o Projeto
Este projeto é um pipeline completo de Engenharia e Análise de Dados. O objetivo da aplicação é extrair dados transacionais de partidas da Copa do Mundo, processar essas informações, agregar as estatísticas individuais dos jogadores e encontrar as maiores promessas do futebol mundial (**Wonderkids** — jogadores entre 18 e 23 anos com alto índice de participações em gols).

O sistema foi construído com arquitetura modular e parametrizada. O usuário interage via terminal informando o país desejado, e o pipeline executa automaticamente as fases de transformação, carga no banco de dados e geração de painéis visuais.

## ⚙️ Arquitetura e Fluxo de Dados (ETL+V)
O pipeline foi desenhado seguindo as melhores práticas de dados:

1. **Extract (Extração):** Leitura de dados brutos (`.csv`) contendo logs detalhados de cada partida.
2. **Transform (Transformação):** - Tratamento de dados nulos.
   - Filtragem de regras de negócio (Idade, Posição e País).
   - **Agregação de Dados:** Utilização do `.groupby()` do Pandas para converter dados transacionais em métricas analíticas únicas por jogador.
3. **Load (Carregamento):** Conexão via `SQLAlchemy` e injeção automática dos dados processados em um banco **PostgreSQL**, criando tabelas dinâmicas específicas para cada país (ex: `wonderkids_brazil`).
4. **Visualize (Visualização):** Módulo independente (`graficos.py`) que utiliza `Matplotlib` para renderizar e exportar gráficos de barras horizontais do Top 10 jogadores.

## 📂 Estrutura do Repositório

O projeto segue uma organização limpa e modular:

```text
📦 PANDAS_FWC
┣ 📂 data/               # Diretório para os dados brutos (.csv)
┣ 📂 notebooks/          # Rascunhos e análises exploratórias em Jupyter
┣ 📜 graficos.py         # Módulo exclusivo de Data Visualization
┣ 📜 main.py             # Orquestrador principal do Pipeline ETL
┣ 📜 config.example.json # Template de conexão com o banco (Segurança)
┣ 📜 .gitignore          # Proteção de senhas e arquivos locais
┗ 🖼️ top10_wonderkids_*.png # Dashboards exportados automaticamente

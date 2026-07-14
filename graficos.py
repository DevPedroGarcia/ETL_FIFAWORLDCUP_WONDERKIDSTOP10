import pandas as pd 
import matplotlib.pyplot as plt
import logging

def gerar_grafico_top10(df, pais):
    logging.info(f"Gerando gráfico de barras para os 10 jogadores com mais gols do país: {pais}...")
    
    # Ordena o DataFrame pelos gols em ordem decrescente e pega os 10 primeiros
    top10 = df.sort_values(by='participacao_por_gols', ascending=True)
    
    # Configura o gráfico
    plt.figure(figsize=(12, 6))
    plt.barh(top10['player_name'], top10['participacao_por_gols'], color='#1f77b4')
    plt.xlabel('Participação Total (Gols + Assistências)', fontsize=12)
    plt.ylabel('Jogadores', fontsize=12)
    
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    nome_arquivo = f"top10_wonderkids_{pais.lower().replace(' ', '_')}.png"
    plt.savefig(nome_arquivo)
    
    logging.info(f"Gráfico gerado e salvo em: {nome_arquivo}")
    
    plt.show()
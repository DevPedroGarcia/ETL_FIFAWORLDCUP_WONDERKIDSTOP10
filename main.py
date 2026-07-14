import pandas as pd
from pathlib import Path
import json 
from sqlalchemy import create_engine
import logging

from graficos import gerar_grafico_top10

def logging_setup():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class PipelineCopa: 

    def __init__(self, config_path: str):
        self.config_path = config_path
        self.config = self.load_config()
        db = self.config['banco_de_dados']
        url_banco = f"postgresql://{db['usuario']}:{db['senha']}@{db['host']}:{db['porta']}/{db['nome_banco']}"
        self.engine = create_engine(url_banco)
        logging.info("Pipeline inicializado e conectado ao banco de dados com sucesso!")

    def load_config(self):
        with open(self.config_path, 'r') as f:
            config = json.load(f)
        return config

    def extrair_dados(self):
        logging.info("Iniciando a extração de dados...")
        pasta_raiz = Path(self.config_path).parent.resolve()
        archive_name = self.config['arquivos']['nome_csv_bruto']
        csv_path = pasta_raiz / "data" / "raw" / archive_name
        df = pd.read_csv(csv_path)
        logging.info("Extração de dados concluída com sucesso!")
        return df
    
    def transformar_dados(self, df, pais):
        logging.info(f"Iniciando a transformação e agregação de dados para: {pais}...")
        
        df_limpo = df.copy()
        
        # 1. Tratamento de Nulos
        df_limpo['goals'] = df_limpo['goals'].fillna(0)
        df_limpo['assists'] = df_limpo['assists'].fillna(0)
        
        # 2. As Peneiras (Filtros)
        filtro_idade = (df_limpo['age'] >= 18) & (df_limpo['age'] <= 23)
        filtro_posicao = df_limpo['position'].isin(['Forward', 'Midfielder'])
        filtro_pais = df_limpo['team'].str.lower() == pais.lower().strip()
        
        # Corta a tabela deixando apenas os dados brutos do país escolhido
        base_filtrada = df_limpo[filtro_idade & filtro_posicao & filtro_pais].copy()
        
        # Trava de segurança: Se o país não tiver jovens promessas, devolve tabela vazia e para por aqui
        if base_filtrada.empty:
            return pd.DataFrame()
        
        # 3. O COMPACTADOR (Groupby)
        # Escolhemos quais colunas definem a "Identidade" do jogador (não mudam de partida para partida)
        identidade_jogador = ['player_id', 'player_name', 'age', 'team', 'position']
        
        # Esmagamos as linhas e pedimos para SOMAR os gols e assistências
        wonderkids = base_filtrada.groupby(identidade_jogador, as_index=False)[['goals', 'assists']].sum()
        
        # 4. Cálculos Pós-Compactação
        # Agora sim, calculamos a participação total na Copa
        wonderkids['participacao_por_gols'] = wonderkids['goals'] + wonderkids['assists']
        
        # 5. Ordenação e Top 10
        wonderkids = wonderkids.sort_values(by='participacao_por_gols', ascending=False)
        tabela_final = wonderkids.head(10)
        
        logging.info("Transformação e agrupamento concluídos com sucesso!")
        return tabela_final
    
    def carregar_dados(self, df, pais):
        nome_tabela = f"wonderkids_{pais.lower().strip().replace(' ', '_')}"
        logging.info(f"Iniciando o carregamento na tabela '{nome_tabela}'...")
        
        try:
            df.to_sql(name=nome_tabela, con=self.engine, if_exists='replace', index=False)
            logging.info("✅ Carregamento de dados no PostgreSQL concluído com sucesso!")
        except Exception as e:
            logging.error(f"❌ Erro ao carregar dados no banco de dados: {e}")

# ==========================================
# PAINEL DE CONTROLE 
# ==========================================
if __name__ == "__main__":
    logging_setup()
    config_path = Path("config.json")
    pipeline = PipelineCopa(config_path)
   
    # Entrada Humana
    pais_escolhido = input("\nDigite o país que deseja pesquisar (Ex: Brazil, Spain, Japan): ")
    
    # Execução da Esteira
    dado_bruto = pipeline.extrair_dados()
    dado_transformado = pipeline.transformar_dados(dado_bruto, pais=pais_escolhido) 
 
    if not dado_transformado.empty:
        print(f"\n🏆 --- TOP 10 WONDERKIDS (DADOS AGREGADOS): {pais_escolhido.upper()} --- 🏆")
        print(dado_transformado.to_string(index=False)) 
        pipeline.carregar_dados(dado_transformado, pais=pais_escolhido)
        gerar_grafico_top10(dado_transformado, pais=pais_escolhido)
        
    else:
        print(f"\n⚠️ Nenhum jogador encontrado para o país '{pais_escolhido}' dentro dos critérios.")
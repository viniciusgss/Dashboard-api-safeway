import json
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataLoader:
    """Classe responsável por carregar e processar dados de acidentes"""
    
    def __init__(self, json_path: str):
        self.json_path = json_path
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Carrega dados do arquivo JSON e os processa"""
        try:
            logger.info(f"Carregando dados de {self.json_path}")
            
            # Verificar se o arquivo existe
            if not Path(self.json_path).exists():
                logger.error(f"Arquivo não encontrado: {self.json_path}")
                raise FileNotFoundError(f"Arquivo não encontrado: {self.json_path}")
            
            # Carregar JSON
            with open(self.json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Converter para DataFrame
            self.df = pd.DataFrame(data)
            
            # Processar dados
            self._process_data()
            
            logger.info(f"Dados carregados com sucesso! Total de registros: {len(self.df)}")
            
        except Exception as e:
            logger.error(f"Erro ao carregar dados: {str(e)}")
            raise
    
    def _process_data(self):
        """Processa e limpa os dados"""
        # Converter data para datetime
        self.df['data_inversa'] = pd.to_datetime(self.df['data_inversa'], format='%d/%m/%Y', errors='coerce')
        
        # Extrair ano, mês, dia
        self.df['ano'] = self.df['data_inversa'].dt.year
        self.df['mes'] = self.df['data_inversa'].dt.month
        self.df['dia'] = self.df['data_inversa'].dt.day
        
        # Converter horário para datetime
        self.df['horario'] = pd.to_datetime(self.df['horario'], format='%H:%M:%S', errors='coerce').dt.time
        
        # Converter latitude e longitude para float (substituir vírgula por ponto)
        self.df['latitude'] = pd.to_numeric(
            self.df['latitude'].astype(str).str.replace(',', '.'),
            errors='coerce'
        )
        self.df['longitude'] = pd.to_numeric(
            self.df['longitude'].astype(str).str.replace(',', '.'),
            errors='coerce'
        )
        
        # Limpar espaços em branco
        for col in ['uf', 'municipio', 'tipo_acidente', 'condicao_metereologica', 'dia_semana']:
            if col in self.df.columns:
                self.df[col] = self.df[col].str.strip()
    
    def get_stats(self) -> Dict[str, Any]:
        """Retorna estatísticas gerais dos dados"""
        return {
            "total_acidentes": len(self.df),
            "anos_disponiveis": sorted([x for x in self.df['ano'].unique().tolist() if x is not None]),
            "estados_disponiveis": sorted([x for x in self.df['uf'].unique().tolist() if x is not None]),
            "tipos_acidente": sorted([x for x in self.df['tipo_acidente'].unique().tolist() if x is not None]),
            "condicoes_meteorologicas": sorted([x for x in self.df['condicao_metereologica'].unique().tolist() if x is not None]),
            "dias_semana": sorted([x for x in self.df['dia_semana'].unique().tolist() if x is not None]),
            "municipios_total": self.df['municipio'].nunique()
        }
    
    def get_accidents_by_state(self) -> List[Dict[str, Any]]:
        """Retorna acidentes agrupados por estado"""
        grouped = self.df.groupby('uf').size().reset_index(name='total')
        grouped = grouped.sort_values('total', ascending=False)
        return grouped.to_dict('records')
    
    def get_accidents_by_type(self) -> List[Dict[str, Any]]:
        """Retorna acidentes agrupados por tipo"""
        grouped = self.df.groupby('tipo_acidente').size().reset_index(name='total')
        grouped = grouped.sort_values('total', ascending=False)
        return grouped.to_dict('records')
    
    def get_accidents_by_weather(self) -> List[Dict[str, Any]]:
        """Retorna acidentes agrupados por condição meteorológica"""
        grouped = self.df.groupby('condicao_metereologica').size().reset_index(name='total')
        grouped = grouped.sort_values('total', ascending=False)
        return grouped.to_dict('records')
    
    def get_accidents_by_hour(self) -> List[Dict[str, Any]]:
        """Retorna acidentes agrupados por hora do dia"""
        # Extrair hora do horário
        self.df['hora'] = pd.to_datetime(self.df['horario'], format='%H:%M:%S', errors='coerce').dt.hour
        grouped = self.df.groupby('hora').size().reset_index(name='total')
        grouped = grouped.sort_values('hora')
        return grouped.to_dict('records')
    
    def get_accidents_by_day_week(self) -> List[Dict[str, Any]]:
        """Retorna acidentes agrupados por dia da semana"""
        # Ordem dos dias da semana
        day_order = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 
                     'sexta-feira', 'sábado', 'domingo']
        
        grouped = self.df.groupby('dia_semana').size().reset_index(name='total')
        
        # Ordenar pela ordem correta dos dias
        grouped['dia_semana'] = pd.Categorical(grouped['dia_semana'], categories=day_order, ordered=True)
        grouped = grouped.sort_values('dia_semana')
        
        return grouped.to_dict('records')
    
    def get_heatmap_data(self, limit: int = 10000) -> List[Dict[str, Any]]:
        """Retorna dados para mapa de calor (latitude, longitude com densidade)"""
        # Remover valores nulos
        heatmap_df = self.df[['latitude', 'longitude', 'uf', 'municipio']].dropna()
        
        # Limitar quantidade de pontos para performance
        if len(heatmap_df) > limit:
            heatmap_df = heatmap_df.sample(n=limit, random_state=42)
        
        return heatmap_df.to_dict('records')
    
    def get_top_municipalities(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Retorna os municípios com mais acidentes"""
        grouped = self.df.groupby(['municipio', 'uf']).size().reset_index(name='total')
        grouped = grouped.sort_values('total', ascending=False).head(limit)
        return grouped.to_dict('records')
    
    def search_accidents(
        self,
        estado: Optional[str] = None,
        tipo_acidente: Optional[str] = None,
        condicao_meteorologica: Optional[str] = None,
        ano: Optional[int] = None,
        mes: Optional[int] = None,
        limite: int = 100
    ) -> List[Dict[str, Any]]:
        """Busca acidentes com filtros"""
        df_filtered = self.df.copy()
        
        if estado:
            df_filtered = df_filtered[df_filtered['uf'] == estado.upper()]
        
        if tipo_acidente:
            df_filtered = df_filtered[df_filtered['tipo_acidente'].str.contains(tipo_acidente, case=False, na=False)]
        
        if condicao_meteorologica:
            df_filtered = df_filtered[df_filtered['condicao_metereologica'].str.contains(condicao_meteorologica, case=False, na=False)]
        
        if ano:
            df_filtered = df_filtered[df_filtered['ano'] == ano]
        
        if mes:
            df_filtered = df_filtered[df_filtered['mes'] == mes]
        
        # Limitar resultados
        df_filtered = df_filtered.head(limite)
        
        # Converter para dicionário
        result = df_filtered[['data_inversa', 'horario', 'uf', 'municipio', 'tipo_acidente', 
                              'condicao_metereologica', 'dia_semana', 'latitude', 'longitude']].to_dict('records')
        
        return result
    
    def get_year_stats(self, year: int) -> Dict[str, Any]:
        """Retorna estatísticas de um ano específico"""
        year_df = self.df[self.df['ano'] == year]
        
        return {
            "ano": year,
            "total_acidentes": len(year_df),
            "estados_afetados": year_df['uf'].nunique(),
            "municipios_afetados": year_df['municipio'].nunique(),
            "tipos_acidente": year_df['tipo_acidente'].nunique(),
            "acidentes_por_mes": year_df.groupby('mes').size().to_dict(),
            "acidentes_por_estado": year_df.groupby('uf').size().to_dict()
        }

# Instância global do carregador de dados
data_loader = None

def initialize_data_loader(json_path: str):
    """Inicializa o carregador de dados"""
    global data_loader
    data_loader = DataLoader(json_path)

def get_data_loader() -> DataLoader:
    """Retorna a instância do carregador de dados"""
    global data_loader
    if data_loader is None:
        raise RuntimeError("Data loader não foi inicializado")
    return data_loader

from fastapi import FastAPI, Query, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from config import settings
from data_loader import initialize_data_loader, get_data_loader
import logging
from typing import Optional, List

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Criar aplicação FastAPI
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    docs_url="/docs",
    openapi_url="/openapi.json"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar dados na startup
@app.on_event("startup")
async def startup_event():
    """Carrega dados na inicialização da aplicação"""
    try:
        logger.info("Inicializando aplicação...")
        initialize_data_loader(settings.json_data_path)
        logger.info("Dados carregados com sucesso!")
    except Exception as e:
        logger.error(f"Erro ao inicializar dados: {str(e)}")
        raise

# Rotas de saúde
@app.get("/health", tags=["Health"])
async def health_check():
    """Verifica a saúde da API"""
    return {
        "status": "ok",
        "message": "API está funcionando corretamente"
    }

# Rotas de Estatísticas
@app.get("/api/accidents/stats", tags=["Statistics"])
async def get_stats():
    """Retorna estatísticas gerais dos acidentes"""
    try:
        data_loader = get_data_loader()
        stats = data_loader.get_stats()
        return {
            "success": True,
            "data": stats
        }
    except Exception as e:
        logger.error(f"Erro ao obter estatísticas: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Acidentes por Estado
@app.get("/api/accidents/by-state", tags=["Accidents"])
async def get_accidents_by_state():
    """Retorna acidentes agrupados por estado"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.get_accidents_by_state()
        return {
            "success": True,
            "data": accidents
        }
    except Exception as e:
        logger.error(f"Erro ao obter acidentes por estado: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Acidentes por Tipo
@app.get("/api/accidents/by-type", tags=["Accidents"])
async def get_accidents_by_type():
    """Retorna acidentes agrupados por tipo"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.get_accidents_by_type()
        return {
            "success": True,
            "data": accidents
        }
    except Exception as e:
        logger.error(f"Erro ao obter acidentes por tipo: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Acidentes por Condição Meteorológica
@app.get("/api/accidents/by-weather", tags=["Accidents"])
async def get_accidents_by_weather():
    """Retorna acidentes agrupados por condição meteorológica"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.get_accidents_by_weather()
        return {
            "success": True,
            "data": accidents
        }
    except Exception as e:
        logger.error(f"Erro ao obter acidentes por condição meteorológica: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Acidentes por Hora
@app.get("/api/accidents/by-hour", tags=["Accidents"])
async def get_accidents_by_hour():
    """Retorna acidentes agrupados por hora do dia"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.get_accidents_by_hour()
        return {
            "success": True,
            "data": accidents
        }
    except Exception as e:
        logger.error(f"Erro ao obter acidentes por hora: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Acidentes por Dia da Semana
@app.get("/api/accidents/by-day-week", tags=["Accidents"])
async def get_accidents_by_day_week():
    """Retorna acidentes agrupados por dia da semana"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.get_accidents_by_day_week()
        return {
            "success": True,
            "data": accidents
        }
    except Exception as e:
        logger.error(f"Erro ao obter acidentes por dia da semana: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Mapa de Calor
@app.get("/api/accidents/heatmap", tags=["Accidents"])
async def get_heatmap_data(limit: int = Query(10000, ge=100, le=50000)):
    """Retorna dados para mapa de calor (latitude, longitude)"""
    try:
        data_loader = get_data_loader()
        heatmap = data_loader.get_heatmap_data(limit=limit)
        return {
            "success": True,
            "data": heatmap,
            "total": len(heatmap)
        }
    except Exception as e:
        logger.error(f"Erro ao obter dados de mapa de calor: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Municípios Críticos
@app.get("/api/accidents/top-municipalities", tags=["Accidents"])
async def get_top_municipalities(limit: int = Query(20, ge=5, le=100)):
    """Retorna os municípios com mais acidentes"""
    try:
        data_loader = get_data_loader()
        municipalities = data_loader.get_top_municipalities(limit=limit)
        return {
            "success": True,
            "data": municipalities
        }
    except Exception as e:
        logger.error(f"Erro ao obter municípios críticos: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Busca
@app.get("/api/accidents/search", tags=["Search"])
async def search_accidents(
    estado: Optional[str] = Query(None, description="Código do estado (ex: SP, MG)"),
    tipo_acidente: Optional[str] = Query(None, description="Tipo de acidente"),
    condicao_meteorologica: Optional[str] = Query(None, description="Condição meteorológica"),
    ano: Optional[int] = Query(None, description="Ano do acidente"),
    mes: Optional[int] = Query(None, ge=1, le=12, description="Mês do acidente"),
    limite: int = Query(100, ge=1, le=1000, description="Limite de resultados")
):
    """Busca acidentes com filtros"""
    try:
        data_loader = get_data_loader()
        accidents = data_loader.search_accidents(
            estado=estado,
            tipo_acidente=tipo_acidente,
            condicao_meteorologica=condicao_meteorologica,
            ano=ano,
            mes=mes,
            limite=limite
        )
        return {
            "success": True,
            "data": accidents,
            "total": len(accidents)
        }
    except Exception as e:
        logger.error(f"Erro ao buscar acidentes: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rotas de Estatísticas por Ano
@app.get("/api/accidents/year-stats/{year}", tags=["Statistics"])
async def get_year_stats(year: int = Path(..., ge=2020, le=2025)):
    """Retorna estatísticas de um ano específico"""
    try:
        data_loader = get_data_loader()
        stats = data_loader.get_year_stats(year)
        return {
            "success": True,
            "data": stats
        }
    except Exception as e:
        logger.error(f"Erro ao obter estatísticas do ano: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Rota raiz
@app.get("/", tags=["Root"])
async def root():
    """Rota raiz da API"""
    return {
        "message": "Bem-vindo à SafeWay API",
        "version": settings.api_version,
        "docs": "/docs",
        "endpoints": {
            "health": "/health",
            "statistics": "/api/accidents/stats",
            "by_state": "/api/accidents/by-state",
            "by_type": "/api/accidents/by-type",
            "by_weather": "/api/accidents/by-weather",
            "by_hour": "/api/accidents/by-hour",
            "by_day_week": "/api/accidents/by-day-week",
            "heatmap": "/api/accidents/heatmap",
            "top_municipalities": "/api/accidents/top-municipalities",
            "search": "/api/accidents/search",
            "year_stats": "/api/accidents/year-stats/{year}"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )

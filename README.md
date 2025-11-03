# SafeWay API - Dashboard de Acidentes de Trânsito

API FastAPI para análise de dados de acidentes de trânsito do Brasil. Fornece endpoints otimizados para visualização em dashboards React.

## 🚀 Características

- **Carregamento eficiente de dados:** Carrega o arquivo JSON (121 MB) uma única vez na inicialização
- **Endpoints otimizados:** Retorna dados agregados e filtrados para melhor performance
- **CORS habilitado:** Integração fácil com aplicações React
- **Documentação automática:** Swagger UI disponível em `/docs`
- **Filtros avançados:** Busca por estado, tipo de acidente, condição meteorológica, ano e mês

## 📋 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

### 1. Clonar o repositório (ou copiar os arquivos)

```bash
cd safeway-api
```

### 2. Criar ambiente virtual (opcional, mas recomendado)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar arquivo .env

Edite o arquivo `.env` com as configurações desejadas:

```env
API_TITLE=SafeWay API
API_VERSION=1.0.0
DEBUG=True
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
JSON_DATA_PATH=../upload/datatran_consolidado.json
```

## ▶️ Executar a API

```bash
python main.py
```

Ou com uvicorn diretamente:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação de Endpoints

### Health Check

```
GET /health
```

Verifica se a API está funcionando.

**Resposta:**
```json
{
  "status": "ok",
  "message": "API está funcionando corretamente"
}
```

### Estatísticas Gerais

```
GET /api/accidents/stats
```

Retorna estatísticas gerais dos dados.

**Resposta:**
```json
{
  "success": true,
  "data": {
    "total_acidentes": 2000000,
    "anos_disponiveis": [2020, 2021, 2022, 2023, 2024, 2025],
    "estados_disponiveis": ["SP", "MG", "RJ", ...],
    "tipos_acidente": ["Colisão traseira", "Saída de leito", ...],
    "condicoes_meteorologicas": ["Céu Claro", "Nublado", ...],
    "dias_semana": ["segunda-feira", "terça-feira", ...],
    "municipios_total": 5000
  }
}
```

### Acidentes por Estado

```
GET /api/accidents/by-state
```

Retorna acidentes agrupados por estado.

**Resposta:**
```json
{
  "success": true,
  "data": [
    {"uf": "SP", "total": 250000},
    {"uf": "MG", "total": 180000},
    ...
  ]
}
```

### Acidentes por Tipo

```
GET /api/accidents/by-type
```

Retorna acidentes agrupados por tipo.

### Acidentes por Condição Meteorológica

```
GET /api/accidents/by-weather
```

Retorna acidentes agrupados por condição meteorológica.

### Acidentes por Hora

```
GET /api/accidents/by-hour
```

Retorna acidentes agrupados por hora do dia (0-23).

### Acidentes por Dia da Semana

```
GET /api/accidents/by-day-week
```

Retorna acidentes agrupados por dia da semana.

### Dados para Mapa de Calor

```
GET /api/accidents/heatmap?limit=10000
```

Retorna latitude e longitude dos acidentes para visualização em mapa.

**Parâmetros:**
- `limit` (opcional): Número máximo de pontos (padrão: 10000, máximo: 50000)

### Municípios Críticos

```
GET /api/accidents/top-municipalities?limit=20
```

Retorna os municípios com mais acidentes.

**Parâmetros:**
- `limit` (opcional): Número de municípios a retornar (padrão: 20, máximo: 100)

### Busca com Filtros

```
GET /api/accidents/search?estado=SP&tipo_acidente=Colisao&ano=2024&limite=100
```

Busca acidentes com filtros.

**Parâmetros:**
- `estado` (opcional): Código do estado (ex: SP, MG)
- `tipo_acidente` (opcional): Tipo de acidente
- `condicao_meteorologica` (opcional): Condição meteorológica
- `ano` (opcional): Ano do acidente
- `mes` (opcional): Mês do acidente (1-12)
- `limite` (opcional): Limite de resultados (padrão: 100, máximo: 1000)

### Estatísticas por Ano

```
GET /api/accidents/year-stats/2024
```

Retorna estatísticas de um ano específico.

**Resposta:**
```json
{
  "success": true,
  "data": {
    "ano": 2024,
    "total_acidentes": 300000,
    "estados_afetados": 27,
    "municipios_afetados": 4000,
    "tipos_acidente": 15,
    "acidentes_por_mes": {
      "1": 25000,
      "2": 23000,
      ...
    },
    "acidentes_por_estado": {
      "SP": 50000,
      "MG": 40000,
      ...
    }
  }
}
```

## 🔗 Integração com React

### Exemplo de requisição com fetch

```javascript
// Obter estatísticas gerais
fetch('http://localhost:8000/api/accidents/stats')
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Erro:', error));

// Buscar acidentes por estado
fetch('http://localhost:8000/api/accidents/by-state')
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Erro:', error));

// Buscar com filtros
fetch('http://localhost:8000/api/accidents/search?estado=SP&ano=2024')
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Erro:', error));
```

### Exemplo com axios

```javascript
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

// Obter estatísticas
axios.get(`${API_BASE_URL}/api/accidents/stats`)
  .then(response => console.log(response.data))
  .catch(error => console.error('Erro:', error));

// Buscar acidentes por estado
axios.get(`${API_BASE_URL}/api/accidents/by-state`)
  .then(response => console.log(response.data))
  .catch(error => console.error('Erro:', error));
```

## 📊 Estrutura de Dados

### Registro de Acidente

```json
{
  "data_inversa": "2024-01-15",
  "dia_semana": "segunda-feira",
  "horario": "14:30:00",
  "uf": "SP",
  "municipio": "SÃO PAULO",
  "tipo_acidente": "Colisão traseira",
  "condicao_metereologica": "Céu Claro",
  "latitude": -23.5505,
  "longitude": -46.6333
}
```

## 🔍 Swagger UI

Acesse a documentação interativa em: `http://localhost:8000/docs`

## 🚨 Troubleshooting

### Erro: "Arquivo não encontrado"

Verifique se o arquivo `datatran_consolidado.json` está no caminho correto especificado em `.env`.

### Erro: "CORS error"

Certifique-se de que a origem do seu aplicativo React está adicionada em `CORS_ORIGINS` no arquivo `.env`.

### Aplicação lenta

O carregamento inicial pode levar alguns minutos (121 MB de dados). Após o carregamento, as requisições serão rápidas.

## 📝 Licença

GPL-3.0

## 👥 Contribuições

Contribuições são bem-vindas! Abra uma issue ou pull request.

## 📞 Suporte

Para dúvidas ou problemas, abra uma issue no repositório.

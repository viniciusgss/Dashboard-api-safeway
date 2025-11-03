# 🚀 Guia Rápido - Teste Local

## 📁 Estrutura de Pastas

```
seu-projeto/
├── safeway-api/                    (API FastAPI)
│   ├── main.py
│   ├── data_loader.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env
│   └── .gitignore
│
├── upload/                         (Dados)
│   └── datatran_consolidado.json   (121 MB)
│
└── front-safeway/                  (React)
    ├── src/
    │   ├── services/
    │   │   └── apiService.js       (Novo)
    │   ├── components/
    │   │   └── Dashboard.jsx       (Novo)
    │   └── app/
    │       └── page.js
    └── package.json
```

## ⚡ Passos Rápidos

### 1. Preparar Arquivos

```bash
# Copie os arquivos da API para uma pasta chamada safeway-api
# Copie o datatran_consolidado.json para uma pasta chamada upload
```

### 2. Instalar Dependências da API

```bash
cd safeway-api
pip install -r requirements.txt
```

### 3. Rodar a API

```bash
python main.py
```

**Esperado:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:data_loader:Dados carregados com sucesso! Total de registros: 380851
```

### 4. Testar a API

Abra no navegador:
- http://localhost:8000/docs

### 5. Instalar Dependências do React

```bash
cd ../front-safeway
npm install axios recharts
```

### 6. Criar Serviço API

Crie `src/services/apiService.js`:

```javascript
import axios from 'axios';

const apiClient = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 30000,
});

export const accidentsAPI = {
  getStats: () => apiClient.get('/api/accidents/stats'),
  getByState: () => apiClient.get('/api/accidents/by-state'),
  getByType: () => apiClient.get('/api/accidents/by-type'),
  getByWeather: () => apiClient.get('/api/accidents/by-weather'),
  getByHour: () => apiClient.get('/api/accidents/by-hour'),
  getByDayWeek: () => apiClient.get('/api/accidents/by-day-week'),
  getHeatmapData: (limit = 10000) => 
    apiClient.get('/api/accidents/heatmap', { params: { limit } }),
  getTopMunicipalities: (limit = 20) => 
    apiClient.get('/api/accidents/top-municipalities', { params: { limit } }),
  search: (filters) => 
    apiClient.get('/api/accidents/search', { params: filters }),
  getYearStats: (year) => 
    apiClient.get(`/api/accidents/year-stats/${year}`),
};

export default apiClient;
```

### 7. Criar Componente Dashboard

Crie `src/components/Dashboard.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { accidentsAPI } from '@/services/apiService';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await accidentsAPI.getStats();
        setStats(response.data.data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  if (loading) return <div>Carregando...</div>;
  if (error) return <div>Erro: {error}</div>;

  return (
    <div style={{ padding: '20px' }}>
      <h1>Dashboard de Acidentes</h1>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '20px' }}>
        <div style={{ background: '#f0f0f0', padding: '20px', borderRadius: '8px' }}>
          <h3>Total de Acidentes</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>
            {stats?.total_acidentes?.toLocaleString()}
          </p>
        </div>
        <div style={{ background: '#f0f0f0', padding: '20px', borderRadius: '8px' }}>
          <h3>Estados</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>
            {stats?.estados_disponiveis?.length}
          </p>
        </div>
        <div style={{ background: '#f0f0f0', padding: '20px', borderRadius: '8px' }}>
          <h3>Municípios</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>
            {stats?.municipios_total?.toLocaleString()}
          </p>
        </div>
        <div style={{ background: '#f0f0f0', padding: '20px', borderRadius: '8px' }}>
          <h3>Tipos de Acidentes</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>
            {stats?.tipos_acidente?.length}
          </p>
        </div>
      </div>
    </div>
  );
}
```

### 8. Usar no React

No seu `src/app/page.js`:

```javascript
import Dashboard from '@/components/Dashboard';

export default function Home() {
  return (
    <main>
      <Dashboard />
    </main>
  );
}
```

### 9. Rodar React

```bash
npm run dev
```

Abra: http://localhost:3000

## ✅ Checklist

- [ ] Arquivos da API copiados
- [ ] `datatran_consolidado.json` na pasta `upload`
- [ ] `pip install -r requirements.txt` executado
- [ ] `python main.py` rodando (terminal 1)
- [ ] http://localhost:8000/docs acessível
- [ ] `npm install axios recharts` executado
- [ ] `apiService.js` criado
- [ ] `Dashboard.jsx` criado
- [ ] `npm run dev` rodando (terminal 2)
- [ ] http://localhost:3000 mostrando dados

## 🆘 Troubleshooting

### Erro: "Arquivo não encontrado"
- Verifique se `datatran_consolidado.json` está em `../upload/`
- A estrutura deve ser:
  ```
  projeto/
  ├── safeway-api/
  └── upload/
      └── datatran_consolidado.json
  ```

### Erro: "CORS error"
- Certifique-se de que a API está rodando
- Verifique se `NEXT_PUBLIC_API_URL` está correto

### Erro: "Cannot reach API"
- Verifique se a API está rodando em http://localhost:8000
- Abra http://localhost:8000/health no navegador

### Erro: "ModuleNotFoundError"
- Execute `pip install -r requirements.txt` novamente
- Verifique se você está na pasta `safeway-api`

## 📊 Endpoints Disponíveis

```
GET /api/accidents/stats
GET /api/accidents/by-state
GET /api/accidents/by-type
GET /api/accidents/by-weather
GET /api/accidents/by-hour
GET /api/accidents/by-day-week
GET /api/accidents/heatmap
GET /api/accidents/top-municipalities
GET /api/accidents/search
GET /api/accidents/year-stats/{year}
```

Teste qualquer um em: http://localhost:8000/docs

## 🎓 Próximos Passos

1. Criar mais componentes (gráficos, tabelas)
2. Adicionar filtros
3. Integrar mapas
4. Deploy em produção

Consulte `REACT_INTEGRATION.md` para mais exemplos!

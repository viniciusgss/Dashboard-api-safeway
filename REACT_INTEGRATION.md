# Guia de Integração da API SafeWay com React

Este documento fornece instruções e exemplos de código para integrar a API SafeWay em seu projeto React (front-safeway).

## 📦 Instalação de Dependências

Adicione as dependências necessárias ao seu projeto React:

```bash
npm install axios recharts react-leaflet leaflet
# ou
yarn add axios recharts react-leaflet leaflet
```

**Dependências:**
- **axios**: Cliente HTTP para fazer requisições à API
- **recharts**: Biblioteca de gráficos React
- **react-leaflet**: Integração com mapas Leaflet
- **leaflet**: Biblioteca de mapas

## 🔧 Configuração da API

### Variáveis de Ambiente

Crie um arquivo `.env.local` na raiz do seu projeto React:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_TIMEOUT=30000
```

### Serviço API (apiService.js)

Crie um arquivo `src/services/apiService.js`:

```javascript
import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const TIMEOUT = parseInt(process.env.NEXT_PUBLIC_API_TIMEOUT) || 30000;

const apiClient = axios.create({
  baseURL: API_URL,
  timeout: TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para tratamento de erros
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('Erro na API:', error);
    throw error;
  }
);

export const accidentsAPI = {
  // Estatísticas gerais
  getStats: () => apiClient.get('/api/accidents/stats'),
  
  // Acidentes por estado
  getByState: () => apiClient.get('/api/accidents/by-state'),
  
  // Acidentes por tipo
  getByType: () => apiClient.get('/api/accidents/by-type'),
  
  // Acidentes por condição meteorológica
  getByWeather: () => apiClient.get('/api/accidents/by-weather'),
  
  // Acidentes por hora
  getByHour: () => apiClient.get('/api/accidents/by-hour'),
  
  // Acidentes por dia da semana
  getByDayWeek: () => apiClient.get('/api/accidents/by-day-week'),
  
  // Dados para mapa de calor
  getHeatmapData: (limit = 10000) => 
    apiClient.get('/api/accidents/heatmap', { params: { limit } }),
  
  // Municípios críticos
  getTopMunicipalities: (limit = 20) => 
    apiClient.get('/api/accidents/top-municipalities', { params: { limit } }),
  
  // Busca com filtros
  search: (filters) => 
    apiClient.get('/api/accidents/search', { params: filters }),
  
  // Estatísticas por ano
  getYearStats: (year) => 
    apiClient.get(`/api/accidents/year-stats/${year}`),
};

export default apiClient;
```

## 📊 Componentes React

### 1. Componente de Estatísticas Gerais

`src/components/AccidentsStats.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { accidentsAPI } from '@/services/apiService';

export default function AccidentsStats() {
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
    <div className="stats-container">
      <h2>Estatísticas de Acidentes</h2>
      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total de Acidentes</h3>
          <p className="stat-value">{stats?.total_acidentes?.toLocaleString()}</p>
        </div>
        <div className="stat-card">
          <h3>Estados Afetados</h3>
          <p className="stat-value">{stats?.estados_disponiveis?.length}</p>
        </div>
        <div className="stat-card">
          <h3>Municípios</h3>
          <p className="stat-value">{stats?.municipios_total?.toLocaleString()}</p>
        </div>
        <div className="stat-card">
          <h3>Tipos de Acidentes</h3>
          <p className="stat-value">{stats?.tipos_acidente?.length}</p>
        </div>
      </div>
    </div>
  );
}
```

### 2. Gráfico de Acidentes por Estado

`src/components/AccidentsByState.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { accidentsAPI } from '@/services/apiService';

export default function AccidentsByState() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await accidentsAPI.getByState();
        setData(response.data.data);
      } catch (error) {
        console.error('Erro ao buscar dados:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Carregando gráfico...</div>;

  return (
    <div className="chart-container">
      <h2>Acidentes por Estado</h2>
      <ResponsiveContainer width="100%" height={400}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="uf" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="total" fill="#8884d8" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
```

### 3. Gráfico de Acidentes por Hora

`src/components/AccidentsByHour.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { accidentsAPI } from '@/services/apiService';

export default function AccidentsByHour() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await accidentsAPI.getByHour();
        // Renomear 'hora' para 'hora' e 'total' para 'Acidentes'
        const formattedData = response.data.data.map(item => ({
          hora: `${item.hora}:00`,
          Acidentes: item.total
        }));
        setData(formattedData);
      } catch (error) {
        console.error('Erro ao buscar dados:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Carregando gráfico...</div>;

  return (
    <div className="chart-container">
      <h2>Acidentes por Hora do Dia</h2>
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="hora" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="Acidentes" stroke="#82ca9d" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
```

### 4. Gráfico de Acidentes por Tipo

`src/components/AccidentsByType.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { PieChart, Pie, Cell, Legend, Tooltip, ResponsiveContainer } from 'recharts';
import { accidentsAPI } from '@/services/apiService';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#FF6B9D', '#C44569', '#A8E6CF'];

export default function AccidentsByType() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await accidentsAPI.getByType();
        // Pegar apenas os top 7 tipos
        const topData = response.data.data.slice(0, 7).map(item => ({
          name: item.tipo_acidente,
          value: item.total
        }));
        setData(topData);
      } catch (error) {
        console.error('Erro ao buscar dados:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Carregando gráfico...</div>;

  return (
    <div className="chart-container">
      <h2>Top 7 Tipos de Acidentes</h2>
      <ResponsiveContainer width="100%" height={400}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            labelLine={false}
            label={({ name, value }) => `${name}: ${value}`}
            outerRadius={80}
            fill="#8884d8"
            dataKey="value"
          >
            {data.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
```

### 5. Tabela de Municípios Críticos

`src/components/TopMunicipalities.jsx`:

```javascript
import { useEffect, useState } from 'react';
import { accidentsAPI } from '@/services/apiService';

export default function TopMunicipalities() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await accidentsAPI.getTopMunicipalities(20);
        setData(response.data.data);
      } catch (error) {
        console.error('Erro ao buscar dados:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Carregando...</div>;

  return (
    <div className="table-container">
      <h2>Top 20 Municípios com Mais Acidentes</h2>
      <table className="municipalities-table">
        <thead>
          <tr>
            <th>Posição</th>
            <th>Município</th>
            <th>Estado</th>
            <th>Total de Acidentes</th>
          </tr>
        </thead>
        <tbody>
          {data.map((item, index) => (
            <tr key={index}>
              <td>{index + 1}</td>
              <td>{item.municipio}</td>
              <td>{item.uf}</td>
              <td>{item.total.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
```

## 🎨 CSS Básico

Adicione ao seu arquivo CSS:

```css
.stats-container {
  padding: 20px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.stat-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  margin-top: 10px;
}

.chart-container {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  margin: 20px 0;
}

.table-container {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  margin: 20px 0;
  overflow-x: auto;
}

.municipalities-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 20px;
}

.municipalities-table th,
.municipalities-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #ddd;
}

.municipalities-table th {
  background-color: #f5f5f5;
  font-weight: bold;
}

.municipalities-table tr:hover {
  background-color: #f9f9f9;
}
```

## 🚀 Página de Dashboard Completa

`src/app/dashboard/page.js`:

```javascript
import AccidentsStats from '@/components/AccidentsStats';
import AccidentsByState from '@/components/AccidentsByState';
import AccidentsByHour from '@/components/AccidentsByHour';
import AccidentsByType from '@/components/AccidentsByType';
import TopMunicipalities from '@/components/TopMunicipalities';

export default function DashboardPage() {
  return (
    <div className="dashboard-container">
      <h1>Dashboard de Acidentes de Trânsito</h1>
      
      <AccidentsStats />
      
      <div className="dashboard-grid">
        <div className="dashboard-item">
          <AccidentsByState />
        </div>
        
        <div className="dashboard-item">
          <AccidentsByHour />
        </div>
        
        <div className="dashboard-item">
          <AccidentsByType />
        </div>
      </div>
      
      <TopMunicipalities />
    </div>
  );
}
```

## 🔄 Tratamento de Erros e Loading

Exemplo de componente com melhor tratamento de erros:

```javascript
import { useEffect, useState } from 'react';

export default function SafeComponent({ fetchFunction, renderContent }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const response = await fetchFunction();
        setData(response.data.data);
        setError(null);
      } catch (err) {
        setError(err.message || 'Erro ao carregar dados');
        console.error('Erro:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [fetchFunction]);

  if (loading) {
    return <div className="loading">Carregando dados...</div>;
  }

  if (error) {
    return (
      <div className="error">
        <p>Erro ao carregar dados: {error}</p>
        <p>Verifique se a API está rodando em {process.env.NEXT_PUBLIC_API_URL}</p>
      </div>
    );
  }

  return renderContent(data);
}
```

## 🌐 CORS e Desenvolvimento Local

Se encontrar erros de CORS durante o desenvolvimento, certifique-se de que:

1. A API está rodando em `http://localhost:8000`
2. O arquivo `.env` da API contém:
   ```env
   CORS_ORIGINS=["http://localhost:3000", "http://localhost:3001"]
   ```
3. Reinicie a API após alterar as configurações

## 📝 Checklist de Integração

- [ ] Instalar dependências (axios, recharts)
- [ ] Criar arquivo `.env.local` com `NEXT_PUBLIC_API_URL`
- [ ] Criar arquivo `src/services/apiService.js`
- [ ] Criar componentes React para cada visualização
- [ ] Adicionar CSS para estilização
- [ ] Testar cada endpoint da API
- [ ] Implementar tratamento de erros
- [ ] Adicionar loading states
- [ ] Testar CORS
- [ ] Deploy da API e React

## 🆘 Troubleshooting

### Erro: "Cannot reach API"
- Verifique se a API está rodando: `curl http://localhost:8000/health`
- Verifique o valor de `NEXT_PUBLIC_API_URL`

### Erro: "CORS error"
- Adicione a origem do React em `CORS_ORIGINS` na API
- Reinicie a API

### Dados não aparecem
- Abra o DevTools (F12) e verifique a aba Network
- Verifique se a requisição retorna status 200
- Verifique o console para mensagens de erro

## 📚 Referências

- [Documentação Recharts](https://recharts.org/)
- [Documentação Axios](https://axios-http.com/)
- [Documentação Next.js](https://nextjs.org/docs)
- [Documentação FastAPI](https://fastapi.tiangolo.com/)

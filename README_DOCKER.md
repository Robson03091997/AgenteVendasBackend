# 🐳 Agente de Vendas - Guia Docker

Este guia explica como executar o Agente de Vendas usando Docker e Docker Compose.

## 📋 Pré-requisitos

- Docker instalado ([Download Docker](https://www.docker.com/get-started))
- Docker Compose instalado (geralmente vem com Docker Desktop)
- Chave da API Gemini (obtenha em [Google AI Studio](https://aistudio.google.com/))

## 🚀 Início Rápido

### 1. Configurar Variável de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
GEMINI_API_KEY=sua_chave_aqui
```

Ou exporte a variável de ambiente:

```bash
# Windows PowerShell
$env:GEMINI_API_KEY="sua_chave_aqui"

# Linux/Mac
export GEMINI_API_KEY="sua_chave_aqui"
```

### 2. Construir e Iniciar o Container

```bash
docker-compose up --build
```

O `--build` força a reconstrução da imagem na primeira execução.

### 3. Acessar a API

- **GraphQL Endpoint**: http://localhost:8000/graphql
- **Health Check**: http://localhost:8000/health
- **Documentação**: http://localhost:8000/docs

## 📝 Comandos Úteis

### Executar em Background

```bash
docker-compose up -d
```

### Ver Logs

```bash
docker-compose logs -f
```

### Parar os Containers

```bash
docker-compose down
```

### Reconstruir após Mudanças no Código

```bash
docker-compose up --build
```

### Executar Comandos no Container

```bash
docker-compose exec agente-vendas bash
```

## 🧪 Testar a API

### Usando cURL

```bash
# Health check
curl http://localhost:8000/health

# GraphQL Query
curl -X POST http://localhost:8000/graphql \
  -H "Content-Type: application/json" \
  -d '{
    "query": "mutation { iniciarConversa(sessionId: \"teste-123\") { resposta status { temperatura } } }"
  }'
```

### Usando GraphQL Playground

1. Acesse http://localhost:8000/graphql no navegador
2. Use a interface interativa para testar queries e mutations

### Exemplo de Mutation

```graphql
mutation {
  iniciarConversa(
    sessionId: "sessao-teste"
    mensagemInicial: "Olá, quero aprender inglês"
  ) {
    resposta
    status {
      temperatura
      motivoTemperatura
      totalMensagens
    }
  }
}
```

## 🔧 Configuração Avançada

### Alterar Porta

Edite o `docker-compose.yml`:

```yaml
ports:
  - "8080:8000"  # Muda a porta externa para 8080
```

### Variáveis de Ambiente Adicionais

Adicione no `docker-compose.yml`:

```yaml
environment:
  - GEMINI_API_KEY=${GEMINI_API_KEY}
  - LOG_LEVEL=info
  - DEBUG=false
```

### Volumes para Desenvolvimento

O `docker-compose.yml` já inclui um volume para desenvolvimento:

```yaml
volumes:
  - ./app:/app/app
```

Isso permite que mudanças no código sejam refletidas sem reconstruir a imagem.

## 🐛 Solução de Problemas

### Container não inicia

```bash
# Ver logs detalhados
docker-compose logs agente-vendas

# Verificar se a porta está em uso
netstat -ano | findstr :8000  # Windows
lsof -i :8000  # Linux/Mac
```

### Erro de API Key

Certifique-se de que a variável `GEMINI_API_KEY` está configurada corretamente no `.env` ou como variável de ambiente.

### Erro de Permissão

No Linux/Mac, pode ser necessário usar `sudo`:

```bash
sudo docker-compose up
```

### Limpar Tudo e Recomeçar

```bash
# Remove containers, volumes e imagens
docker-compose down -v --rmi all

# Reconstruir do zero
docker-compose up --build
```

## 📊 Monitoramento

### Verificar Status dos Containers

```bash
docker-compose ps
```

### Estatísticas de Uso

```bash
docker stats agente-vendas-api
```

## 🚢 Produção

Para produção, considere:

1. **Usar variáveis de ambiente seguras** (não commit `.env`)
2. **Configurar HTTPS** (usar nginx como proxy reverso)
3. **Implementar rate limiting**
4. **Usar banco de dados** para persistir sessões (Redis/PostgreSQL)
5. **Configurar logs estruturados**
6. **Implementar health checks mais robustos**

## 📚 Recursos Adicionais

- [Documentação Docker](https://docs.docker.com/)
- [Documentação Docker Compose](https://docs.docker.com/compose/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Strawberry GraphQL](https://strawberry.rocks/)


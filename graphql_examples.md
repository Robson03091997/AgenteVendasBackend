# Exemplos de Uso da API GraphQL

## Endpoint

A API está disponível em: `http://localhost:8000/graphql`

## Exemplos de Queries e Mutations

### 1. Iniciar uma Conversa

```graphql
mutation {
  iniciarConversa(
    sessionId: "sessao-123"
    mensagemInicial: "Olá, vi o anúncio no Instagram."
  ) {
    resposta
    status {
      sessionId
      temperatura
      motivoTemperatura
      totalMensagens
    }
  }
}
```

**Nota:** No GraphQL, os campos são convertidos automaticamente de snake_case para camelCase. Use `sessionId` na query, mas o código Python usa `session_id`.

### 2. Enviar uma Mensagem

```graphql
mutation {
  enviarMensagem(
    input: {
      sessionId: "sessao-123"
      mensagem: "Quero aprender inglês para viajar"
    }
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

### 3. Verificar Status da Conversa

```graphql
query {
  status(sessionId: "sessao-123") {
    sessionId
    temperatura
    motivoTemperatura
    totalMensagens
  }
}
```

### 4. Obter Histórico Completo

```graphql
query {
  historico(sessionId: "sessao-123") {
    sessionId
    mensagens {
      role
      content
      timestamp
    }
    status {
      temperatura
      motivoTemperatura
      totalMensagens
    }
  }
}
```

## Usando cURL

### Iniciar Conversa

```bash
curl -X POST http://localhost:8000/graphql \
  -H "Content-Type: application/json" \
  -d '{
    "query": "mutation { iniciarConversa(sessionId: \"sessao-123\", mensagemInicial: \"Olá\") { resposta status { temperatura motivoTemperatura } } }"
  }'
```

### Enviar Mensagem

```bash
curl -X POST http://localhost:8000/graphql \
  -H "Content-Type: application/json" \
  -d '{
    "query": "mutation { enviarMensagem(input: { sessionId: \"sessao-123\", mensagem: \"Quero aprender inglês\" }) { resposta status { temperatura } } }"
  }'
```

## Usando Python (requests)

```python
import requests

url = "http://localhost:8000/graphql"

# Iniciar conversa
query = """
mutation {
  iniciarConversa(sessionId: "sessao-123") {
    resposta
    status {
      temperatura
      motivoTemperatura
    }
  }
}
"""

response = requests.post(url, json={"query": query})
print(response.json())
```

## Usando JavaScript (fetch)

```javascript
const query = `
  mutation {
    iniciarConversa(sessionId: "sessao-123") {
      resposta
      status {
        temperatura
        motivoTemperatura
      }
    }
  }
`;

fetch('http://localhost:8000/graphql', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ query })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

## Interface GraphQL Playground

Acesse `http://localhost:8000/graphql` no navegador para usar o GraphQL Playground interativo.


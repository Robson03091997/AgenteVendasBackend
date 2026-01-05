# 🔍 Diagnóstico do Chat

## Como verificar se está funcionando:

### 1. Verifique se o backend está rodando

Abra um terminal e execute:

```bash
python iniciar_chat.py
```

Ou inicie manualmente:

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 2. Verifique se o backend responde

Abra no navegador: http://localhost:8000/health

Deve retornar: `{"status": "healthy"}`

### 3. Teste a API GraphQL diretamente

Execute o script de teste:

```bash
python test_chat.py
```

### 4. Verifique os logs do backend

Quando você enviar uma mensagem no chat, você deve ver no terminal do backend:

```
[DEBUG] Iniciando conversa - sessionId: ...
[DEBUG] Agente obtido com sucesso
[DEBUG] Contexto atualizado
[DEBUG] Resposta gerada: ...
[DEBUG] Status obtido: ...
```

Se houver erros, você verá:

```
[ERROR] Erro ao processar mensagem: ...
[ERROR] Traceback: ...
```

### 5. Verifique o console do navegador

1. Abra o chat no navegador
2. Pressione F12 para abrir o DevTools
3. Vá na aba "Console"
4. Envie uma mensagem
5. Veja se há erros no console

### 6. Problemas comuns:

**Erro: "Failed to fetch"**

- O backend não está rodando
- A porta 8000 está ocupada
- Problema de CORS (mas já está configurado)

**Erro: "GraphQL error"**

- Verifique os logs do backend
- Pode ser problema com a API do Gemini
- Verifique se a chave da API está configurada

**Erro: "Network error"**

- Verifique se o backend está acessível
- Teste: http://localhost:8000/health

### 7. Teste manual da mutation

Você pode testar diretamente no GraphQL Playground:

1. Acesse: http://localhost:8000/graphql
2. Execute:

```graphql
mutation {
  iniciarConversa(sessionId: "test-123", mensagemInicial: "Olá") {
    resposta
    status {
      temperatura
      motivoTemperatura
    }
  }
}
```


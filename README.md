# 🤖 Agente de Vendas - Future English

Agente de vendas inteligente usando **Google Gemini** para agendar aulas experimentais de inglês.

## ✨ Características

- **Custo Zero para Testes**: Usa o plano gratuito do Google AI Studio
- **Análise de Temperatura em Tempo Real**: Classifica leads como QUENTE, MORNO ou FRIO
- **API GraphQL**: Interface moderna e flexível para integração
- **Docker Ready**: Containerizado e pronto para produção
- **Gestão Automática de Histórico**: O SDK do Gemini gerencia o contexto automaticamente

## 🎯 Modos de Uso

### 1. 🐳 Modo Docker (Recomendado)

A forma mais fácil de executar a aplicação:

```bash
# Configurar chave da API (criar arquivo .env)
echo "GEMINI_API_KEY=sua_chave_aqui" > .env

# Iniciar com Docker Compose
docker-compose up --build
```

A API estará disponível em:

- **GraphQL**: http://localhost:8000/graphql
- **Health Check**: http://localhost:8000/health
- **Documentação**: http://localhost:8000/docs

📖 Veja o [Guia Docker Completo](README_DOCKER.md) para mais detalhes.

### 2. 💻 Modo Terminal (CLI)

Para testar diretamente no terminal:

```bash
python agente_vendas_gemini.py
```

### 3. 🌐 Modo API GraphQL

Para usar como API GraphQL sem Docker:

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar servidor
python -m app.main
```

## 🚀 Configuração Rápida

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Obter Chave da API Gemini

1. Acesse [Google AI Studio](https://aistudio.google.com/)
2. Faça login com sua conta Google
3. Crie uma nova API Key
4. Copie a chave gerada

### 3. Configurar Chave da API

**Opção 1: Arquivo .env (Recomendado)**

```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite o arquivo .env e cole sua chave
GEMINI_API_KEY=sua_chave_aqui
```

**Opção 2: Variável de Ambiente**

```bash
# Windows (PowerShell)
$env:GEMINI_API_KEY="sua_chave_aqui"

# Linux/Mac
export GEMINI_API_KEY="sua_chave_aqui"
```

**Opção 3: Editar Diretamente**

Edite o arquivo `agente_vendas_gemini.py` e substitua `"SUA_CHAVE_GEMINI_AQUI"` pela sua chave.

### 4. Executar o Agente

```bash
python agente_vendas_gemini.py
```

## 💡 Como Usar

1. O agente iniciará automaticamente com uma mensagem simulada do lead
2. Digite suas respostas como se fosse um cliente interessado
3. Observe a análise de temperatura em tempo real após cada interação
4. Digite `sair` ou `exit` para encerrar

## 📊 Análise de Temperatura

O sistema classifica automaticamente o interesse do lead:

- **QUENTE** 🔴: Alto interesse, pronto para agendar
- **MORNO** 🟣: Interesse moderado, precisa de mais informações
- **FRIO** 🔵: Baixo interesse ou início da conversa

## 💰 Custos

- **Fase de Testes**: **R$ 0,00** (dentro dos limites do plano gratuito)
- **Produção**: Gemini 1.5 Flash é extremamente competitivo (~$0.075 por milhão de tokens)

## 🔧 Estrutura do Código

- `AgenteOrquestradorGemini`: Classe principal que gerencia a conversa e análise
- `analisar_temperatura()`: Método que classifica o interesse do lead
- `gerar_resposta()`: Método que gera a resposta do vendedor virtual

## 📝 Notas Técnicas

- **Modelo**: Gemini 1.5 Flash (rápido e eficiente)
- **Temperature do Vendedor**: 0.7 (criativo e natural)
- **Temperature do Orquestrador**: 0 (análise precisa e consistente)
- **Gestão de Histórico**: Automática via `start_chat()` do SDK

## 🆘 Solução de Problemas

**Erro: "API key not valid"**

- Verifique se a chave está correta
- Certifique-se de que copiou a chave completa

**Erro: "Rate limit exceeded"**

- Você excedeu o limite do plano gratuito
- Aguarde alguns minutos ou considere o plano pago

**Erro: "Module not found"**

- Execute: `pip install -r requirements.txt`

## 🔌 API GraphQL

### Endpoints Disponíveis

- **GraphQL Playground**: http://localhost:8000/graphql
- **Mutations**: `iniciarConversa`, `enviarMensagem`
- **Queries**: `status`, `historico`

### Exemplo de Uso

```graphql
mutation {
  iniciarConversa(
    sessionId: "sessao-123"
    mensagemInicial: "Olá, quero aprender inglês"
  ) {
    resposta
    status {
      temperatura
      motivoTemperatura
    }
  }
}
```

📖 Veja [graphql_examples.md](graphql_examples.md) para mais exemplos.

### Testar a API

```bash
# Instalar requests (se necessário)
pip install requests

# Executar testes
python test_graphql.py
```

## 📁 Estrutura do Projeto

```
AgenteVendas/
├── app/                    # Código da aplicação
│   ├── __init__.py
│   ├── main.py            # API FastAPI + GraphQL
│   ├── schema.py          # Schema GraphQL
│   └── agente.py          # Lógica do agente
├── agente_vendas_gemini.py # Script CLI (terminal)
├── Dockerfile              # Configuração Docker
├── docker-compose.yml      # Orquestração Docker
├── requirements.txt        # Dependências Python
├── test_graphql.py         # Script de testes
├── README.md               # Este arquivo
├── README_DOCKER.md        # Guia Docker
└── graphql_examples.md     # Exemplos GraphQL
```

## 📚 Próximos Passos

- [x] API GraphQL
- [x] Containerização Docker
- [ ] Integração com WhatsApp Business API
- [ ] Dashboard web para visualizar métricas
- [ ] Sistema de agendamento automático
- [ ] Integração com CRM
- [ ] Persistência de sessões (Redis/PostgreSQL)

## 📄 Licença

Este projeto é para uso interno da Future English.

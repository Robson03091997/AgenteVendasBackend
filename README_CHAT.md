# 💬 Chat WhatsApp - Simulador de Testes

Interface de chat que simula o WhatsApp para testar o agente de vendas da Future English.

## 🚀 Como Usar (Método Mais Fácil)

### Opção 1: Script Automático (Recomendado) ⭐

**Windows:**

- Clique duas vezes em `iniciar_chat.bat`
- O script iniciará tudo automaticamente e abrirá o navegador

**Linux/Mac ou Manual:**

```bash
python iniciar_chat.py
```

O script irá:

1. ✅ Iniciar o servidor backend na porta 8000
2. ✅ Iniciar um servidor HTTP para servir o HTML na porta 8080
3. ✅ Abrir o navegador automaticamente com o chat

### Opção 2: Manual (Passo a Passo)

#### 1. Inicie o backend

```bash
# No terminal, execute:
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

#### 2. Abra o arquivo HTML

Simplesmente abra o arquivo `chat_whatsapp.html` no seu navegador:

- **Windows**: Clique duas vezes no arquivo ou arraste para o navegador
- **Ou**: Abra o navegador e pressione `Ctrl+O` e selecione o arquivo

**⚠️ Nota:** Se abrir direto do arquivo, pode haver problemas de CORS. Use o script `iniciar_chat.py` para evitar isso.

### 3. Comece a conversar!

- Digite sua mensagem como se fosse um aluno interessado
- O agente responderá automaticamente
- A interface simula o WhatsApp real

## 🎨 Características

- ✅ Interface idêntica ao WhatsApp
- ✅ Mensagens com timestamps
- ✅ Indicador de digitação
- ✅ Status de mensagens (✓✓)
- ✅ Scroll automático
- ✅ Responsivo (funciona no celular)
- ✅ Integração completa com API GraphQL

## 🔧 Configuração

Se o backend estiver em outra porta ou URL, edite a linha no arquivo HTML:

```javascript
const GRAPHQL_ENDPOINT = "http://localhost:8000/graphql";
```

## 📱 Exemplos de Conversas para Testar

### Teste 1: Cliente Interessado (QUENTE)

```
Você: Olá, vi o anúncio no Instagram e quero aprender inglês para viajar
```

### Teste 2: Cliente Curioso (MORNO)

```
Você: Quanto custa o curso?
Você: Tem desconto?
```

### Teste 3: Cliente Indeciso (FRIO)

```
Você: Oi
Você: Só queria saber mais informações
```

## 🐛 Solução de Problemas

### Erro de CORS

Se aparecer erro de CORS, certifique-se de que o backend está permitindo requisições do navegador. O backend já está configurado para aceitar qualquer origem.

### Mensagens não aparecem

- Verifique se o backend está rodando na porta 8000
- Abra o console do navegador (F12) para ver erros
- Verifique se a URL da API está correta

### Backend não responde

- Verifique se o servidor está rodando: `http://localhost:8000/health`
- Teste a API diretamente: `http://localhost:8000/graphql`

## 📝 Notas

- Cada sessão de chat tem um ID único baseado no timestamp
- As mensagens são enviadas para a API GraphQL em tempo real
- A temperatura do lead é calculada automaticamente pelo backend
- Todas as respostas são geradas pelo Google Gemini

## 🎯 Próximos Passos

- [ ] Salvar histórico de conversas no banco de dados
- [ ] Adicionar suporte a mídia (imagens, áudios)
- [ ] Integração real com WhatsApp Business API
- [ ] Dashboard para visualizar conversas


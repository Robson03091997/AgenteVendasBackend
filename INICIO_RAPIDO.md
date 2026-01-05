# 🚀 Início Rápido - Chat WhatsApp

## Para usar o chat, siga estes passos simples:

### 1️⃣ Instale as dependências (se ainda não instalou)

```bash
pip install -r requirements.txt
```

### 2️⃣ Configure a chave da API Gemini (opcional)

Se você já tem uma chave configurada no código, pode pular este passo.

Caso contrário, crie um arquivo `.env` na raiz do projeto:

```
GEMINI_API_KEY=sua_chave_aqui
```

Ou configure como variável de ambiente no PowerShell:

```powershell
$env:GEMINI_API_KEY="sua_chave_aqui"
```

### 3️⃣ Inicie o chat

**Windows (mais fácil):**

- Clique duas vezes em `iniciar_chat.bat`

**Ou no terminal:**

```bash
python iniciar_chat.py
```

### 4️⃣ Use o chat!

- O navegador abrirá automaticamente
- Digite suas mensagens como se fosse um cliente
- O agente responderá automaticamente

## 🛑 Para parar

Pressione `Ctrl+C` no terminal onde o script está rodando.

## ❓ Problemas?

- **Erro de módulo não encontrado**: Execute `pip install -r requirements.txt`
- **Erro de porta em uso**: Feche outros programas usando as portas 8000 ou 8080
- **Chat não abre**: Verifique se o Python está instalado e no PATH


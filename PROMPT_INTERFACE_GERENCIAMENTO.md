# 🎯 PROMPT: Interface de Gerenciamento - Agente de Vendas

## 📋 CONTEXTO DO PROJETO

Você precisa criar uma **interface web completa de gerenciamento** para o sistema de Agente de Vendas da Future English. Esta interface permitirá gerenciar planos de curso, cupons de desconto e visualizar métricas do sistema.

## 🛠️ STACK TECNOLÓGICA

- **Framework**: React 18+ com Vite
- **Linguagem**: TypeScript
- **Estilização**: Tailwind CSS (recomendado) ou Material-UI
- **Gerenciamento de Estado**: Context API ou Zustand
- **Cliente GraphQL**: Apollo Client ou urql
- **Roteamento**: React Router v6
- **Formulários**: React Hook Form + Zod (validação)
- **Notificações**: React Hot Toast ou similar
- **Ícones**: React Icons ou Lucide React

## 🔌 INTEGRAÇÃO COM BACKEND

- **Endpoint GraphQL**: `http://localhost:8000/graphql`
- **Documento de Requisitos**: Consulte `REQUISITOS_BACKEND_GRAPHQL.md` para todas as queries, mutations e types
- **Autenticação**: JWT Token via header `Authorization: Bearer <token>`
- **CORS**: Backend já configurado para aceitar requisições do frontend

## 📁 ESTRUTURA DE ARQUIVOS

```
frontend/
├── src/
│   ├── components/
│   │   ├── auth/
│   │   │   ├── Login.tsx
│   │   │   └── ProtectedRoute.tsx
│   │   ├── planos/
│   │   │   ├── PlanoList.tsx
│   │   │   ├── PlanoForm.tsx
│   │   │   ├── PlanoCard.tsx
│   │   │   └── PlanoFilters.tsx
│   │   ├── cupons/
│   │   │   ├── CupomList.tsx
│   │   │   ├── CupomForm.tsx
│   │   │   ├── CupomCard.tsx
│   │   │   └── CupomFilters.tsx
│   │   ├── dashboard/
│   │   │   ├── DashboardStats.tsx
│   │   │   ├── AtividadesRecentes.tsx
│   │   │   └── CuponsExpirando.tsx
│   │   ├── layout/
│   │   │   ├── Header.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   └── Layout.tsx
│   │   └── ui/
│   │       ├── Button.tsx
│   │       ├── Input.tsx
│   │       ├── Select.tsx
│   │       ├── Modal.tsx
│   │       └── Toast.tsx
│   ├── pages/
│   │   ├── Login.tsx
│   │   ├── Dashboard.tsx
│   │   ├── Planos.tsx
│   │   ├── PlanosCreate.tsx
│   │   ├── PlanosEdit.tsx
│   │   ├── Cupons.tsx
│   │   ├── CuponsCreate.tsx
│   │   └── CuponsEdit.tsx
│   ├── graphql/
│   │   ├── queries/
│   │   │   ├── auth.queries.ts
│   │   │   ├── planos.queries.ts
│   │   │   ├── cupons.queries.ts
│   │   │   └── dashboard.queries.ts
│   │   ├── mutations/
│   │   │   ├── auth.mutations.ts
│   │   │   ├── planos.mutations.ts
│   │   │   └── cupons.mutations.ts
│   │   └── fragments/
│   │       ├── plano.fragments.ts
│   │       └── cupom.fragments.ts
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   ├── usePlanos.ts
│   │   ├── useCupons.ts
│   │   └── useDashboard.ts
│   ├── context/
│   │   └── AuthContext.tsx
│   ├── types/
│   │   └── index.ts
│   ├── utils/
│   │   ├── formatters.ts
│   │   ├── validators.ts
│   │   └── constants.ts
│   ├── App.tsx
│   └── main.tsx
├── public/
├── package.json
├── tsconfig.json
├── vite.config.ts
└── tailwind.config.js (se usar Tailwind)
```

## 🎨 FUNCIONALIDADES PRINCIPAIS

### 1. AUTENTICAÇÃO

#### Página de Login (`/login`)
- Formulário com email e senha
- Validação de campos
- Feedback visual de erro
- Redirecionamento após login bem-sucedido
- Armazenar token no localStorage
- Persistir sessão (verificar token ao carregar app)

#### Protected Routes
- Wrapper para rotas protegidas
- Redirecionar para `/login` se não autenticado
- Verificar token válido antes de renderizar

#### Context de Autenticação
- Gerenciar estado do usuário logado
- Funções: `login()`, `logout()`, `isAuthenticated`
- Hook `useAuth()` para acesso fácil

### 2. GERENCIAMENTO DE PLANOS

#### Lista de Planos (`/planos`)
- Tabela/cards com todos os planos
- Filtros:
  - Por nome (busca)
  - Por tipo (INDIVIDUAL/COMPARTILHADO)
  - Por status (ativo/inativo)
  - Por faixa etária
  - Por nível de inglês
- Ordenação (nome, valor, data)
- Paginação (se muitos resultados)
- Ações:
  - Criar novo plano
  - Editar plano
  - Deletar plano (com confirmação)
  - Toggle ativo/inativo
- Badges visuais:
  - Status (ativo/inativo)
  - Tipo de plano
  - Faixa etária
  - Nível de inglês

#### Formulário de Plano (`/planos/criar` e `/planos/editar/:id`)
- Campos do formulário:
  - **Nome** (texto, obrigatório, 3-100 caracteres)
  - **Tipo** (select: INDIVIDUAL/COMPARTILHADO)
  - **Número de pessoas por aula** (número, mínimo 1)
    - Se INDIVIDUAL: fixo em 1
    - Se COMPARTILHADO: mínimo 2
  - **Faixa etária** (select: CRIANCA, ADOLESCENTE, ADULTO, IDOSO, TODAS)
  - **Nível de inglês** (select: INICIANTE, BASICO, INTERMEDIARIO, AVANCADO, FLUENTE, TODOS)
  - **Valor mensal** (número, obrigatório, positivo)
  - **Valor anual** (número, obrigatório, positivo)
  - **Descrição** (textarea, opcional)
  - **Ativo** (checkbox, padrão: true)
- Validações:
  - Todos os campos obrigatórios preenchidos
  - Valores numéricos positivos
  - Número de pessoas compatível com tipo
  - Feedback visual de erros
- Preview do plano antes de salvar
- Botões: Salvar, Cancelar

### 3. GERENCIAMENTO DE CUPONS

#### Lista de Cupons (`/cupons`)
- Tabela/cards com todos os cupons
- Filtros:
  - Por código (busca)
  - Por tipo de desconto (PERCENTUAL/VALOR_FIXO)
  - Por status (ativo/inativo)
  - Por expiração (expirando em X dias)
- Status visual:
  - Ativo/Inativo
  - Válido/Expirado
  - Usos disponíveis (se limitado)
- Ações:
  - Criar novo cupom
  - Editar cupom
  - Deletar cupom (com confirmação)
  - Toggle ativo/inativo
  - Validar cupom (testar código)

#### Formulário de Cupom (`/cupons/criar` e `/cupons/editar/:id`)
- Campos do formulário:
  - **Código** (texto, obrigatório, 3-20 caracteres, maiúsculas, único)
  - **Tipo de desconto** (select: PERCENTUAL/VALOR_FIXO)
  - **Valor do desconto** (número, obrigatório)
    - Se PERCENTUAL: 0-100
    - Se VALOR_FIXO: positivo
  - **Valor mínimo** (número, obrigatório, >= 0)
  - **Valor máximo** (número, opcional, > 0 se informado)
  - **Usos máximos** (número, opcional, null = ilimitado)
  - **Válido de** (date picker, obrigatório)
  - **Válido até** (date picker, obrigatório, > válido de)
  - **Aplicável a** (select: TODOS_PLANOS/PLANO_ESPECIFICO/CATEGORIA)
  - **Planos IDs** (multi-select, se aplicável a planos específicos)
  - **Ativo** (checkbox, padrão: true)
- Validações:
  - Código único (verificar no backend)
  - Datas válidas
  - Valores compatíveis com tipo
  - Valor máximo não excede valor mínimo
- Preview do desconto aplicado
- Exemplo de uso do cupom
- Botões: Salvar, Cancelar

### 4. DASHBOARD (`/dashboard`)

#### Estatísticas Principais
- Cards com métricas:
  - **Planos Ativos** (número)
  - **Cupons Ativos** (número)
  - **Cupons Expirando** (número, próximos 7 dias)
  - **Taxa de Uso** (percentual)

#### Atividades Recentes
- Lista de atividades recentes do sistema
- Formato: "Texto da atividade" - "há X tempo"
- Limite configurável (padrão: 5)

#### Cupons Expirando
- Lista de cupons que expiram em breve
- Mostrar código, data de expiração, usos
- Alertas visuais para cupons próximos do vencimento

#### Gráficos (Opcional, mas recomendado)
- Gráfico de planos por tipo
- Gráfico de cupons por status
- Gráfico de uso de cupons ao longo do tempo

### 5. LAYOUT E NAVEGAÇÃO

#### Header
- Logo da Future English
- Menu de navegação
- Informações do usuário logado
- Botão de logout

#### Sidebar (se usar layout com sidebar)
- Links de navegação:
  - Dashboard
  - Planos
  - Cupons
- Indicador de página ativa
- Responsivo (colapsável em mobile)

#### Layout Responsivo
- Mobile-first design
- Breakpoints:
  - Mobile: < 640px
  - Tablet: 640px - 1024px
  - Desktop: > 1024px

## 🎯 REGRAS DE NEGÓCIO A IMPLEMENTAR

### Planos
1. Plano INDIVIDUAL sempre tem `numeroPessoasPorAula = 1`
2. Plano COMPARTILHADO sempre tem `numeroPessoasPorAula >= 2`
3. Valores devem ser sempre positivos
4. Ao deletar plano, verificar se não está sendo usado por cupons

### Cupons
1. Código deve ser único (verificar no backend)
2. Código apenas letras maiúsculas e números
3. Desconto percentual: máximo 100%
4. `validoAte` deve ser posterior a `validoDe`
5. Se `usosMaximos` não informado, cupom é ilimitado
6. Não permitir criar cupom expirado
7. Validar cupom antes de aplicar (verificar datas, usos, ativo)

### Validações de Formulário
- Usar Zod para schema de validação
- Validação em tempo real (onChange)
- Mensagens de erro claras e específicas
- Desabilitar submit se formulário inválido

## 🎨 DESIGN E UX

### Cores e Estilo
- Tema profissional e moderno
- Cores da marca Future English (se disponíveis)
- Modo claro/escuro (opcional, mas recomendado)
- Consistência visual em todos os componentes

### Feedback Visual
- Loading states em todas as operações assíncronas
- Toasts/notifications para sucesso/erro
- Confirmação para ações destrutivas (deletar)
- Skeletons durante carregamento
- Estados vazios (quando não há dados)

### Acessibilidade
- Labels descritivos em formulários
- Contraste adequado de cores
- Navegação por teclado
- ARIA labels onde necessário

## 📦 DEPENDÊNCIAS SUGERIDAS

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "@apollo/client": "^3.8.0",
    "graphql": "^16.8.0",
    "react-hook-form": "^7.48.0",
    "zod": "^3.22.0",
    "@hookform/resolvers": "^3.3.0",
    "tailwindcss": "^3.3.0",
    "react-hot-toast": "^2.4.0",
    "date-fns": "^2.30.0",
    "lucide-react": "^0.294.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.0",
    "@types/react-dom": "^18.2.0",
    "@vitejs/plugin-react": "^4.2.0",
    "typescript": "^5.2.0",
    "vite": "^5.0.0"
  }
}
```

## 🚀 INSTRUÇÕES DE IMPLEMENTAÇÃO

1. **Inicializar projeto Vite**
   ```bash
   npm create vite@latest frontend -- --template react-ts
   cd frontend
   npm install
   ```

2. **Configurar Apollo Client**
   - Criar cliente GraphQL
   - Configurar link de autenticação
   - Configurar cache

3. **Criar estrutura de pastas** conforme especificado acima

4. **Implementar autenticação primeiro**
   - Context de auth
   - Página de login
   - Protected routes

5. **Implementar gerenciamento de planos**
   - Queries e mutations GraphQL
   - Lista de planos
   - Formulário de criação/edição

6. **Implementar gerenciamento de cupons**
   - Queries e mutations GraphQL
   - Lista de cupons
   - Formulário de criação/edição

7. **Implementar dashboard**
   - Queries de estatísticas
   - Componentes de visualização

8. **Adicionar validações e tratamento de erros**

9. **Testar todas as funcionalidades**

10. **Otimizar e refinar UX**

## ✅ CHECKLIST DE ENTREGA

- [ ] Autenticação funcionando (login, logout, proteção de rotas)
- [ ] Lista de planos com filtros e busca
- [ ] CRUD completo de planos (criar, editar, deletar, toggle)
- [ ] Lista de cupons com filtros e busca
- [ ] CRUD completo de cupons (criar, editar, deletar, toggle)
- [ ] Dashboard com estatísticas
- [ ] Validações de formulário funcionando
- [ ] Tratamento de erros
- [ ] Loading states
- [ ] Notificações de sucesso/erro
- [ ] Layout responsivo
- [ ] Código TypeScript sem erros
- [ ] Documentação básica no README

## 📝 NOTAS IMPORTANTES

1. **Backend em desenvolvimento**: O backend pode não estar 100% pronto. Implemente a interface assumindo que o schema GraphQL será exatamente como especificado em `REQUISITOS_BACKEND_GRAPHQL.md`

2. **Armazenamento temporário**: Por enquanto, o backend usa armazenamento em memória. Isso significa que dados serão perdidos ao reiniciar o servidor.

3. **Autenticação**: Implemente a estrutura completa, mas pode usar credenciais mockadas temporariamente se o backend ainda não tiver autenticação real.

4. **Tratamento de erros**: Sempre trate erros de rede, validação e autenticação de forma amigável ao usuário.

5. **Performance**: Use React.memo, useMemo e useCallback onde apropriado para otimizar renderizações.

6. **Código limpo**: Siga boas práticas de React, TypeScript e GraphQL. Código bem organizado e comentado.

## 🎯 OBJETIVO FINAL

Criar uma interface moderna, intuitiva e completa que permita gerenciar facilmente os planos e cupons do sistema de vendas, com excelente experiência do usuário e código de qualidade profissional.

---

**Boa sorte! 🚀**


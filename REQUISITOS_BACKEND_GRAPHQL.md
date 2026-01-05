================================================================================
REQUISITOS BACKEND GRAPHQL
Interface de Gerenciamento - Agente Vendas
================================================================================

Este documento contém todas as queries, mutations e types que o backend
precisa implementar para o frontend funcionar corretamente.

Endpoint esperado: http://localhost:8000/graphql

================================================================================ 1. ENUMS
================================================================================

enum TipoPlano {
INDIVIDUAL
COMPARTILHADO
}

enum FormaPagamento {
MENSAL
ANUAL
}

enum FaixaEtaria {
CRIANCA
ADOLESCENTE
ADULTO
IDOSO
TODAS
}

enum NivelIngles {
INICIANTE
BASICO
INTERMEDIARIO
AVANCADO
FLUENTE
TODOS
}

enum TipoDesconto {
PERCENTUAL
VALOR_FIXO
}

enum AplicavelA {
TODOS_PLANOS
PLANO_ESPECIFICO
CATEGORIA
}

================================================================================ 2. TYPES
================================================================================

type Plano {
id: ID!
nome: String!
tipo: TipoPlano!
numeroPessoasPorAula: Int!
formaPagamento: FormaPagamento!
faixaEtaria: FaixaEtaria!
nivelIngles: NivelIngles!
valorMensal: Float!
valorAnual: Float!
ativo: Boolean!
descricao: String
criadoEm: DateTime!
atualizadoEm: DateTime!
}

type Cupom {
id: ID!
codigo: String!
tipoDesconto: TipoDesconto!
valorDesconto: Float!
valorMinimo: Float!
valorMaximo: Float
usosMaximos: Int
usosAtuais: Int!
validoDe: Date!
validoAte: Date!
ativo: Boolean!
aplicavelA: AplicavelA!
planosIds: [ID!]
criadoEm: DateTime!
atualizadoEm: DateTime!
}

type Usuario {
id: ID!
email: String!
nome: String!
}

type AuthPayload {
token: String!
user: Usuario!
}

type DashboardStats {
planosAtivos: Int!
cuponsAtivos: Int!
cuponsExpirando: Int!
taxaUso: Float!
}

type Atividade {
texto: String!
tempo: String!
criadoEm: DateTime!
}

================================================================================ 3. INPUTS
================================================================================

input PlanoInput {
nome: String!
tipo: TipoPlano!
numeroPessoasPorAula: Int!
faixaEtaria: FaixaEtaria!
nivelIngles: NivelIngles!
valorMensal: Float!
valorAnual: Float!
descricao: String
ativo: Boolean
}

input PlanoUpdateInput {
nome: String
tipo: TipoPlano
numeroPessoasPorAula: Int
faixaEtaria: FaixaEtaria
nivelIngles: NivelIngles
valorMensal: Float
valorAnual: Float
descricao: String
ativo: Boolean
}

input CupomInput {
codigo: String!
tipoDesconto: TipoDesconto!
valorDesconto: Float!
valorMinimo: Float!
valorMaximo: Float
usosMaximos: Int
validoDe: Date!
validoAte: Date!
aplicavelA: AplicavelA!
planosIds: [ID!]
ativo: Boolean
}

input CupomUpdateInput {
codigo: String
tipoDesconto: TipoDesconto
valorDesconto: Float
valorMinimo: Float
valorMaximo: Float
usosMaximos: Int
validoDe: Date
validoAte: Date
aplicavelA: AplicavelA
planosIds: [ID!]
ativo: Boolean
}

input LoginInput {
email: String!
senha: String!
}

input PlanoFiltro {
nome: String
tipo: TipoPlano
ativo: Boolean
faixaEtaria: FaixaEtaria
nivelIngles: NivelIngles
}

input CupomFiltro {
codigo: String
tipoDesconto: TipoDesconto
ativo: Boolean
expirando: Boolean
}

================================================================================ 4. QUERIES
================================================================================

type Query {

# Autenticação

me: Usuario

# Planos

planos(filtro: PlanoFiltro): [Plano!]!
plano(id: ID!): Plano

# Cupons

cupons(filtro: CupomFiltro): [Cupom!]!
cupom(id: ID!): Cupom
validarCupom(codigo: String!): Cupom

# Dashboard

dashboardStats: DashboardStats!
atividadesRecentes(limite: Int): [Atividade!]!
cuponsExpirando(dias: Int): [Cupom!]!
}

================================================================================ 5. MUTATIONS
================================================================================

type Mutation {

# Autenticação

login(input: LoginInput!): AuthPayload!
logout: Boolean!

# Planos

criarPlano(input: PlanoInput!): Plano!
atualizarPlano(id: ID!, input: PlanoUpdateInput!): Plano!
deletarPlano(id: ID!): Boolean!
togglePlanoAtivo(id: ID!): Plano!

# Cupons

criarCupom(input: CupomInput!): Cupom!
atualizarCupom(id: ID!, input: CupomUpdateInput!): Cupom!
deletarCupom(id: ID!): Boolean!
toggleCupomAtivo(id: ID!): Cupom!
}

================================================================================ 6. EXEMPLOS DE USO NO FRONTEND
================================================================================

---

## AUTENTICAÇÃO

# Login

mutation Login($input: LoginInput!) {
login(input: $input) {
token
user {
id
email
nome
}
}
}

# Variáveis:

{
"input": {
"email": "admin@teste.com",
"senha": "123456"
}
}

# Verificar usuário logado

query Me {
me {
id
email
nome
}
}

---

## PLANOS

# Listar planos

query ListarPlanos($filtro: PlanoFiltro) {
planos(filtro: $filtro) {
id
nome
tipo
numeroPessoasPorAula
faixaEtaria
nivelIngles
valorMensal
valorAnual
ativo
descricao
criadoEm
atualizadoEm
}
}

# Variáveis (filtro opcional):

{
"filtro": {
"tipo": "INDIVIDUAL",
"ativo": true
}
}

# Buscar plano por ID

query BuscarPlano($id: ID!) {
plano(id: $id) {
id
nome
tipo
numeroPessoasPorAula
faixaEtaria
nivelIngles
valorMensal
valorAnual
ativo
descricao
}
}

# Criar plano

mutation CriarPlano($input: PlanoInput!) {
criarPlano(input: $input) {
id
nome
}
}

# Variáveis:

{
"input": {
"nome": "Plano Premium",
"tipo": "INDIVIDUAL",
"numeroPessoasPorAula": 1,
"faixaEtaria": "ADULTO",
"nivelIngles": "TODOS",
"valorMensal": 299.00,
"valorAnual": 2990.00,
"descricao": "Plano completo individual",
"ativo": true
}
}

# Atualizar plano

mutation AtualizarPlano($id: ID!, $input: PlanoUpdateInput!) {
atualizarPlano(id: $id, input: $input) {
id
nome
ativo
}
}

# Deletar plano

mutation DeletarPlano($id: ID!) {
deletarPlano(id: $id)
}

# Toggle ativo/inativo

mutation TogglePlanoAtivo($id: ID!) {
togglePlanoAtivo(id: $id) {
id
ativo
}
}

---

## CUPONS

# Listar cupons

query ListarCupons($filtro: CupomFiltro) {
cupons(filtro: $filtro) {
id
codigo
tipoDesconto
valorDesconto
valorMinimo
valorMaximo
usosMaximos
usosAtuais
validoDe
validoAte
ativo
aplicavelA
planosIds
}
}

# Buscar cupom por ID

query BuscarCupom($id: ID!) {
cupom(id: $id) {
id
codigo
tipoDesconto
valorDesconto
valorMinimo
valorMaximo
usosMaximos
usosAtuais
validoDe
validoAte
ativo
aplicavelA
planosIds
}
}

# Validar cupom por código

query ValidarCupom($codigo: String!) {
validarCupom(codigo: $codigo) {
id
codigo
tipoDesconto
valorDesconto
ativo
validoAte
}
}

# Criar cupom

mutation CriarCupom($input: CupomInput!) {
criarCupom(input: $input) {
id
codigo
}
}

# Variáveis:

{
"input": {
"codigo": "DESC20",
"tipoDesconto": "PERCENTUAL",
"valorDesconto": 20,
"valorMinimo": 100.00,
"valorMaximo": 50.00,
"usosMaximos": 100,
"validoDe": "2024-12-01",
"validoAte": "2024-12-31",
"aplicavelA": "TODOS_PLANOS",
"ativo": true
}
}

# Atualizar cupom

mutation AtualizarCupom($id: ID!, $input: CupomUpdateInput!) {
atualizarCupom(id: $id, input: $input) {
id
codigo
ativo
}
}

# Deletar cupom

mutation DeletarCupom($id: ID!) {
deletarCupom(id: $id)
}

# Toggle ativo/inativo

mutation ToggleCupomAtivo($id: ID!) {
toggleCupomAtivo(id: $id) {
id
ativo
}
}

---

## DASHBOARD

# Stats do dashboard

query DashboardStats {
dashboardStats {
planosAtivos
cuponsAtivos
cuponsExpirando
taxaUso
}
}

# Atividades recentes

query AtividadesRecentes {
atividadesRecentes(limite: 5) {
texto
tempo
criadoEm
}
}

# Cupons expirando em X dias

query CuponsExpirando {
cuponsExpirando(dias: 7) {
id
codigo
validoAte
usosAtuais
usosMaximos
}
}

================================================================================ 7. AUTENTICAÇÃO
================================================================================

O frontend espera:

1. Token JWT retornado no login
2. Header Authorization: Bearer {token} em todas as requisições autenticadas
3. Endpoint GraphQL: http://localhost:8000/graphql

Fluxo de autenticação:

1. Usuário faz login -> recebe token JWT
2. Token é armazenado no localStorage
3. Todas as requisições subsequentes incluem o header:
   Authorization: Bearer <token>

================================================================================ 8. VALIDAÇÕES ESPERADAS
================================================================================

PLANOS:

- nome: 3-100 caracteres, obrigatório
- tipo: INDIVIDUAL ou COMPARTILHADO, obrigatório
- numeroPessoasPorAula: 1 para INDIVIDUAL, 2+ para COMPARTILHADO
- valorMensal: número positivo, obrigatório
- valorAnual: número positivo, obrigatório
- faixaEtaria: um dos valores do enum, obrigatório
- nivelIngles: um dos valores do enum, obrigatório

CUPONS:

- codigo: único, 3-20 caracteres, apenas letras maiúsculas e números
- tipoDesconto: PERCENTUAL ou VALOR_FIXO, obrigatório
- valorDesconto: se PERCENTUAL, máximo 100; se VALOR_FIXO, positivo
- validoAte: deve ser posterior a validoDe
- valorMinimo: >= 0
- valorMaximo: opcional, se informado deve ser > 0

================================================================================ 9. RESUMO DAS OPERAÇÕES
================================================================================

+-------------+------------------------------------------+------------------------+
| Recurso | Queries | Mutations |
+-------------+------------------------------------------+------------------------+
| Auth | me | login, logout |
+-------------+------------------------------------------+------------------------+
| Planos | planos, plano | criarPlano, |
| | | atualizarPlano, |
| | | deletarPlano, |
| | | togglePlanoAtivo |
+-------------+------------------------------------------+------------------------+
| Cupons | cupons, cupom, validarCupom | criarCupom, |
| | | atualizarCupom, |
| | | deletarCupom, |
| | | toggleCupomAtivo |
+-------------+------------------------------------------+------------------------+
| Dashboard | dashboardStats, atividadesRecentes, | - |
| | cuponsExpirando | |
+-------------+------------------------------------------+------------------------+

================================================================================ 10. CORS
================================================================================

O backend precisa permitir CORS para:

- Origin: http://localhost:5173 e http://localhost:5174
- Methods: GET, POST, OPTIONS
- Headers: Content-Type, Authorization

================================================================================

Quando o backend estiver pronto, avise para integrar as chamadas no frontend!

================================================================================

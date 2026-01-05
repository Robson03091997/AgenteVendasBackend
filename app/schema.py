"""
Schema GraphQL completo para o Agente de Vendas
Implementa todas as queries e mutations do REQUISITOS_BACKEND_GRAPHQL.md
"""
import strawberry
from strawberry.types import Info
from typing import List, Optional
from datetime import datetime, date
from enum import Enum

from app.models import (
    TipoPlano as TipoPlanoModel,
    FormaPagamento as FormaPagamentoModel,
    FaixaEtaria as FaixaEtariaModel,
    NivelIngles as NivelInglesModel,
    TipoDesconto as TipoDescontoModel,
    AplicavelA as AplicavelAModel,
    Plano as PlanoModel,
    Cupom as CupomModel,
    Usuario as UsuarioModel,
    Atividade as AtividadeModel,
)
from app.plano_service import plano_service
from app.cupom_service import cupom_service
from app.auth_service import auth_service
from app.agente import obter_ou_criar_agente


# ============================================================================
# ENUMS GraphQL
# ============================================================================

@strawberry.enum
class TipoPlano(Enum):
    INDIVIDUAL = "INDIVIDUAL"
    COMPARTILHADO = "COMPARTILHADO"


@strawberry.enum
class FormaPagamento(Enum):
    MENSAL = "MENSAL"
    ANUAL = "ANUAL"


@strawberry.enum
class FaixaEtaria(Enum):
    CRIANCA = "CRIANCA"
    ADOLESCENTE = "ADOLESCENTE"
    ADULTO = "ADULTO"
    IDOSO = "IDOSO"
    TODAS = "TODAS"


@strawberry.enum
class NivelIngles(Enum):
    INICIANTE = "INICIANTE"
    BASICO = "BASICO"
    INTERMEDIARIO = "INTERMEDIARIO"
    AVANCADO = "AVANCADO"
    FLUENTE = "FLUENTE"
    TODOS = "TODOS"


@strawberry.enum
class TipoDesconto(Enum):
    PERCENTUAL = "PERCENTUAL"
    VALOR_FIXO = "VALOR_FIXO"


@strawberry.enum
class AplicavelA(Enum):
    TODOS_PLANOS = "TODOS_PLANOS"
    PLANO_ESPECIFICO = "PLANO_ESPECIFICO"
    CATEGORIA = "CATEGORIA"


# ============================================================================
# TYPES GraphQL
# ============================================================================

@strawberry.type
class Plano:
    id: strawberry.ID
    nome: str
    tipo: TipoPlano
    numero_pessoas_por_aula: int
    forma_pagamento: FormaPagamento
    faixa_etaria: FaixaEtaria
    nivel_ingles: NivelIngles
    valor_mensal: float
    valor_anual: float
    ativo: bool
    descricao: Optional[str]
    criado_em: datetime
    atualizado_em: datetime

    @classmethod
    def from_model(cls, plano: PlanoModel) -> "Plano":
        return cls(
            id=strawberry.ID(plano.id),
            nome=plano.nome,
            tipo=TipoPlano(plano.tipo.value),
            numero_pessoas_por_aula=plano.numero_pessoas_por_aula,
            forma_pagamento=FormaPagamento(plano.forma_pagamento.value),
            faixa_etaria=FaixaEtaria(plano.faixa_etaria.value),
            nivel_ingles=NivelIngles(plano.nivel_ingles.value),
            valor_mensal=plano.valor_mensal,
            valor_anual=plano.valor_anual,
            ativo=plano.ativo,
            descricao=plano.descricao,
            criado_em=plano.criado_em,
            atualizado_em=plano.atualizado_em,
        )


@strawberry.type
class Cupom:
    id: strawberry.ID
    codigo: str
    tipo_desconto: TipoDesconto
    valor_desconto: float
    valor_minimo: float
    valor_maximo: Optional[float]
    usos_maximos: Optional[int]
    usos_atuais: int
    valido_de: date
    valido_ate: date
    ativo: bool
    aplicavel_a: AplicavelA
    planos_ids: Optional[List[strawberry.ID]]
    criado_em: datetime
    atualizado_em: datetime

    @classmethod
    def from_model(cls, cupom: CupomModel) -> "Cupom":
        return cls(
            id=strawberry.ID(cupom.id),
            codigo=cupom.codigo,
            tipo_desconto=TipoDesconto(cupom.tipo_desconto.value),
            valor_desconto=cupom.valor_desconto,
            valor_minimo=cupom.valor_minimo,
            valor_maximo=cupom.valor_maximo,
            usos_maximos=cupom.usos_maximos,
            usos_atuais=cupom.usos_atuais,
            valido_de=cupom.valido_de,
            valido_ate=cupom.valido_ate,
            ativo=cupom.ativo,
            aplicavel_a=AplicavelA(cupom.aplicavel_a.value),
            planos_ids=[strawberry.ID(pid) for pid in cupom.planos_ids] if cupom.planos_ids else None,
            criado_em=cupom.criado_em,
            atualizado_em=cupom.atualizado_em,
        )


@strawberry.type
class Usuario:
    id: strawberry.ID
    email: str
    nome: str

    @classmethod
    def from_model(cls, usuario: UsuarioModel) -> "Usuario":
        return cls(
            id=strawberry.ID(usuario.id),
            email=usuario.email,
            nome=usuario.nome,
        )


@strawberry.type
class AuthPayload:
    token: str
    user: Usuario


@strawberry.type
class DashboardStats:
    planos_ativos: int
    cupons_ativos: int
    cupons_expirando: int
    taxa_uso: float


@strawberry.type
class StatusConversa:
    temperatura: str
    motivo_temperatura: str


@strawberry.type
class RespostaConversa:
    resposta: str
    status: StatusConversa


@strawberry.type
class Atividade:
    texto: str
    tempo: str
    criado_em: datetime


# ============================================================================
# INPUTS GraphQL
# ============================================================================

@strawberry.input
class PlanoInput:
    nome: str
    tipo: TipoPlano
    numero_pessoas_por_aula: int
    faixa_etaria: FaixaEtaria
    nivel_ingles: NivelIngles
    valor_mensal: float
    valor_anual: float
    descricao: Optional[str] = None
    ativo: Optional[bool] = True


@strawberry.input
class PlanoUpdateInput:
    nome: Optional[str] = None
    tipo: Optional[TipoPlano] = None
    numero_pessoas_por_aula: Optional[int] = None
    faixa_etaria: Optional[FaixaEtaria] = None
    nivel_ingles: Optional[NivelIngles] = None
    valor_mensal: Optional[float] = None
    valor_anual: Optional[float] = None
    descricao: Optional[str] = None
    ativo: Optional[bool] = None


@strawberry.input
class CupomInput:
    codigo: str
    tipo_desconto: TipoDesconto
    valor_desconto: float
    valor_minimo: float
    valido_de: date
    valido_ate: date
    aplicavel_a: AplicavelA
    valor_maximo: Optional[float] = None
    usos_maximos: Optional[int] = None
    planos_ids: Optional[List[strawberry.ID]] = None
    ativo: Optional[bool] = True


@strawberry.input
class CupomUpdateInput:
    codigo: Optional[str] = None
    tipo_desconto: Optional[TipoDesconto] = None
    valor_desconto: Optional[float] = None
    valor_minimo: Optional[float] = None
    valor_maximo: Optional[float] = None
    usos_maximos: Optional[int] = None
    valido_de: Optional[date] = None
    valido_ate: Optional[date] = None
    aplicavel_a: Optional[AplicavelA] = None
    planos_ids: Optional[List[strawberry.ID]] = None
    ativo: Optional[bool] = None


@strawberry.input
class LoginInput:
    email: str
    senha: str


@strawberry.input
class EnviarMensagemInput:
    sessionId: str
    mensagem: str


@strawberry.input
class PlanoFiltro:
    nome: Optional[str] = None
    tipo: Optional[TipoPlano] = None
    ativo: Optional[bool] = None
    faixa_etaria: Optional[FaixaEtaria] = None
    nivel_ingles: Optional[NivelIngles] = None


@strawberry.input
class CupomFiltro:
    codigo: Optional[str] = None
    tipo_desconto: Optional[TipoDesconto] = None
    ativo: Optional[bool] = None
    expirando: Optional[bool] = None


# ============================================================================
# Conversores de Enum
# ============================================================================

def convert_tipo_plano(tipo: TipoPlano) -> TipoPlanoModel:
    return TipoPlanoModel(tipo.value)

def convert_faixa_etaria(faixa: FaixaEtaria) -> FaixaEtariaModel:
    return FaixaEtariaModel(faixa.value)

def convert_nivel_ingles(nivel: NivelIngles) -> NivelInglesModel:
    return NivelInglesModel(nivel.value)

def convert_tipo_desconto(tipo: TipoDesconto) -> TipoDescontoModel:
    return TipoDescontoModel(tipo.value)

def convert_aplicavel_a(aplicavel: AplicavelA) -> AplicavelAModel:
    return AplicavelAModel(aplicavel.value)


# ============================================================================
# Histórico de Atividades (em memória)
# ============================================================================

_atividades: List[AtividadeModel] = []

def registrar_atividade(texto: str):
    """Registra uma atividade no histórico"""
    from datetime import datetime
    agora = datetime.now()
    
    # Calcular tempo relativo
    tempo = "agora"
    _atividades.insert(0, AtividadeModel(texto=texto, tempo=tempo, criado_em=agora))
    
    # Manter apenas as últimas 100 atividades
    if len(_atividades) > 100:
        _atividades.pop()

def calcular_tempo_relativo(dt: datetime) -> str:
    """Calcula tempo relativo (há X minutos, etc)"""
    from datetime import datetime
    agora = datetime.now()
    diff = agora - dt
    
    segundos = diff.total_seconds()
    if segundos < 60:
        return "agora"
    elif segundos < 3600:
        minutos = int(segundos / 60)
        return f"há {minutos} min"
    elif segundos < 86400:
        horas = int(segundos / 3600)
        return f"há {horas}h"
    else:
        dias = int(segundos / 86400)
        return f"há {dias}d"


# ============================================================================
# QUERIES
# ============================================================================

@strawberry.type
class Query:
    """Queries GraphQL"""

    # --- Autenticação ---
    
    @strawberry.field
    def me(self, info: Info) -> Optional[Usuario]:
        """Retorna o usuário logado"""
        # Em produção, extrair token do header
        # Por enquanto, retornar None (não implementado completamente)
        request = info.context.get("request")
        if request:
            auth_header = request.headers.get("Authorization", "")
            if auth_header.startswith("Bearer "):
                token = auth_header[7:]
                usuario = auth_service.verificar_token(token)
                if usuario:
                    return Usuario.from_model(usuario)
        return None

    # --- Planos ---
    
    @strawberry.field
    def planos(self, filtro: Optional[PlanoFiltro] = None) -> List[Plano]:
        """Lista todos os planos com filtros opcionais"""
        tipo = None
        faixa_etaria = None
        nivel_ingles = None
        nome = None
        ativo = None
        
        if filtro:
            nome = filtro.nome
            ativo = filtro.ativo
            if filtro.tipo:
                tipo = convert_tipo_plano(filtro.tipo)
            if filtro.faixa_etaria:
                faixa_etaria = convert_faixa_etaria(filtro.faixa_etaria)
            if filtro.nivel_ingles:
                nivel_ingles = convert_nivel_ingles(filtro.nivel_ingles)
        
        planos = plano_service.listar(
            nome=nome,
            tipo=tipo,
            ativo=ativo,
            faixa_etaria=faixa_etaria,
            nivel_ingles=nivel_ingles,
        )
        
        return [Plano.from_model(p) for p in planos]

    @strawberry.field
    def plano(self, id: strawberry.ID) -> Optional[Plano]:
        """Obtém um plano pelo ID"""
        plano = plano_service.obter(str(id))
        return Plano.from_model(plano) if plano else None

    # --- Cupons ---
    
    @strawberry.field
    def cupons(self, filtro: Optional[CupomFiltro] = None) -> List[Cupom]:
        """Lista todos os cupons com filtros opcionais"""
        codigo = None
        tipo_desconto = None
        ativo = None
        expirando = None
        
        if filtro:
            codigo = filtro.codigo
            ativo = filtro.ativo
            expirando = filtro.expirando
            if filtro.tipo_desconto:
                tipo_desconto = convert_tipo_desconto(filtro.tipo_desconto)
        
        cupons = cupom_service.listar(
            codigo=codigo,
            tipo_desconto=tipo_desconto,
            ativo=ativo,
            expirando=expirando,
        )
        
        return [Cupom.from_model(c) for c in cupons]

    @strawberry.field
    def cupom(self, id: strawberry.ID) -> Optional[Cupom]:
        """Obtém um cupom pelo ID"""
        cupom = cupom_service.obter(str(id))
        return Cupom.from_model(cupom) if cupom else None

    @strawberry.field
    def validar_cupom(self, codigo: str) -> Optional[Cupom]:
        """Valida um cupom pelo código"""
        cupom = cupom_service.validar_por_codigo(codigo)
        return Cupom.from_model(cupom) if cupom else None

    # --- Dashboard ---
    
    @strawberry.field
    def dashboard_stats(self) -> DashboardStats:
        """Retorna estatísticas do dashboard"""
        planos_ativos = plano_service.contar_ativos()
        cupons_ativos = cupom_service.contar_ativos()
        cupons_expirando = len(cupom_service.listar_expirando(7))
        
        # Taxa de uso: percentual de cupons que foram usados pelo menos uma vez
        todos_cupons = cupom_service.listar()
        if todos_cupons:
            cupons_usados = sum(1 for c in todos_cupons if c.usos_atuais > 0)
            taxa_uso = (cupons_usados / len(todos_cupons)) * 100
        else:
            taxa_uso = 0.0
        
        return DashboardStats(
            planos_ativos=planos_ativos,
            cupons_ativos=cupons_ativos,
            cupons_expirando=cupons_expirando,
            taxa_uso=round(taxa_uso, 2),
        )

    @strawberry.field
    def atividades_recentes(self, limite: Optional[int] = 5) -> List[Atividade]:
        """Retorna atividades recentes"""
        limite = limite or 5
        resultado = []
        
        for ativ in _atividades[:limite]:
            tempo = calcular_tempo_relativo(ativ.criado_em)
            resultado.append(Atividade(
                texto=ativ.texto,
                tempo=tempo,
                criado_em=ativ.criado_em,
            ))
        
        return resultado

    @strawberry.field
    def cupons_expirando(self, dias: Optional[int] = 7) -> List[Cupom]:
        """Lista cupons que expiram nos próximos X dias"""
        dias = dias or 7
        cupons = cupom_service.listar_expirando(dias)
        return [Cupom.from_model(c) for c in cupons]


# ============================================================================
# MUTATIONS
# ============================================================================

@strawberry.type
class Mutation:
    """Mutations GraphQL"""

    # --- Autenticação ---
    
    @strawberry.mutation
    def login(self, input: LoginInput) -> AuthPayload:
        """Realiza login e retorna token"""
        resultado = auth_service.login(input.email, input.senha)
        
        if not resultado:
            raise Exception("Credenciais inválidas")
        
        token, usuario = resultado
        registrar_atividade(f"Usuário {usuario.nome} fez login")
        
        return AuthPayload(
            token=token,
            user=Usuario.from_model(usuario),
        )

    @strawberry.mutation
    def logout(self, info: Info) -> bool:
        """Realiza logout"""
        request = info.context.get("request")
        if request:
            auth_header = request.headers.get("Authorization", "")
            if auth_header.startswith("Bearer "):
                token = auth_header[7:]
                return auth_service.logout(token)
        return False

    # --- Planos ---
    
    @strawberry.mutation
    def criar_plano(self, input: PlanoInput) -> Plano:
        """Cria um novo plano"""
        try:
            plano = plano_service.criar(
                nome=input.nome,
                tipo=convert_tipo_plano(input.tipo),
                numero_pessoas_por_aula=input.numero_pessoas_por_aula,
                faixa_etaria=convert_faixa_etaria(input.faixa_etaria),
                nivel_ingles=convert_nivel_ingles(input.nivel_ingles),
                valor_mensal=input.valor_mensal,
                valor_anual=input.valor_anual,
                descricao=input.descricao,
                ativo=input.ativo if input.ativo is not None else True,
            )
            registrar_atividade(f"Plano '{plano.nome}' criado")
            return Plano.from_model(plano)
        except ValueError as e:
            raise Exception(str(e))

    @strawberry.mutation
    def atualizar_plano(self, id: strawberry.ID, input: PlanoUpdateInput) -> Plano:
        """Atualiza um plano existente"""
        try:
            kwargs = {}
            
            if input.nome is not None:
                kwargs["nome"] = input.nome
            if input.tipo is not None:
                kwargs["tipo"] = convert_tipo_plano(input.tipo)
            if input.numero_pessoas_por_aula is not None:
                kwargs["numero_pessoas_por_aula"] = input.numero_pessoas_por_aula
            if input.faixa_etaria is not None:
                kwargs["faixa_etaria"] = convert_faixa_etaria(input.faixa_etaria)
            if input.nivel_ingles is not None:
                kwargs["nivel_ingles"] = convert_nivel_ingles(input.nivel_ingles)
            if input.valor_mensal is not None:
                kwargs["valor_mensal"] = input.valor_mensal
            if input.valor_anual is not None:
                kwargs["valor_anual"] = input.valor_anual
            if input.descricao is not None:
                kwargs["descricao"] = input.descricao
            if input.ativo is not None:
                kwargs["ativo"] = input.ativo
            
            plano = plano_service.atualizar(str(id), **kwargs)
            
            if not plano:
                raise Exception("Plano não encontrado")
            
            registrar_atividade(f"Plano '{plano.nome}' atualizado")
            return Plano.from_model(plano)
        except ValueError as e:
            raise Exception(str(e))

    @strawberry.mutation
    def deletar_plano(self, id: strawberry.ID) -> bool:
        """Deleta um plano"""
        plano = plano_service.obter(str(id))
        if plano:
            registrar_atividade(f"Plano '{plano.nome}' deletado")
        return plano_service.deletar(str(id))

    @strawberry.mutation
    def toggle_plano_ativo(self, id: strawberry.ID) -> Plano:
        """Alterna o status ativo/inativo de um plano"""
        plano = plano_service.toggle_ativo(str(id))
        
        if not plano:
            raise Exception("Plano não encontrado")
        
        status = "ativado" if plano.ativo else "desativado"
        registrar_atividade(f"Plano '{plano.nome}' {status}")
        return Plano.from_model(plano)

    # --- Cupons ---
    
    @strawberry.mutation
    def criar_cupom(self, input: CupomInput) -> Cupom:
        """Cria um novo cupom"""
        try:
            planos_ids = [str(pid) for pid in input.planos_ids] if input.planos_ids else None
            
            cupom = cupom_service.criar(
                codigo=input.codigo,
                tipo_desconto=convert_tipo_desconto(input.tipo_desconto),
                valor_desconto=input.valor_desconto,
                valor_minimo=input.valor_minimo,
                valor_maximo=input.valor_maximo,
                usos_maximos=input.usos_maximos,
                valido_de=input.valido_de,
                valido_ate=input.valido_ate,
                aplicavel_a=convert_aplicavel_a(input.aplicavel_a),
                planos_ids=planos_ids,
                ativo=input.ativo if input.ativo is not None else True,
            )
            registrar_atividade(f"Cupom '{cupom.codigo}' criado")
            return Cupom.from_model(cupom)
        except ValueError as e:
            raise Exception(str(e))

    @strawberry.mutation
    def atualizar_cupom(self, id: strawberry.ID, input: CupomUpdateInput) -> Cupom:
        """Atualiza um cupom existente"""
        try:
            kwargs = {}
            
            if input.codigo is not None:
                kwargs["codigo"] = input.codigo
            if input.tipo_desconto is not None:
                kwargs["tipo_desconto"] = convert_tipo_desconto(input.tipo_desconto)
            if input.valor_desconto is not None:
                kwargs["valor_desconto"] = input.valor_desconto
            if input.valor_minimo is not None:
                kwargs["valor_minimo"] = input.valor_minimo
            if input.valor_maximo is not None:
                kwargs["valor_maximo"] = input.valor_maximo
            if input.usos_maximos is not None:
                kwargs["usos_maximos"] = input.usos_maximos
            if input.valido_de is not None:
                kwargs["valido_de"] = input.valido_de
            if input.valido_ate is not None:
                kwargs["valido_ate"] = input.valido_ate
            if input.aplicavel_a is not None:
                kwargs["aplicavel_a"] = convert_aplicavel_a(input.aplicavel_a)
            if input.planos_ids is not None:
                kwargs["planos_ids"] = [str(pid) for pid in input.planos_ids]
            if input.ativo is not None:
                kwargs["ativo"] = input.ativo
            
            cupom = cupom_service.atualizar(str(id), **kwargs)
            
            if not cupom:
                raise Exception("Cupom não encontrado")
            
            registrar_atividade(f"Cupom '{cupom.codigo}' atualizado")
            return Cupom.from_model(cupom)
        except ValueError as e:
            raise Exception(str(e))

    @strawberry.mutation
    def deletar_cupom(self, id: strawberry.ID) -> bool:
        """Deleta um cupom"""
        cupom = cupom_service.obter(str(id))
        if cupom:
            registrar_atividade(f"Cupom '{cupom.codigo}' deletado")
        return cupom_service.deletar(str(id))

    @strawberry.mutation
    def toggle_cupom_ativo(self, id: strawberry.ID) -> Cupom:
        """Alterna o status ativo/inativo de um cupom"""
        cupom = cupom_service.toggle_ativo(str(id))
        
        if not cupom:
            raise Exception("Cupom não encontrado")
        
        status = "ativado" if cupom.ativo else "desativado"
        registrar_atividade(f"Cupom '{cupom.codigo}' {status}")
        return Cupom.from_model(cupom)

    # --- Chat/Agente de Vendas ---
    
    @strawberry.mutation
    def iniciarConversa(self, sessionId: str, mensagemInicial: str) -> RespostaConversa:
        """Inicia uma nova conversa com o agente de vendas"""
        try:
            import traceback
            print(f"[DEBUG] Iniciando conversa - sessionId: {sessionId}, mensagem: {mensagemInicial[:50]}...")
            agente = obter_ou_criar_agente(sessionId)
            print(f"[DEBUG] Agente obtido com sucesso")
            
            # Atualiza o agente com informações do banco de dados
            _atualizar_contexto_agente(agente)
            print(f"[DEBUG] Contexto atualizado")
            
            resposta = agente.gerar_resposta(mensagemInicial)
            print(f"[DEBUG] Resposta gerada: {resposta[:100]}...")
            status = agente.obter_status()
            print(f"[DEBUG] Status obtido: {status}")
            
            return RespostaConversa(
                resposta=resposta,
                status=StatusConversa(
                    temperatura=status["temperatura"],
                    motivo_temperatura=status["motivo_temperatura"]
                )
            )
        except Exception as e:
            import traceback
            error_trace = traceback.format_exc()
            print(f"[ERROR] Erro ao processar mensagem: {str(e)}")
            print(f"[ERROR] Traceback: {error_trace}")
            raise Exception(f"Erro ao processar mensagem: {str(e)}")
    
    @strawberry.mutation
    def enviarMensagem(self, input: EnviarMensagemInput) -> RespostaConversa:
        """Envia uma mensagem na conversa existente"""
        try:
            import traceback
            session_id = input.sessionId
            mensagem = input.mensagem
            print(f"[DEBUG] Enviando mensagem - sessionId: {session_id}, mensagem: {mensagem[:50]}...")
            
            agente = obter_ou_criar_agente(session_id)
            print(f"[DEBUG] Agente obtido com sucesso")
            
            # Atualiza o agente com informações do banco de dados
            _atualizar_contexto_agente(agente)
            print(f"[DEBUG] Contexto atualizado")
            
            resposta = agente.gerar_resposta(mensagem)
            print(f"[DEBUG] Resposta gerada: {resposta[:100]}...")
            status = agente.obter_status()
            print(f"[DEBUG] Status obtido: {status}")
            
            return RespostaConversa(
                resposta=resposta,
                status=StatusConversa(
                    temperatura=status["temperatura"],
                    motivo_temperatura=status["motivo_temperatura"]
                )
            )
        except Exception as e:
            import traceback
            error_trace = traceback.format_exc()
            print(f"[ERROR] Erro ao processar mensagem: {str(e)}")
            print(f"[ERROR] Traceback: {error_trace}")
            raise Exception(f"Erro ao processar mensagem: {str(e)}")


# ============================================================================
# Função auxiliar para atualizar contexto do agente
# ============================================================================

def _atualizar_contexto_agente(agente):
    """Atualiza o contexto do agente com dados do banco de dados"""
    try:
        # Busca planos ativos
        planos = plano_service.listar(ativo=True)
        planos_info = []
        for plano in planos:
            descricao = f" - {plano.descricao}" if plano.descricao else ""
            planos_info.append(
                f"- {plano.nome}: R$ {plano.valor_mensal:.2f}/mês ou R$ {plano.valor_anual:.2f}/ano "
                f"({plano.tipo.value}, {plano.faixa_etaria.value}, {plano.nivel_ingles.value}){descricao}"
            )
        
        # Busca cupons ativos
        from datetime import date
        hoje = date.today()
        cupons = cupom_service.listar(ativo=True)
        cupons_info = []
        for cupom in cupons:
            if cupom.valido_ate >= hoje:  # Só mostra cupons válidos
                if cupom.tipo_desconto.value == "PERCENTUAL":
                    desconto_str = f"{cupom.valor_desconto}%"
                else:
                    desconto_str = f"R$ {cupom.valor_desconto:.2f}"
                cupons_info.append(
                    f"- Código: {cupom.codigo} - Desconto: {desconto_str} "
                    f"(válido até {cupom.valido_ate.strftime('%d/%m/%Y')})"
                )
        
        # Cria contexto atualizado
        contexto = f"""
INFORMAÇÕES ATUALIZADAS DA FUTURE ENGLISH:

PLANOS DISPONÍVEIS:
{chr(10).join(planos_info) if planos_info else "Nenhum plano disponível no momento."}

CUPONS DE DESCONTO DISPONÍVEIS:
{chr(10).join(cupons_info) if cupons_info else "Nenhum cupom disponível no momento."}

REGRAS IMPORTANTES:
- Use APENAS estas informações ao responder sobre preços, planos e descontos.
- Nunca invente valores ou informações que não estejam listadas acima.
- Se o cliente perguntar sobre preços, mencione os planos disponíveis com seus valores exatos.
- Se o cliente perguntar sobre descontos, mencione os cupons disponíveis com seus códigos.
- Seja sempre honesto e preciso com as informações.
"""
        
        # Atualiza o contexto do agente
        if hasattr(agente, 'atualizar_contexto'):
            agente.atualizar_contexto(contexto)
        elif hasattr(agente, 'contexto_atualizado'):
            if agente.contexto_atualizado != contexto:
                agente.contexto_atualizado = contexto
                if hasattr(agente, '_criar_chat_com_contexto'):
                    agente.chat_session = agente._criar_chat_com_contexto(contexto)
    except Exception as e:
        print(f"Erro ao atualizar contexto do agente: {e}")


# ============================================================================
# SCHEMA
# ============================================================================

schema = strawberry.Schema(query=Query, mutation=Mutation)

"""
Modelos de dados para o Agente de Vendas
"""
from dataclasses import dataclass, field
from datetime import datetime, date
from enum import Enum
from typing import Optional, List
import uuid


# ============================================================================
# ENUMS
# ============================================================================

class TipoPlano(str, Enum):
    INDIVIDUAL = "INDIVIDUAL"
    COMPARTILHADO = "COMPARTILHADO"


class FormaPagamento(str, Enum):
    MENSAL = "MENSAL"
    ANUAL = "ANUAL"


class FaixaEtaria(str, Enum):
    CRIANCA = "CRIANCA"
    ADOLESCENTE = "ADOLESCENTE"
    ADULTO = "ADULTO"
    IDOSO = "IDOSO"
    TODAS = "TODAS"


class NivelIngles(str, Enum):
    INICIANTE = "INICIANTE"
    BASICO = "BASICO"
    INTERMEDIARIO = "INTERMEDIARIO"
    AVANCADO = "AVANCADO"
    FLUENTE = "FLUENTE"
    TODOS = "TODOS"


class TipoDesconto(str, Enum):
    PERCENTUAL = "PERCENTUAL"
    VALOR_FIXO = "VALOR_FIXO"


class AplicavelA(str, Enum):
    TODOS_PLANOS = "TODOS_PLANOS"
    PLANO_ESPECIFICO = "PLANO_ESPECIFICO"
    CATEGORIA = "CATEGORIA"


# ============================================================================
# DATACLASSES
# ============================================================================

@dataclass
class Plano:
    id: str
    nome: str
    tipo: TipoPlano
    numero_pessoas_por_aula: int
    forma_pagamento: FormaPagamento
    faixa_etaria: FaixaEtaria
    nivel_ingles: NivelIngles
    valor_mensal: float
    valor_anual: float
    ativo: bool = True
    descricao: Optional[str] = None
    criado_em: datetime = field(default_factory=datetime.now)
    atualizado_em: datetime = field(default_factory=datetime.now)

    @classmethod
    def criar(
        cls,
        nome: str,
        tipo: TipoPlano,
        numero_pessoas_por_aula: int,
        faixa_etaria: FaixaEtaria,
        nivel_ingles: NivelIngles,
        valor_mensal: float,
        valor_anual: float,
        descricao: Optional[str] = None,
        ativo: bool = True,
    ) -> "Plano":
        return cls(
            id=str(uuid.uuid4()),
            nome=nome,
            tipo=tipo,
            numero_pessoas_por_aula=numero_pessoas_por_aula,
            forma_pagamento=FormaPagamento.MENSAL,  # Padrão
            faixa_etaria=faixa_etaria,
            nivel_ingles=nivel_ingles,
            valor_mensal=valor_mensal,
            valor_anual=valor_anual,
            descricao=descricao,
            ativo=ativo,
        )


@dataclass
class Cupom:
    id: str
    codigo: str
    tipo_desconto: TipoDesconto
    valor_desconto: float
    valor_minimo: float
    valido_de: date
    valido_ate: date
    aplicavel_a: AplicavelA
    ativo: bool = True
    valor_maximo: Optional[float] = None
    usos_maximos: Optional[int] = None
    usos_atuais: int = 0
    planos_ids: Optional[List[str]] = None
    criado_em: datetime = field(default_factory=datetime.now)
    atualizado_em: datetime = field(default_factory=datetime.now)

    @classmethod
    def criar(
        cls,
        codigo: str,
        tipo_desconto: TipoDesconto,
        valor_desconto: float,
        valor_minimo: float,
        valido_de: date,
        valido_ate: date,
        aplicavel_a: AplicavelA,
        valor_maximo: Optional[float] = None,
        usos_maximos: Optional[int] = None,
        planos_ids: Optional[List[str]] = None,
        ativo: bool = True,
    ) -> "Cupom":
        return cls(
            id=str(uuid.uuid4()),
            codigo=codigo.upper(),
            tipo_desconto=tipo_desconto,
            valor_desconto=valor_desconto,
            valor_minimo=valor_minimo,
            valor_maximo=valor_maximo,
            usos_maximos=usos_maximos,
            valido_de=valido_de,
            valido_ate=valido_ate,
            aplicavel_a=aplicavel_a,
            planos_ids=planos_ids or [],
            ativo=ativo,
        )

    def esta_valido(self) -> bool:
        hoje = date.today()
        if not self.ativo:
            return False
        if hoje < self.valido_de or hoje > self.valido_ate:
            return False
        if self.usos_maximos is not None and self.usos_atuais >= self.usos_maximos:
            return False
        return True


@dataclass
class Usuario:
    id: str
    email: str
    nome: str
    senha_hash: str  # Em produção, usar bcrypt ou similar

    @classmethod
    def criar(cls, email: str, nome: str, senha: str) -> "Usuario":
        # Em produção, usar hash real
        return cls(
            id=str(uuid.uuid4()),
            email=email,
            nome=nome,
            senha_hash=senha,  # Simplificado para MVP
        )

    def verificar_senha(self, senha: str) -> bool:
        # Em produção, usar verificação de hash
        return self.senha_hash == senha


@dataclass
class Atividade:
    texto: str
    tempo: str
    criado_em: datetime = field(default_factory=datetime.now)


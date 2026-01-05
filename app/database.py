"""
Configuração do banco de dados usando SQLAlchemy
"""
from sqlalchemy import create_engine, Column, String, Integer, Float, Boolean, DateTime, ForeignKey, Text, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from datetime import datetime
import uuid
import os

# URL do banco de dados
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./dev.db")

# Criar engine assíncrona
engine = create_async_engine(DATABASE_URL, echo=False)

# Session factory
AsyncSessionLocal = async_sessionmaker(
    engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# Base para os modelos
Base = declarative_base()


def generate_uuid():
    """Gera um UUID como string"""
    return str(uuid.uuid4())


# ============================================================================
# MODELOS DO BANCO DE DADOS
# ============================================================================

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, nullable=False, index=True)
    nome = Column(String, nullable=False)
    senha_hash = Column(String, nullable=False)
    role = Column(String, default="ATENDENTE", index=True)
    ativo = Column(Boolean, default=True)
    ultimo_login = Column(DateTime, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    deletado_em = Column(DateTime, nullable=True)
    
    # Relacionamentos
    sessoes = relationship("Sessao", back_populates="usuario")
    atividades = relationship("Atividade", back_populates="usuario")
    conversas_atribuidas = relationship("Conversa", back_populates="atribuido_a")


class Sessao(Base):
    __tablename__ = "sessoes"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    usuario_id = Column(String, ForeignKey("usuarios.id"), nullable=False, index=True)
    token = Column(String, unique=True, nullable=False, index=True)
    expiracao_em = Column(DateTime, nullable=False)
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="sessoes")


class Plano(Base):
    __tablename__ = "planos"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    nome = Column(String, nullable=False)
    tipo = Column(String, nullable=False, index=True)
    numero_pessoas_por_aula = Column(Integer, nullable=False)
    forma_pagamento = Column(String, default="MENSAL")
    faixa_etaria = Column(String, nullable=False, index=True)
    nivel_ingles = Column(String, nullable=False, index=True)
    valor_mensal = Column(Float, nullable=False)
    valor_anual = Column(Float, nullable=False)
    descricao = Column(Text, nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    deletado_em = Column(DateTime, nullable=True)
    
    # Relacionamentos
    cupons_aplicaveis = relationship("CupomPlano", back_populates="plano")
    matriculas = relationship("Matricula", back_populates="plano")


class Cupom(Base):
    __tablename__ = "cupons"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    codigo = Column(String, unique=True, nullable=False, index=True)
    tipo_desconto = Column(String, nullable=False)
    valor_desconto = Column(Float, nullable=False)
    valor_minimo = Column(Float, default=0)
    valor_maximo = Column(Float, nullable=True)
    usos_maximos = Column(Integer, nullable=True)
    usos_atuais = Column(Integer, default=0)
    valido_de = Column(DateTime, nullable=False)
    valido_ate = Column(DateTime, nullable=False, index=True)
    aplicavel_a = Column(String, default="TODOS_PLANOS")
    ativo = Column(Boolean, default=True, index=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    deletado_em = Column(DateTime, nullable=True)
    
    # Relacionamentos
    planos_aplicaveis = relationship("CupomPlano", back_populates="cupom")
    usos = relationship("UsoCupom", back_populates="cupom")


class CupomPlano(Base):
    __tablename__ = "cupom_plano"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    cupom_id = Column(String, ForeignKey("cupons.id"), nullable=False)
    plano_id = Column(String, ForeignKey("planos.id"), nullable=False)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    cupom = relationship("Cupom", back_populates="planos_aplicaveis")
    plano = relationship("Plano", back_populates="cupons_aplicaveis")
    
    __table_args__ = (
        Index("idx_cupom_plano", "cupom_id", "plano_id", unique=True),
    )


class UsoCupom(Base):
    __tablename__ = "uso_cupom"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    cupom_id = Column(String, ForeignKey("cupons.id"), nullable=False, index=True)
    lead_id = Column(String, ForeignKey("leads.id"), nullable=True, index=True)
    valor_original = Column(Float, nullable=False)
    valor_desconto = Column(Float, nullable=False)
    valor_final = Column(Float, nullable=False)
    usado_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    cupom = relationship("Cupom", back_populates="usos")
    lead = relationship("Lead", back_populates="usos_cupom")


class Lead(Base):
    __tablename__ = "leads"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    nome = Column(String, nullable=True)
    telefone = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, nullable=True)
    whatsapp_id = Column(String, unique=True, nullable=True)
    status = Column(String, default="NOVO", index=True)
    temperatura = Column(String, default="FRIO", index=True)
    origem = Column(String, nullable=True)
    objetivo_ingles = Column(String, nullable=True)
    faixa_etaria = Column(String, nullable=True)
    nivel_ingles = Column(String, nullable=True)
    observacoes = Column(Text, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False, index=True)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    deletado_em = Column(DateTime, nullable=True)
    
    # Relacionamentos
    conversas = relationship("Conversa", back_populates="lead")
    matriculas = relationship("Matricula", back_populates="lead")
    usos_cupom = relationship("UsoCupom", back_populates="lead")
    agendamentos = relationship("Agendamento", back_populates="lead")
    historico_status = relationship("HistoricoStatusLead", back_populates="lead")


class HistoricoStatusLead(Base):
    __tablename__ = "historico_status_lead"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    lead_id = Column(String, ForeignKey("leads.id"), nullable=False, index=True)
    status_anterior = Column(String, nullable=False)
    status_novo = Column(String, nullable=False)
    motivo = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    lead = relationship("Lead", back_populates="historico_status")


class Conversa(Base):
    __tablename__ = "conversas"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    lead_id = Column(String, ForeignKey("leads.id"), nullable=False, index=True)
    atribuido_a_id = Column(String, ForeignKey("usuarios.id"), nullable=True, index=True)
    whatsapp_chat_id = Column(String, nullable=True)
    iniciada_em = Column(DateTime, default=datetime.now, nullable=False, index=True)
    finalizada_em = Column(DateTime, nullable=True)
    temperatura_final = Column(String, nullable=True)
    resumo = Column(Text, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    
    # Relacionamentos
    lead = relationship("Lead", back_populates="conversas")
    atribuido_a = relationship("Usuario", back_populates="conversas_atribuidas")
    mensagens = relationship("Mensagem", back_populates="conversa")
    analises = relationship("AnaliseConversa", back_populates="conversa")


class Mensagem(Base):
    __tablename__ = "mensagens"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    conversa_id = Column(String, ForeignKey("conversas.id"), nullable=False, index=True)
    whatsapp_msg_id = Column(String, unique=True, nullable=True)
    tipo = Column(String, default="TEXTO")
    direcao = Column(String, nullable=False, index=True)
    conteudo = Column(Text, nullable=False)
    mime_type = Column(String, nullable=True)
    status = Column(String, default="ENVIADA")
    enviada_em = Column(DateTime, default=datetime.now, nullable=False, index=True)
    entregue_em = Column(DateTime, nullable=True)
    lida_em = Column(DateTime, nullable=True)
    
    # Metadados da IA
    gerada_por_ia = Column(Boolean, default=False)
    prompt_usado = Column(Text, nullable=True)
    modelo_usado = Column(String, nullable=True)
    tokens_usados = Column(Integer, nullable=True)
    
    # Relacionamentos
    conversa = relationship("Conversa", back_populates="mensagens")


class AnaliseConversa(Base):
    __tablename__ = "analises_conversa"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    conversa_id = Column(String, ForeignKey("conversas.id"), nullable=False, index=True)
    temperatura = Column(String, nullable=False)
    motivo_temperatura = Column(String, nullable=True)
    sentimento = Column(String, nullable=True)
    intencao = Column(String, nullable=True)
    proximo_passo = Column(String, nullable=True)
    analisada_em = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    conversa = relationship("Conversa", back_populates="analises")


class Agendamento(Base):
    __tablename__ = "agendamentos"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    lead_id = Column(String, ForeignKey("leads.id"), nullable=False, index=True)
    tipo = Column(String, nullable=False)
    data_hora = Column(DateTime, nullable=False, index=True)
    duracao = Column(Integer, default=60)
    local = Column(String, nullable=True)
    observacoes = Column(Text, nullable=True)
    confirmado = Column(Boolean, default=False, index=True)
    cancelado = Column(Boolean, default=False)
    motivo_cancelamento = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    
    # Relacionamentos
    lead = relationship("Lead", back_populates="agendamentos")


class Matricula(Base):
    __tablename__ = "matriculas"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    lead_id = Column(String, ForeignKey("leads.id"), nullable=False, index=True)
    plano_id = Column(String, ForeignKey("planos.id"), nullable=False, index=True)
    forma_pagamento = Column(String, nullable=False)
    valor_original = Column(Float, nullable=False)
    valor_final = Column(Float, nullable=False)
    cupom_usado = Column(String, nullable=True)
    data_inicio = Column(DateTime, nullable=False)
    data_fim = Column(DateTime, nullable=True)
    ativa = Column(Boolean, default=True, index=True)
    cancelada_em = Column(DateTime, nullable=True)
    motivo_cancelamento = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    
    # Relacionamentos
    lead = relationship("Lead", back_populates="matriculas")
    plano = relationship("Plano", back_populates="matriculas")


class Atividade(Base):
    __tablename__ = "atividades"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    usuario_id = Column(String, ForeignKey("usuarios.id"), nullable=True, index=True)
    tipo = Column(String, nullable=False, index=True)
    entidade = Column(String, nullable=False, index=True)
    entidade_id = Column(String, nullable=True)
    descricao = Column(String, nullable=False)
    dados = Column(Text, nullable=True)
    ip_address = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False, index=True)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="atividades")


class ConfiguracaoSistema(Base):
    __tablename__ = "configuracoes_sistema"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    chave = Column(String, unique=True, nullable=False, index=True)
    valor = Column(String, nullable=False)
    tipo = Column(String, default="string")
    descricao = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)


class ConfiguracaoWhatsApp(Base):
    __tablename__ = "configuracoes_whatsapp"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    nome = Column(String, nullable=False)
    numero_telefone = Column(String, unique=True, nullable=False, index=True)
    api_key = Column(String, nullable=True)
    webhook_url = Column(String, nullable=True)
    webhook_secret = Column(String, nullable=True)
    ativo = Column(Boolean, default=True)
    ultima_conexao = Column(DateTime, nullable=True)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)


class TemplateResposta(Base):
    __tablename__ = "templates_resposta"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    nome = Column(String, unique=True, nullable=False)
    categoria = Column(String, nullable=False, index=True)
    conteudo = Column(Text, nullable=False)
    variaveis = Column(Text, nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    usos_total = Column(Integer, default=0)
    criado_em = Column(DateTime, default=datetime.now, nullable=False)
    atualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)


# ============================================================================
# FUNÇÕES AUXILIARES
# ============================================================================

async def init_db():
    """Inicializa o banco de dados, criando todas as tabelas"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db():
    """Dependency para obter sessão do banco"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


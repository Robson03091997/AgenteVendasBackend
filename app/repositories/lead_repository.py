"""
Repository de Leads
"""
from typing import List, Optional
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import Lead, Conversa, Mensagem


class LeadRepository:
    """Repository para gerenciar leads no banco de dados"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def listar(
        self,
        status: Optional[str] = None,
        temperatura: Optional[str] = None,
    ) -> List[Lead]:
        """Lista leads com filtros"""
        query = select(Lead).where(Lead.deletado_em.is_(None))
        
        if status:
            query = query.where(Lead.status == status)
        if temperatura:
            query = query.where(Lead.temperatura == temperatura)
        
        query = query.order_by(Lead.criado_em.desc())
        result = await self.session.execute(query)
        return list(result.scalars().all())
    
    async def obter(self, id: str) -> Optional[Lead]:
        """Obtém um lead pelo ID"""
        query = select(Lead).where(
            and_(Lead.id == id, Lead.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def obter_por_telefone(self, telefone: str) -> Optional[Lead]:
        """Obtém um lead pelo telefone"""
        query = select(Lead).where(
            and_(Lead.telefone == telefone, Lead.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def criar(self, lead: Lead) -> Lead:
        """Cria um novo lead"""
        self.session.add(lead)
        await self.session.flush()
        await self.session.refresh(lead)
        return lead
    
    async def atualizar(self, lead: Lead) -> Lead:
        """Atualiza um lead existente"""
        lead.atualizado_em = datetime.now()
        await self.session.flush()
        await self.session.refresh(lead)
        return lead


class ConversaRepository:
    """Repository para gerenciar conversas"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def criar_conversa(self, conversa: Conversa) -> Conversa:
        """Cria uma nova conversa"""
        self.session.add(conversa)
        await self.session.flush()
        await self.session.refresh(conversa)
        return conversa
    
    async def criar_mensagem(self, mensagem: Mensagem) -> Mensagem:
        """Cria uma nova mensagem"""
        self.session.add(mensagem)
        await self.session.flush()
        await self.session.refresh(mensagem)
        return mensagem
    
    async def obter_conversa(self, id: str) -> Optional[Conversa]:
        """Obtém uma conversa pelo ID"""
        query = select(Conversa).where(Conversa.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def listar_mensagens(self, conversa_id: str) -> List[Mensagem]:
        """Lista mensagens de uma conversa"""
        query = select(Mensagem).where(
            Mensagem.conversa_id == conversa_id
        ).order_by(Mensagem.enviada_em.asc())
        result = await self.session.execute(query)
        return list(result.scalars().all())


from datetime import datetime



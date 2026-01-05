"""
Repository de Planos
"""
from typing import List, Optional
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import Plano


class PlanoRepository:
    """Repository para gerenciar planos no banco de dados"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def listar(
        self,
        nome: Optional[str] = None,
        tipo: Optional[str] = None,
        ativo: Optional[bool] = None,
        faixa_etaria: Optional[str] = None,
        nivel_ingles: Optional[str] = None,
    ) -> List[Plano]:
        """Lista planos com filtros"""
        query = select(Plano).where(Plano.deletado_em.is_(None))
        
        if nome:
            query = query.where(Plano.nome.contains(nome))
        if tipo:
            query = query.where(Plano.tipo == tipo)
        if ativo is not None:
            query = query.where(Plano.ativo == ativo)
        if faixa_etaria:
            query = query.where(Plano.faixa_etaria == faixa_etaria)
        if nivel_ingles:
            query = query.where(Plano.nivel_ingles == nivel_ingles)
        
        query = query.order_by(Plano.criado_em.desc())
        result = await self.session.execute(query)
        return list(result.scalars().all())
    
    async def obter(self, id: str) -> Optional[Plano]:
        """Obtém um plano pelo ID"""
        query = select(Plano).where(
            and_(Plano.id == id, Plano.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def criar(self, plano: Plano) -> Plano:
        """Cria um novo plano"""
        self.session.add(plano)
        await self.session.flush()
        await self.session.refresh(plano)
        return plano
    
    async def atualizar(self, plano: Plano) -> Plano:
        """Atualiza um plano existente"""
        plano.atualizado_em = datetime.now()
        await self.session.flush()
        await self.session.refresh(plano)
        return plano
    
    async def deletar(self, id: str) -> bool:
        """Soft delete de um plano"""
        plano = await self.obter(id)
        if plano:
            plano.deletado_em = datetime.now()
            await self.session.flush()
            return True
        return False
    
    async def contar_ativos(self) -> int:
        """Conta planos ativos"""
        query = select(Plano).where(
            and_(Plano.ativo == True, Plano.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        planos = result.scalars().all()
        return len(list(planos))


from datetime import datetime



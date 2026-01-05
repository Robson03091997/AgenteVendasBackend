"""
Repository de Cupons
"""
from typing import List, Optional
from datetime import datetime, timedelta, date
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import Cupom


class CupomRepository:
    """Repository para gerenciar cupons no banco de dados"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def listar(
        self,
        codigo: Optional[str] = None,
        tipo_desconto: Optional[str] = None,
        ativo: Optional[bool] = None,
        expirando: Optional[bool] = None,
    ) -> List[Cupom]:
        """Lista cupons com filtros"""
        query = select(Cupom).where(Cupom.deletado_em.is_(None))
        
        if codigo:
            query = query.where(Cupom.codigo.contains(codigo.upper()))
        if tipo_desconto:
            query = query.where(Cupom.tipo_desconto == tipo_desconto)
        if ativo is not None:
            query = query.where(Cupom.ativo == ativo)
        if expirando:
            hoje = datetime.now()
            limite = hoje + timedelta(days=7)
            query = query.where(
                and_(
                    Cupom.valido_ate >= hoje,
                    Cupom.valido_ate <= limite
                )
            )
        
        query = query.order_by(Cupom.criado_em.desc())
        result = await self.session.execute(query)
        return list(result.scalars().all())
    
    async def obter(self, id: str) -> Optional[Cupom]:
        """Obtém um cupom pelo ID"""
        query = select(Cupom).where(
            and_(Cupom.id == id, Cupom.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def obter_por_codigo(self, codigo: str) -> Optional[Cupom]:
        """Obtém um cupom pelo código"""
        query = select(Cupom).where(
            and_(
                Cupom.codigo == codigo.upper(),
                Cupom.deletado_em.is_(None)
            )
        )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def criar(self, cupom: Cupom) -> Cupom:
        """Cria um novo cupom"""
        self.session.add(cupom)
        await self.session.flush()
        await self.session.refresh(cupom)
        return cupom
    
    async def atualizar(self, cupom: Cupom) -> Cupom:
        """Atualiza um cupom existente"""
        cupom.atualizado_em = datetime.now()
        await self.session.flush()
        await self.session.refresh(cupom)
        return cupom
    
    async def deletar(self, id: str) -> bool:
        """Soft delete de um cupom"""
        cupom = await self.obter(id)
        if cupom:
            cupom.deletado_em = datetime.now()
            await self.session.flush()
            return True
        return False
    
    async def contar_ativos(self) -> int:
        """Conta cupons ativos"""
        query = select(Cupom).where(
            and_(Cupom.ativo == True, Cupom.deletado_em.is_(None))
        )
        result = await self.session.execute(query)
        cupons = result.scalars().all()
        return len(list(cupons))
    
    async def listar_expirando(self, dias: int = 7) -> List[Cupom]:
        """Lista cupons que expiram nos próximos X dias"""
        hoje = datetime.now()
        limite = hoje + timedelta(days=dias)
        
        query = select(Cupom).where(
            and_(
                Cupom.ativo == True,
                Cupom.deletado_em.is_(None),
                Cupom.valido_ate >= hoje,
                Cupom.valido_ate <= limite
            )
        )
        result = await self.session.execute(query)
        return list(result.scalars().all())



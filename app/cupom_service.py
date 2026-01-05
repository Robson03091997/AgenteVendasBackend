"""
Serviço de gerenciamento de Cupons
Armazenamento em memória (será substituído por banco de dados)
"""
from typing import List, Optional
from datetime import datetime, date, timedelta
from app.models import Cupom, TipoDesconto, AplicavelA


class CupomService:
    """Serviço para gerenciar cupons"""
    
    def __init__(self):
        self._cupons: dict[str, Cupom] = {}
        self._criar_cupons_exemplo()
    
    def _criar_cupons_exemplo(self):
        """Cria alguns cupons de exemplo"""
        hoje = date.today()
        
        cupons_exemplo = [
            Cupom.criar(
                codigo="BEMVINDO10",
                tipo_desconto=TipoDesconto.PERCENTUAL,
                valor_desconto=10.0,
                valor_minimo=100.0,
                valido_de=hoje - timedelta(days=30),
                valido_ate=hoje + timedelta(days=60),
                aplicavel_a=AplicavelA.TODOS_PLANOS,
                usos_maximos=100,
                ativo=True,
            ),
            Cupom.criar(
                codigo="DESC20",
                tipo_desconto=TipoDesconto.PERCENTUAL,
                valor_desconto=20.0,
                valor_minimo=200.0,
                valor_maximo=100.0,
                valido_de=hoje,
                valido_ate=hoje + timedelta(days=30),
                aplicavel_a=AplicavelA.TODOS_PLANOS,
                usos_maximos=50,
                ativo=True,
            ),
            Cupom.criar(
                codigo="ANUAL50",
                tipo_desconto=TipoDesconto.VALOR_FIXO,
                valor_desconto=50.0,
                valor_minimo=500.0,
                valido_de=hoje - timedelta(days=7),
                valido_ate=hoje + timedelta(days=7),
                aplicavel_a=AplicavelA.TODOS_PLANOS,
                ativo=True,
            ),
            Cupom.criar(
                codigo="EXPIRANDO",
                tipo_desconto=TipoDesconto.PERCENTUAL,
                valor_desconto=15.0,
                valor_minimo=100.0,
                valido_de=hoje - timedelta(days=30),
                valido_ate=hoje + timedelta(days=3),
                aplicavel_a=AplicavelA.TODOS_PLANOS,
                ativo=True,
            ),
        ]
        
        for cupom in cupons_exemplo:
            self._cupons[cupom.id] = cupom
    
    def listar(
        self,
        codigo: Optional[str] = None,
        tipo_desconto: Optional[TipoDesconto] = None,
        ativo: Optional[bool] = None,
        expirando: Optional[bool] = None,
    ) -> List[Cupom]:
        """Lista todos os cupons com filtros opcionais"""
        resultado = list(self._cupons.values())
        
        if codigo is not None:
            resultado = [c for c in resultado if codigo.upper() in c.codigo.upper()]
        
        if tipo_desconto is not None:
            resultado = [c for c in resultado if c.tipo_desconto == tipo_desconto]
        
        if ativo is not None:
            resultado = [c for c in resultado if c.ativo == ativo]
        
        if expirando:
            hoje = date.today()
            limite = hoje + timedelta(days=7)
            resultado = [c for c in resultado if c.valido_ate <= limite and c.valido_ate >= hoje]
        
        return sorted(resultado, key=lambda c: c.criado_em, reverse=True)
    
    def obter(self, id: str) -> Optional[Cupom]:
        """Obtém um cupom pelo ID"""
        return self._cupons.get(id)
    
    def validar_por_codigo(self, codigo: str) -> Optional[Cupom]:
        """Valida e retorna um cupom pelo código"""
        for cupom in self._cupons.values():
            if cupom.codigo.upper() == codigo.upper():
                if cupom.esta_valido():
                    return cupom
                return None
        return None
    
    def criar(
        self,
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
    ) -> Cupom:
        """Cria um novo cupom"""
        # Validações
        codigo = codigo.upper().strip()
        
        if len(codigo) < 3 or len(codigo) > 20:
            raise ValueError("Código deve ter entre 3 e 20 caracteres")
        
        if not codigo.isalnum():
            raise ValueError("Código deve conter apenas letras e números")
        
        # Verificar unicidade
        for cupom in self._cupons.values():
            if cupom.codigo == codigo:
                raise ValueError("Código já existe")
        
        if tipo_desconto == TipoDesconto.PERCENTUAL and valor_desconto > 100:
            raise ValueError("Desconto percentual não pode ser maior que 100%")
        
        if valor_desconto <= 0:
            raise ValueError("Valor do desconto deve ser positivo")
        
        if valor_minimo < 0:
            raise ValueError("Valor mínimo deve ser >= 0")
        
        if valor_maximo is not None and valor_maximo <= 0:
            raise ValueError("Valor máximo deve ser positivo")
        
        if valido_ate <= valido_de:
            raise ValueError("Data de término deve ser posterior à data de início")
        
        cupom = Cupom.criar(
            codigo=codigo,
            tipo_desconto=tipo_desconto,
            valor_desconto=valor_desconto,
            valor_minimo=valor_minimo,
            valor_maximo=valor_maximo,
            usos_maximos=usos_maximos,
            valido_de=valido_de,
            valido_ate=valido_ate,
            aplicavel_a=aplicavel_a,
            planos_ids=planos_ids,
            ativo=ativo,
        )
        
        self._cupons[cupom.id] = cupom
        return cupom
    
    def atualizar(
        self,
        id: str,
        codigo: Optional[str] = None,
        tipo_desconto: Optional[TipoDesconto] = None,
        valor_desconto: Optional[float] = None,
        valor_minimo: Optional[float] = None,
        valor_maximo: Optional[float] = None,
        usos_maximos: Optional[int] = None,
        valido_de: Optional[date] = None,
        valido_ate: Optional[date] = None,
        aplicavel_a: Optional[AplicavelA] = None,
        planos_ids: Optional[List[str]] = None,
        ativo: Optional[bool] = None,
    ) -> Optional[Cupom]:
        """Atualiza um cupom existente"""
        cupom = self._cupons.get(id)
        if not cupom:
            return None
        
        if codigo is not None:
            codigo = codigo.upper().strip()
            if len(codigo) < 3 or len(codigo) > 20:
                raise ValueError("Código deve ter entre 3 e 20 caracteres")
            if not codigo.isalnum():
                raise ValueError("Código deve conter apenas letras e números")
            # Verificar unicidade (exceto o próprio)
            for c in self._cupons.values():
                if c.codigo == codigo and c.id != id:
                    raise ValueError("Código já existe")
            cupom.codigo = codigo
        
        if tipo_desconto is not None:
            cupom.tipo_desconto = tipo_desconto
        
        if valor_desconto is not None:
            if valor_desconto <= 0:
                raise ValueError("Valor do desconto deve ser positivo")
            if cupom.tipo_desconto == TipoDesconto.PERCENTUAL and valor_desconto > 100:
                raise ValueError("Desconto percentual não pode ser maior que 100%")
            cupom.valor_desconto = valor_desconto
        
        if valor_minimo is not None:
            if valor_minimo < 0:
                raise ValueError("Valor mínimo deve ser >= 0")
            cupom.valor_minimo = valor_minimo
        
        if valor_maximo is not None:
            cupom.valor_maximo = valor_maximo
        
        if usos_maximos is not None:
            cupom.usos_maximos = usos_maximos
        
        if valido_de is not None:
            cupom.valido_de = valido_de
        
        if valido_ate is not None:
            cupom.valido_ate = valido_ate
        
        # Validar datas
        if cupom.valido_ate <= cupom.valido_de:
            raise ValueError("Data de término deve ser posterior à data de início")
        
        if aplicavel_a is not None:
            cupom.aplicavel_a = aplicavel_a
        
        if planos_ids is not None:
            cupom.planos_ids = planos_ids
        
        if ativo is not None:
            cupom.ativo = ativo
        
        cupom.atualizado_em = datetime.now()
        return cupom
    
    def deletar(self, id: str) -> bool:
        """Deleta um cupom pelo ID"""
        if id in self._cupons:
            del self._cupons[id]
            return True
        return False
    
    def toggle_ativo(self, id: str) -> Optional[Cupom]:
        """Alterna o status ativo/inativo de um cupom"""
        cupom = self._cupons.get(id)
        if cupom:
            cupom.ativo = not cupom.ativo
            cupom.atualizado_em = datetime.now()
            return cupom
        return None
    
    def contar_ativos(self) -> int:
        """Conta quantos cupons estão ativos"""
        return sum(1 for c in self._cupons.values() if c.ativo)
    
    def listar_expirando(self, dias: int = 7) -> List[Cupom]:
        """Lista cupons que expiram nos próximos X dias"""
        hoje = date.today()
        limite = hoje + timedelta(days=dias)
        return [
            c for c in self._cupons.values()
            if c.ativo and c.valido_ate >= hoje and c.valido_ate <= limite
        ]


# Instância global (será substituída por injeção de dependência)
cupom_service = CupomService()


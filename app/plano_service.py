"""
Serviço de gerenciamento de Planos
Armazenamento em memória (será substituído por banco de dados)
"""
from typing import List, Optional
from datetime import datetime
from app.models import Plano, TipoPlano, FaixaEtaria, NivelIngles, FormaPagamento


class PlanoService:
    """Serviço para gerenciar planos"""
    
    def __init__(self):
        self._planos: dict[str, Plano] = {}
        self._criar_planos_exemplo()
    
    def _criar_planos_exemplo(self):
        """Cria alguns planos de exemplo"""
        planos_exemplo = [
            Plano.criar(
                nome="Plano Individual Básico",
                tipo=TipoPlano.INDIVIDUAL,
                numero_pessoas_por_aula=1,
                faixa_etaria=FaixaEtaria.ADULTO,
                nivel_ingles=NivelIngles.INICIANTE,
                valor_mensal=199.00,
                valor_anual=1990.00,
                descricao="Aulas individuais para iniciantes",
                ativo=True,
            ),
            Plano.criar(
                nome="Plano Individual Premium",
                tipo=TipoPlano.INDIVIDUAL,
                numero_pessoas_por_aula=1,
                faixa_etaria=FaixaEtaria.TODAS,
                nivel_ingles=NivelIngles.TODOS,
                valor_mensal=349.00,
                valor_anual=3490.00,
                descricao="Aulas individuais completas para todos os níveis",
                ativo=True,
            ),
            Plano.criar(
                nome="Plano Compartilhado Duo",
                tipo=TipoPlano.COMPARTILHADO,
                numero_pessoas_por_aula=2,
                faixa_etaria=FaixaEtaria.ADULTO,
                nivel_ingles=NivelIngles.INTERMEDIARIO,
                valor_mensal=149.00,
                valor_anual=1490.00,
                descricao="Aulas em dupla com desconto especial",
                ativo=True,
            ),
            Plano.criar(
                nome="Plano Kids",
                tipo=TipoPlano.COMPARTILHADO,
                numero_pessoas_por_aula=4,
                faixa_etaria=FaixaEtaria.CRIANCA,
                nivel_ingles=NivelIngles.INICIANTE,
                valor_mensal=129.00,
                valor_anual=1290.00,
                descricao="Aulas divertidas para crianças em grupos pequenos",
                ativo=True,
            ),
        ]
        
        for plano in planos_exemplo:
            self._planos[plano.id] = plano
    
    def listar(
        self,
        nome: Optional[str] = None,
        tipo: Optional[TipoPlano] = None,
        ativo: Optional[bool] = None,
        faixa_etaria: Optional[FaixaEtaria] = None,
        nivel_ingles: Optional[NivelIngles] = None,
    ) -> List[Plano]:
        """Lista todos os planos com filtros opcionais"""
        resultado = list(self._planos.values())
        
        if nome is not None:
            resultado = [p for p in resultado if nome.lower() in p.nome.lower()]
        
        if tipo is not None:
            resultado = [p for p in resultado if p.tipo == tipo]
        
        if ativo is not None:
            resultado = [p for p in resultado if p.ativo == ativo]
        
        if faixa_etaria is not None:
            resultado = [p for p in resultado if p.faixa_etaria == faixa_etaria]
        
        if nivel_ingles is not None:
            resultado = [p for p in resultado if p.nivel_ingles == nivel_ingles]
        
        return sorted(resultado, key=lambda p: p.criado_em, reverse=True)
    
    def obter(self, id: str) -> Optional[Plano]:
        """Obtém um plano pelo ID"""
        return self._planos.get(id)
    
    def criar(
        self,
        nome: str,
        tipo: TipoPlano,
        numero_pessoas_por_aula: int,
        faixa_etaria: FaixaEtaria,
        nivel_ingles: NivelIngles,
        valor_mensal: float,
        valor_anual: float,
        descricao: Optional[str] = None,
        ativo: bool = True,
    ) -> Plano:
        """Cria um novo plano"""
        # Validações
        if len(nome) < 3 or len(nome) > 100:
            raise ValueError("Nome deve ter entre 3 e 100 caracteres")
        
        if tipo == TipoPlano.INDIVIDUAL and numero_pessoas_por_aula != 1:
            raise ValueError("Plano individual deve ter 1 pessoa por aula")
        
        if tipo == TipoPlano.COMPARTILHADO and numero_pessoas_por_aula < 2:
            raise ValueError("Plano compartilhado deve ter no mínimo 2 pessoas por aula")
        
        if valor_mensal <= 0 or valor_anual <= 0:
            raise ValueError("Valores devem ser positivos")
        
        plano = Plano.criar(
            nome=nome,
            tipo=tipo,
            numero_pessoas_por_aula=numero_pessoas_por_aula,
            faixa_etaria=faixa_etaria,
            nivel_ingles=nivel_ingles,
            valor_mensal=valor_mensal,
            valor_anual=valor_anual,
            descricao=descricao,
            ativo=ativo,
        )
        
        self._planos[plano.id] = plano
        return plano
    
    def atualizar(
        self,
        id: str,
        nome: Optional[str] = None,
        tipo: Optional[TipoPlano] = None,
        numero_pessoas_por_aula: Optional[int] = None,
        faixa_etaria: Optional[FaixaEtaria] = None,
        nivel_ingles: Optional[NivelIngles] = None,
        valor_mensal: Optional[float] = None,
        valor_anual: Optional[float] = None,
        descricao: Optional[str] = None,
        ativo: Optional[bool] = None,
    ) -> Optional[Plano]:
        """Atualiza um plano existente"""
        plano = self._planos.get(id)
        if not plano:
            return None
        
        if nome is not None:
            if len(nome) < 3 or len(nome) > 100:
                raise ValueError("Nome deve ter entre 3 e 100 caracteres")
            plano.nome = nome
        
        if tipo is not None:
            plano.tipo = tipo
        
        if numero_pessoas_por_aula is not None:
            plano.numero_pessoas_por_aula = numero_pessoas_por_aula
        
        # Validar compatibilidade tipo/pessoas
        if plano.tipo == TipoPlano.INDIVIDUAL and plano.numero_pessoas_por_aula != 1:
            raise ValueError("Plano individual deve ter 1 pessoa por aula")
        
        if plano.tipo == TipoPlano.COMPARTILHADO and plano.numero_pessoas_por_aula < 2:
            raise ValueError("Plano compartilhado deve ter no mínimo 2 pessoas por aula")
        
        if faixa_etaria is not None:
            plano.faixa_etaria = faixa_etaria
        
        if nivel_ingles is not None:
            plano.nivel_ingles = nivel_ingles
        
        if valor_mensal is not None:
            if valor_mensal <= 0:
                raise ValueError("Valor mensal deve ser positivo")
            plano.valor_mensal = valor_mensal
        
        if valor_anual is not None:
            if valor_anual <= 0:
                raise ValueError("Valor anual deve ser positivo")
            plano.valor_anual = valor_anual
        
        if descricao is not None:
            plano.descricao = descricao
        
        if ativo is not None:
            plano.ativo = ativo
        
        plano.atualizado_em = datetime.now()
        return plano
    
    def deletar(self, id: str) -> bool:
        """Deleta um plano pelo ID"""
        if id in self._planos:
            del self._planos[id]
            return True
        return False
    
    def toggle_ativo(self, id: str) -> Optional[Plano]:
        """Alterna o status ativo/inativo de um plano"""
        plano = self._planos.get(id)
        if plano:
            plano.ativo = not plano.ativo
            plano.atualizado_em = datetime.now()
            return plano
        return None
    
    def contar_ativos(self) -> int:
        """Conta quantos planos estão ativos"""
        return sum(1 for p in self._planos.values() if p.ativo)


# Instância global (será substituída por injeção de dependência)
plano_service = PlanoService()


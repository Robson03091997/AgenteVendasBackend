"""
Script para popular o banco de dados com dados iniciais
"""
import asyncio
from datetime import datetime, timedelta
from app.database import (
    init_db, AsyncSessionLocal, 
    Usuario, Plano, Cupom
)


async def seed_database():
    """Popula o banco com dados iniciais"""
    
    # Inicializar banco
    await init_db()
    print("[OK] Banco de dados inicializado")
    
    async with AsyncSessionLocal() as session:
        try:
            # 1. Criar usuário admin
            admin = Usuario(
                email="admin@teste.com",
                nome="Administrador",
                senha_hash="123456",  # Em produção, usar hash real
                role="ADMIN",
                ativo=True,
            )
            session.add(admin)
            print("[OK] Usuario admin criado")
            
            # 2. Criar planos de exemplo
            planos = [
                Plano(
                    nome="Plano Individual Básico",
                    tipo="INDIVIDUAL",
                    numero_pessoas_por_aula=1,
                    faixa_etaria="ADULTO",
                    nivel_ingles="INICIANTE",
                    valor_mensal=199.00,
                    valor_anual=1990.00,
                    descricao="Aulas individuais para iniciantes",
                    ativo=True,
                ),
                Plano(
                    nome="Plano Individual Premium",
                    tipo="INDIVIDUAL",
                    numero_pessoas_por_aula=1,
                    faixa_etaria="TODAS",
                    nivel_ingles="TODOS",
                    valor_mensal=349.00,
                    valor_anual=3490.00,
                    descricao="Aulas individuais completas para todos os níveis",
                    ativo=True,
                ),
                Plano(
                    nome="Plano Compartilhado Duo",
                    tipo="COMPARTILHADO",
                    numero_pessoas_por_aula=2,
                    faixa_etaria="ADULTO",
                    nivel_ingles="INTERMEDIARIO",
                    valor_mensal=149.00,
                    valor_anual=1490.00,
                    descricao="Aulas em dupla com desconto especial",
                    ativo=True,
                ),
                Plano(
                    nome="Plano Kids",
                    tipo="COMPARTILHADO",
                    numero_pessoas_por_aula=4,
                    faixa_etaria="CRIANCA",
                    nivel_ingles="INICIANTE",
                    valor_mensal=129.00,
                    valor_anual=1290.00,
                    descricao="Aulas divertidas para crianças em grupos pequenos",
                    ativo=True,
                ),
            ]
            
            for plano in planos:
                session.add(plano)
            print(f"[OK] {len(planos)} planos criados")
            
            # 3. Criar cupons de exemplo
            hoje = datetime.now()
            
            cupons = [
                Cupom(
                    codigo="BEMVINDO10",
                    tipo_desconto="PERCENTUAL",
                    valor_desconto=10.0,
                    valor_minimo=100.0,
                    valido_de=hoje - timedelta(days=30),
                    valido_ate=hoje + timedelta(days=60),
                    aplicavel_a="TODOS_PLANOS",
                    usos_maximos=100,
                    ativo=True,
                ),
                Cupom(
                    codigo="DESC20",
                    tipo_desconto="PERCENTUAL",
                    valor_desconto=20.0,
                    valor_minimo=200.0,
                    valor_maximo=100.0,
                    valido_de=hoje,
                    valido_ate=hoje + timedelta(days=30),
                    aplicavel_a="TODOS_PLANOS",
                    usos_maximos=50,
                    ativo=True,
                ),
                Cupom(
                    codigo="ANUAL50",
                    tipo_desconto="VALOR_FIXO",
                    valor_desconto=50.0,
                    valor_minimo=500.0,
                    valido_de=hoje - timedelta(days=7),
                    valido_ate=hoje + timedelta(days=7),
                    aplicavel_a="TODOS_PLANOS",
                    ativo=True,
                ),
                Cupom(
                    codigo="EXPIRANDO",
                    tipo_desconto="PERCENTUAL",
                    valor_desconto=15.0,
                    valor_minimo=100.0,
                    valido_de=hoje - timedelta(days=30),
                    valido_ate=hoje + timedelta(days=3),
                    aplicavel_a="TODOS_PLANOS",
                    ativo=True,
                ),
            ]
            
            for cupom in cupons:
                session.add(cupom)
            print(f"[OK] {len(cupons)} cupons criados")
            
            await session.commit()
            print("\n[OK] Banco de dados populado com sucesso!")
            
        except Exception as e:
            print(f"[ERRO] Erro ao popular banco: {e}")
            await session.rollback()
            raise


if __name__ == "__main__":
    print("Populando banco de dados...")
    print("=" * 50)
    asyncio.run(seed_database())


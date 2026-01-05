"""
API GraphQL para o Agente de Vendas
Usando FastAPI + Strawberry GraphQL
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from app.schema import schema
from app.database import init_db
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle events da aplicação"""
    # Startup
    await init_db()
    print("[OK] Banco de dados inicializado")
    yield
    # Shutdown
    print("[OK] Encerrando aplicacao")

# Cria a aplicação FastAPI
app = FastAPI(
    title="Agente de Vendas - Future English",
    description="API GraphQL para o agente de vendas usando Google Gemini",
    version="1.0.0",
    lifespan=lifespan,
)

# Configura CORS (permitir requisições de qualquer origem)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:5174",  # Vite dev server alternativo
        "http://localhost:3000",  # React dev server
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "*",  # Em desenvolvimento, aceitar qualquer origem
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Context getter para passar request ao GraphQL
async def get_context(request: Request):
    return {"request": request}


# Cria o router GraphQL com contexto
graphql_app = GraphQLRouter(schema, context_getter=get_context)

# Adiciona o endpoint GraphQL
app.include_router(graphql_app, prefix="/graphql")


# Endpoint de health check
@app.get("/")
async def root():
    """Endpoint raiz com informações da API"""
    return {
        "message": "Agente de Vendas - Future English API",
        "version": "1.0.0",
        "graphql_endpoint": "/graphql",
        "docs": "/docs",
        "features": [
            "Gerenciamento de Planos",
            "Gerenciamento de Cupons",
            "Autenticação JWT",
            "Dashboard com Estatísticas",
        ],
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )

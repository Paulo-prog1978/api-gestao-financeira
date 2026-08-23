from fastapi import FastAPI

from .database import Base, engine
from .routers import clientes, contas, transacoes


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Gestão Financeira",
    description=(
        "API REST desenvolvida em Python com FastAPI "
        "para gerenciamento de clientes, contas e transações financeiras."
    ),
    version="1.0.0"
)


app.include_router(clientes.router)
app.include_router(contas.router)
app.include_router(transacoes.router)


@app.get(
    "/",
    tags=["Status"],
    summary="Verificar status da API"
)
def inicio():
    return {
        "mensagem": "API de Gestão Financeira funcionando!"
    }


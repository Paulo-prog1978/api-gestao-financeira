from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import schemas
from ..services import clientes_service


router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)


@router.post(
    "/",
    response_model=schemas.ClienteResponse,
    summary="Cadastrar cliente"
)
def criar_cliente(
    cliente: schemas.ClienteCreate,
    db: Session = Depends(get_db)
):
    return clientes_service.criar_cliente(
        cliente,
        db
    )


@router.get(
    "/",
    response_model=list[schemas.ClienteResponse],
    summary="Listar clientes"
)
def listar_clientes(
    db: Session = Depends(get_db)
):
    return clientes_service.listar_clientes(db)


@router.get(
    "/{cliente_id}",
    response_model=schemas.ClienteResponse,
    summary="Buscar cliente por ID"
)
def buscar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    return clientes_service.buscar_cliente(
        cliente_id,
        db
    )


@router.put(
    "/{cliente_id}",
    response_model=schemas.ClienteResponse,
    summary="Atualizar cliente"
)
def atualizar_cliente(
    cliente_id: int,
    dados: schemas.ClienteUpdate,
    db: Session = Depends(get_db)
):
    return clientes_service.atualizar_cliente(
        cliente_id,
        dados,
        db
    )


@router.delete(
    "/{cliente_id}",
    summary="Excluir cliente"
)
def excluir_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    return clientes_service.excluir_cliente(
        cliente_id,
        db
    )
    
   
    
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import schemas
from ..services import contas_service


router = APIRouter(
    prefix="/contas",
    tags=["Contas"]
)


@router.post(
    "/",
    response_model=schemas.ContaResponse,
    summary="Cadastrar conta"
)
def criar_conta(
    conta: schemas.ContaCreate,
    db: Session = Depends(get_db)
):
    return contas_service.criar_conta(
        conta,
        db
    )


@router.get(
    "/",
    response_model=list[schemas.ContaResponse],
    summary="Listar contas"
)
def listar_contas(
    db: Session = Depends(get_db)
):
    return contas_service.listar_contas(db)


@router.get(
    "/{conta_id}",
    response_model=schemas.ContaResponse,
    summary="Buscar conta por ID"
)
def buscar_conta(
    conta_id: int,
    db: Session = Depends(get_db)
):
    return contas_service.buscar_conta(
        conta_id,
        db
    )


@router.put(
    "/{conta_id}",
    response_model=schemas.ContaResponse,
    summary="Atualizar conta"
)
def atualizar_conta(
    conta_id: int,
    dados: schemas.ContaUpdate,
    db: Session = Depends(get_db)
):
    return contas_service.atualizar_conta(
        conta_id,
        dados,
        db
    )


@router.delete(
    "/{conta_id}",
    summary="Excluir conta"
)
def excluir_conta(
    conta_id: int,
    db: Session = Depends(get_db)
):
    return contas_service.excluir_conta(
        conta_id,
        db
    )
              
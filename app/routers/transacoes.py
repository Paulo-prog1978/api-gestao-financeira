from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import schemas
from ..services import transacoes_service


router = APIRouter(
    prefix="/transacoes",
    tags=["Transações"]
)


@router.post(
    "/",
    response_model=schemas.TransacaoResponse,
    summary="Cadastrar transação"
)
def criar_transacao(
    transacao: schemas.TransacaoCreate,
    db: Session = Depends(get_db)
):
    return transacoes_service.criar_transacao(
        transacao,
        db
    )


@router.get(
    "/",
    response_model=list[schemas.TransacaoResponse],
    summary="Listar transações"
)
def listar_transacoes(
    db: Session = Depends(get_db)
):
    return transacoes_service.listar_transacoes(db)


@router.get(
    "/saldo/{cliente_id}",
    summary="Consultar saldo do cliente"
)
def consultar_saldo(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    return transacoes_service.calcular_saldo_cliente(
        cliente_id,
        db
    )


@router.get(
    "/{transacao_id}",
    response_model=schemas.TransacaoResponse,
    summary="Buscar transação por ID"
)
def buscar_transacao(
    transacao_id: int,
    db: Session = Depends(get_db)
):
    return transacoes_service.buscar_transacao(
        transacao_id,
        db
    )


@router.put(
    "/{transacao_id}",
    response_model=schemas.TransacaoResponse,
    summary="Atualizar transação"
)
def atualizar_transacao(
    transacao_id: int,
    dados: schemas.TransacaoUpdate,
    db: Session = Depends(get_db)
):
    return transacoes_service.atualizar_transacao(
        transacao_id,
        dados,
        db
    )


@router.delete(
    "/{transacao_id}",
    summary="Excluir transação"
)
def excluir_transacao(
    transacao_id: int,
    db: Session = Depends(get_db)
):
    return transacoes_service.excluir_transacao(
        transacao_id,
        db
    )
                
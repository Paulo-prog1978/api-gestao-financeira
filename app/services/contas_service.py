from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .. import models, schemas


def criar_conta(
    conta: schemas.ContaCreate,
    db: Session
):
    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == conta.cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )

    nova_conta = models.Conta(
        descricao=conta.descricao,
        valor=conta.valor,
        tipo=conta.tipo,
        paga=conta.paga,
        cliente_id=conta.cliente_id
    )

    db.add(nova_conta)

    try:
        db.commit()
        db.refresh(nova_conta)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao salvar conta"
        )

    return nova_conta


def listar_contas(db: Session):
    return db.query(models.Conta).all()


def buscar_conta(
    conta_id: int,
    db: Session
):
    conta = db.query(models.Conta).filter(
        models.Conta.id == conta_id
    ).first()

    if not conta:
        raise HTTPException(
            status_code=404,
            detail="Conta não encontrada"
        )

    return conta


def atualizar_conta(
    conta_id: int,
    dados: schemas.ContaUpdate,
    db: Session
):
    conta = buscar_conta(
        conta_id,
        db
    )

    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == dados.cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )

    conta.descricao = dados.descricao
    conta.valor = dados.valor
    conta.tipo = dados.tipo
    conta.paga = dados.paga
    conta.cliente_id = dados.cliente_id

    try:
        db.commit()
        db.refresh(conta)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar conta"
        )

    return conta

def excluir_conta(
    conta_id: int,
    db: Session
):
    conta = buscar_conta(
        conta_id,
        db
    )

    db.delete(conta)

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao excluir conta"
        )

    return {
        "mensagem": "Conta excluída com sucesso"
    }
    
    
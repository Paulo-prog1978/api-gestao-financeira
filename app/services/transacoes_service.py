from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .. import models, schemas


def criar_transacao(
    transacao: schemas.TransacaoCreate,
    db: Session
):
    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == transacao.cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )

    nova_transacao = models.Transacao(
        descricao=transacao.descricao,
        valor=transacao.valor,
        tipo=transacao.tipo,
        cliente_id=transacao.cliente_id
    )

    db.add(nova_transacao)

    try:
        db.commit()
        db.refresh(nova_transacao)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao salvar transação"
        )

    return nova_transacao


def listar_transacoes(db: Session):
    return db.query(models.Transacao).all()


def buscar_transacao(
    transacao_id: int,
    db: Session
):
    transacao = db.query(models.Transacao).filter(
        models.Transacao.id == transacao_id
    ).first()

    if not transacao:
        raise HTTPException(
            status_code=404,
            detail="Transação não encontrada"
        )

    return transacao


def atualizar_transacao(
    transacao_id: int,
    dados: schemas.TransacaoUpdate,
    db: Session
):
    transacao = buscar_transacao(
        transacao_id,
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

    transacao.descricao = dados.descricao
    transacao.valor = dados.valor
    transacao.tipo = dados.tipo
    transacao.cliente_id = dados.cliente_id

    try:
        db.commit()
        db.refresh(transacao)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar transação"
        )

    return transacao


def excluir_transacao(
    transacao_id: int,
    db: Session
):
    transacao = buscar_transacao(
        transacao_id,
        db
    )

    db.delete(transacao)

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao excluir transação"
        )

    return {
        "mensagem": "Transação excluída com sucesso"
    }


def calcular_saldo_cliente(
    cliente_id: int,
    db: Session
):
    cliente = db.query(models.Cliente).filter(
        models.Cliente.id == cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )

    transacoes = db.query(models.Transacao).filter(
        models.Transacao.cliente_id == cliente_id
    ).all()

    entradas = sum(
        transacao.valor
        for transacao in transacoes
        if transacao.tipo == "entrada"
    )

    saidas = sum(
        transacao.valor
        for transacao in transacoes
        if transacao.tipo == "saida"
    )

    saldo = entradas - saidas

    return {
        "cliente_id": cliente_id,
        "entradas": entradas,
        "saidas": saidas,
        "saldo": saldo
    }
    
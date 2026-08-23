from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from .. import models, schemas


def criar_cliente(
    cliente: schemas.ClienteCreate,
    db: Session
):
    novo_cliente = models.Cliente(
        nome=cliente.nome,
        email=cliente.email
    )

    db.add(novo_cliente)

    try:
        db.commit()
        db.refresh(novo_cliente)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
        )

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao salvar cliente"
        )

    return novo_cliente


def listar_clientes(db: Session):
    return db.query(models.Cliente).all()


def buscar_cliente(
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

    return cliente


def atualizar_cliente(
    cliente_id: int,
    dados: schemas.ClienteUpdate,
    db: Session
):
    cliente = buscar_cliente(
        cliente_id,
        db
    )

    cliente.nome = dados.nome
    cliente.email = dados.email

    try:
        db.commit()
        db.refresh(cliente)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
        )

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar cliente"
        )

    return cliente


def excluir_cliente(
    cliente_id: int,
    db: Session
):
    cliente = buscar_cliente(
        cliente_id,
        db
    )

    contas = db.query(models.Conta).filter(
        models.Conta.cliente_id == cliente_id
    ).first()

    transacoes = db.query(models.Transacao).filter(
        models.Transacao.cliente_id == cliente_id
    ).first()

    if contas or transacoes:
        raise HTTPException(
            status_code=400,
            detail=(
                "Cliente possui registros financeiros "
                "e não pode ser excluído"
            )
        )

    db.delete(cliente)

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao excluir cliente"
        )

    return {
        "mensagem": "Cliente excluído com sucesso"
    }
    
    
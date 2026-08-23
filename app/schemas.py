from typing import Literal

from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator
)

class ClienteCreate(BaseModel):
    nome: str
    email: EmailStr


class ClienteUpdate(BaseModel):
    nome: str
    email: EmailStr


class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
 
class ContaCreate(BaseModel):
    descricao: str = Field(min_length=1)
    valor: float = Field(gt=0)
    tipo: Literal["receita", "despesa"]
    paga: bool = False
    cliente_id: int = Field(gt=0)

    @field_validator("descricao")
    @classmethod
    def validar_descricao(cls, valor):
        if not valor.strip():
            raise ValueError("Descrição não pode estar vazia")

        return valor
   
class ContaUpdate(BaseModel):
    descricao: str = Field(min_length=1)
    valor: float = Field(gt=0)
    tipo: Literal["receita", "despesa"]
    paga: bool
    cliente_id: int = Field(gt=0)

    @field_validator("descricao")
    @classmethod
    def validar_descricao(cls, valor):
        if not valor.strip():
            raise ValueError("Descrição não pode estar vazia")

        return valor

class ContaResponse(BaseModel):
    id: int
    descricao: str
    valor: float
    tipo: Literal["receita", "despesa"]
    paga: bool
    cliente_id: int

    model_config = ConfigDict(from_attributes=True)
    
class TransacaoCreate(BaseModel):
    descricao: str = Field(min_length=1)
    valor: float = Field(gt=0)
    tipo: Literal["entrada", "saida"]
    cliente_id: int = Field(gt=0)
    
    @field_validator("descricao")
    @classmethod
    def validar_descricao(cls, valor):
        if not valor.strip():
            raise ValueError("Descrição não pode estar vazia")

        return valor


class TransacaoUpdate(BaseModel):
    descricao: str = Field(min_length=1)
    valor: float = Field(gt=0)
    tipo: Literal["entrada", "saida"]
    cliente_id: int = Field(gt=0)
    
    @field_validator("descricao")
    @classmethod
    def validar_descricao(cls, valor):
        if not valor.strip():
            raise ValueError("Descrição não pode estar vazia")

        return valor

class TransacaoResponse(BaseModel):
    id: int
    descricao: str
    valor: float
    tipo: Literal["entrada", "saida"]
    cliente_id: int

    model_config = ConfigDict(from_attributes=True)   
    
        
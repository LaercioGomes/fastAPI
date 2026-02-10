# app/contas_a_pagar_e_receber/schemas.py
from pydantic import BaseModel
from decimal import Decimal

class ContaBase(BaseModel):
    descricao: str
    valor: Decimal
    tipo: str

class ContaCreate(ContaBase):
    pass

class ContaOut(ContaBase):
    id: int

    class Config:
        from_attributes = True

from decimal import Decimal
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.contas_a_pagar_e_receber.model.conta_a_pagar_receber_model import ContaPagarReceber


router = APIRouter(prefix="/contas-a-pagar-e-receber", tags=["Contas"])


class ContaPagarReceberRequest(BaseModel):
    descricao: str
    valor: Decimal
    tipo: str  # "PAGAR" ou "RECEBER"


class ContaPagarReceberResponse(BaseModel):
    id: int
    descricao: str
    valor: Decimal
    tipo: str

    class Config:
        from_attributes = True  # pydantic v2: permite retornar ORM


@router.get("/", response_model=List[ContaPagarReceberResponse])
def listar_contas(db: Session = Depends(get_db)):
    contas = (
        db.query(ContaPagarReceber)
        .order_by(ContaPagarReceber.id.desc())
        .all()
    )
    return contas


@router.post("/", response_model=ContaPagarReceberResponse, status_code=201)
def criar_conta(conta: ContaPagarReceberRequest, db: Session = Depends(get_db)):
    obj = ContaPagarReceber(**conta.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{conta_id}", response_model=ContaPagarReceberResponse)
def obter_conta(conta_id: int, db: Session = Depends(get_db)):
    obj = db.query(ContaPagarReceber).filter(ContaPagarReceber.id == conta_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    return obj


@router.delete("/{conta_id}")
def deletar_conta(conta_id: int, db: Session = Depends(get_db)):
    obj = db.query(ContaPagarReceber).filter(ContaPagarReceber.id == conta_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    db.delete(obj)
    db.commit()
    return {"ok": True}

from fastapi import APIRouter
from pydantic import BaseModel
from decimal import Decimal
from typing import List

# Instância do Roteador com prefixo
router = APIRouter(prefix="/contas-a-pagar-e-receber")

# Schema para Criação (Request) - Sem o ID, pois é gerado pelo banco [3, 4]
class ContaPagarReceberRequest(BaseModel):
    descricao: str
    valor: Decimal
    tipo: str  # Ex: "PAGAR" ou "RECEBER" [2]

# Schema para Resposta (Response) - Inclui o ID para o cliente [1, 2]
class ContaPagarReceberResponse(BaseModel):
    id: int
    descricao: str
    valor: Decimal
    tipo: str

# Endpoint GET com Documentação Automática (response_model) [5, 6]
@router.get("/", response_model=List[ContaPagarReceberResponse])
def listar_contas():
    # Exemplo de dados retornados conforme o modelo [7]
    return [
        ContaPagarReceberResponse(id=1, descricao="Aluguel", valor=Decimal("1000.50"), tipo="PAGAR"),
        ContaPagarReceberResponse(id=2, descricao="Salário", valor=Decimal("5000.00"), tipo="RECEBER")
    ]

# Endpoint POST com Documentação Automática e Status Code 201 [4, 8]
@router.post("/", response_model=ContaPagarReceberResponse, status_code=201)
def criar_conta(conta: ContaPagarReceberRequest):
    # Simulação de criação com atribuição de ID [4, 8]
    return ContaPagarReceberResponse(
        id=3, 
        descricao=conta.descricao, 
        valor=conta.valor, 
        tipo=conta.tipo
    )
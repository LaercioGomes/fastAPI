from app.core.database import Base, engine

# IMPORTANTE: importe o(s) model(s) para registrar no metadata do SQLAlchemy
from app.contas_a_pagar_e_receber.model.conta_a_pagar_receber_model import ContaPagarReceber  # noqa: F401

def init_db() -> None:
    Base.metadata.create_all(bind=engine)


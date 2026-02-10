import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Carrega variáveis do .env
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL não definida no .env")

# Cria o engine
engine = create_engine(
    DATABASE_URL,
    echo=True,  # mostra SQL no terminal (ótimo para dev)
)

# Fábrica de sessões
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base dos modelos
Base = declarative_base()


# Função para obter sessão do banco (dependency injection)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
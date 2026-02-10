from fastapi import FastAPI
from app.core.init_db import init_db
from app.contas_a_pagar_e_receber.routers import router as contas_router

app = FastAPI(title="Minha API")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def oi_eu_sou_programador():
    return {"message": "Oi, eu sou um programador!"}

app.include_router(contas_router, tags=["Contas"])
app.include_router(contas_router)


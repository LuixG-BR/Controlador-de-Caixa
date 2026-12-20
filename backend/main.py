from fastapi import FastAPI
from dotenv import load_dotenv
import os

from modules.usuario import router as usuarios
from modules.congregacao import router as congregacoes
from modules.lancamento import router as lancamentos
from modules.relatorio import router as relatorio
from modules.auth import router as auth

from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

ORIGENS_PERMITIDAS = [
    origem.strip()
    for origem in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origem.strip()
]

app = FastAPI(title="Controlador de Caixa API")

app.include_router(usuarios.router)
app.include_router(congregacoes.router)
app.include_router(lancamentos.router)
app.include_router(relatorio.router)
app.include_router(auth.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGENS_PERMITIDAS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

@app.get("/")
def inicio():

    return {
        "status":"API funcionando"
    }


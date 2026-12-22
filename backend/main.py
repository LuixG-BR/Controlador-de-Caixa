from fastapi import FastAPI
from dotenv import load_dotenv
import os

from modules.usuario import router as usuarios
from modules.congregacao import router as congregacoes
from modules.lancamento import router as lancamentos
from modules.relatorio import router as relatorio
from modules.auth import router as auth
from modules.sistema import router as sistema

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

TAGS = [
    {"name": "Sistema", "description": "Status da API e do banco de dados."},
    {"name": "Login", "description": "Autenticação e geração do token de acesso."},
    {"name": "Usuários", "description": "Cadastro e administração de usuários. Exclusivo do administrador, exceto `/usuarios/me`."},
    {"name": "Congregação", "description": "Cadastro e administração das congregações."},
    {"name": "Lançamentos", "description": "Créditos e débitos. O tesoureiro enxerga e altera apenas a própria congregação."},
    {"name": "Relatórios", "description": "Consulta consolidada de lançamentos, com resumo de créditos, débitos e saldo."},
]

app = FastAPI(
    title="Controlador de Caixa API",
    description=(
        "**API de gestão financeira para congregações.**"
    ),
    version="0.1.0",
    openapi_tags=TAGS
)

app.include_router(sistema.router)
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
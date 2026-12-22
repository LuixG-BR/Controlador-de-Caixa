from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from core.database import get_db

router = APIRouter(
    tags=["Sistema"]
)


@router.get(
    "/",
    summary="Apresentação da API"
)
def inicio():

    return {
        "nome": "Controlador de Caixa API",
        "status": "online",
        "documentacao": "/docs"
    }
    

@router.get(
    "/health",
    summary="Verifica se a API está no ar"
)
def health():
    return {
        "status": "ok"
    }


@router.get(
    "/health/db",
    summary="Verifica se a API alcança o banco de dados"
)
def health_db(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

    except Exception:
        return JSONResponse(
            status_code=503,
            content={
                "status": "erro",
                "banco": "indisponivel"
            }
        )

    return {
        "status": "ok",
        "banco": "ok"
    }
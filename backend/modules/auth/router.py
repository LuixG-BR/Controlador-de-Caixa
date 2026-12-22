from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from core.database import get_db
from modules.usuario import model

from core.security import (
    verificar_senha,
    criar_hash_senha,
    criar_token
)

HASH_FALSO = criar_hash_senha("senha-que-nao-existe")


router = APIRouter(
    prefix="/auth",
    tags=["Login"]
)

@router.post("/login")
def login(
    dados: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)

):

    usuario = (
        db.query(model.Usuario)
        .filter(
            model.Usuario.login == dados.username
        )
        .first()
    )

    senha_correta = verificar_senha(
        dados.password,
        usuario.senha if usuario else HASH_FALSO
    )

    if not usuario or not senha_correta:
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha inválidos."
        )
    
    if not usuario.status:
        raise HTTPException(
        status_code=403,
        detail="Usuário desativado."
    )

    token = criar_token(
        {
            "sub": usuario.login,
            "id_usuario": usuario.id_usuario,
            "id_perfil": usuario.id_perfil,
            "id_congregacao": usuario.id_congregacao
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
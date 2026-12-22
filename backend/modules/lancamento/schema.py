from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal
from typing import Literal

class LancamentoCreate(BaseModel):

    tipo: Literal["credito", "debito"]
    categoria: str = Field(min_length=1, max_length=100)
    descricao: str | None = Field(default=None, max_length=255)
    valor: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    data: date
    id_congregacao: int | None = None

class LancamentoResponse(BaseModel):

    id_lancamento: int
    tipo: str
    categoria: str
    descricao: str | None
    valor: Decimal
    data: date
    id_usuario: int
    id_congregacao: int

    class Config:

        from_attributes = True
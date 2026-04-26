from pydantic import BaseModel
from decimal import Decimal

class MenuCreate(BaseModel):
    nome: str
    preco: Decimal
    descricao: str | None = None
    url_imagem: str | None = None
    id_categoria: int
    id_estabelecimento: int


class MenuResponse(BaseModel):
    id: int
    nome: str
    preco: Decimal

    class Config:
        orm_mode = True
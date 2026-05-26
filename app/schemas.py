from pydantic import BaseModel
from typing import Optional


class ProductoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    stock: int


class ProductoCrear(ProductoBase):
    pass


class ProductoRespuesta(ProductoBase):
    id: int

    class Config:
        from_attributes = True
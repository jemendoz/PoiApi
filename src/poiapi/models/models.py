from pydantic import BaseModel

class PoI(BaseModel):
    ident: int
    nombre: str|None
    latitud: float
    longitud: float

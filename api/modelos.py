from pydantic import BaseModel

class LeituraRFID(BaseModel):
    id_cartao: str
    timestamp: float

class UsuarioAluguel(BaseModel):
    nome: str
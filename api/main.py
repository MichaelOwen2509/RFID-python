from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="API - Sistema de Biblioteca RFID",
    description="Backend para integração entre o hardware leitor ACR122U e a aplicação Next."
)

# Configuração do CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # IPs específicos aqui
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- BANCO DE DADOS TEMPORÁRIO (Mock) ---
estado_sistema = {"ultimo_livro": None}

usuarios_mock = {
    "pedro": {"status": "autorizado"},
    "lucas": {"status": "negado"}
}

# --- MOLDES DE DADOS (Pydantic) ---
class LeituraRFID(BaseModel):
    id_cartao: str
    timestamp: float

class UsuarioAluguel(BaseModel):
    nome: str


# --- ROTAS ---
@app.post("/receber_leitura")
async def receber_leitura(leitura: LeituraRFID):
    estado_sistema["ultimo_livro"] = leitura.id_cartao
    print(f"[+] Leitura recebida do hardware: {estado_sistema['ultimo_livro']}")
    return {"status": "sucesso"}

@app.get("/verificar_livro")
async def verificar_livro():
    return {"livro_detectado": estado_sistema["ultimo_livro"]}

@app.post("/limpar_leitura")
async def limpar_leitura():
    estado_sistema["ultimo_livro"] = None
    return {"status": "limpo"}

@app.post("/alugar")
async def alugar(usuario: UsuarioAluguel):
    nome_buscado = usuario.nome.lower()
    
    if nome_buscado in usuarios_mock:
        if usuarios_mock[nome_buscado]["status"] == "autorizado":
            return {"mensagem": "Aluguel aprovado com sucesso!"}
        else:
            raise HTTPException(status_code=403, detail="Erro: Usuário com pendências no cadastro.")
    
    raise HTTPException(status_code=404, detail="Erro: Usuário não encontrado.")
from fastapi import APIRouter, HTTPException
from modelos import LeituraRFID, UsuarioAluguel
import banco_dados

router = APIRouter()

@router.post("/receber_leitura")
async def receber_leitura(leitura: LeituraRFID):
    banco_dados.estado_sistema["ultimo_livro"] = leitura.id_cartao
    print(f"[+] Leitura recebida do hardware: {banco_dados.estado_sistema['ultimo_livro']}")
    return {"status": "sucesso"}

@router.get("/verificar_livro")
async def verificar_livro():
    return {"livro_detectado": banco_dados.estado_sistema["ultimo_livro"]}

@router.post("/limpar_leitura")
async def limpar_leitura():
    banco_dados.estado_sistema["ultimo_livro"] = None
    return {"status": "limpo"}

@router.post("/alugar")
async def alugar(usuario: UsuarioAluguel):
    nome_buscado = usuario.nome.lower()
    
    if nome_buscado in banco_dados.usuarios_mock:
        if banco_dados.usuarios_mock[nome_buscado]["status"] == "autorizado":
            return {"mensagem": "Aluguel aprovado com sucesso!"}
        else:
            raise HTTPException(status_code=403, detail="Erro: Usuário com pendências no cadastro.")
    
    raise HTTPException(status_code=404, detail="Erro: Usuário não encontrado.")
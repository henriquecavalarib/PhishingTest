from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,

    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Lista temporária para armazenar os dados coletados (em memória)
dados_coletados = []

@app.get("/api/usuario")
def get_usuario():
    return {
        "email": "henri.barros01@gmail.com",
        "nome": "Henrique Barros",
        "cargo": "Analista de Segurança"
    }

@app.post("/api/coletar")
async def coletar_dados(request: Request):
    # Recebe os dados enviados pelo formulário HTML
    corpo = await request.json()
    dados_coletados.append(corpo)
    
    # Exibe no terminal onde a API está rodando
    print(f"!!! DADOS COLETADOS: {corpo} !!!")
    return {"status": "sucesso", "mensagem": "Dados recebidos"}

@app.get("/api/resultados")
def ver_resultados():
    # Rota para você ver tudo o que foi coletado até agora
    return {"vítimas": dados_coletados}
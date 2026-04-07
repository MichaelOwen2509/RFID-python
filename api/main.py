from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from rotas import router as rotas_biblioteca

app = FastAPI(
    title="API - Sistema de Biblioteca RFID",
    description="Backend para integração entre o hardware leitor ACR122U e a aplicação Next.js."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rotas_biblioteca)
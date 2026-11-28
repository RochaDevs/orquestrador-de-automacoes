from fastapi import FastAPI
import os
import psycopg

app = FastAPI()

@app.get("/health")
async def health():

    # Obtém a string_connection do db do .env
    url = os.environ["DATABASE_URL"]

    try: 
        
        with psycopg.connect(url, connect_timeout=3) as conexao:
            conexao.execute("SELECT 1")

        banco = "ok"

    except psycopg.Error:
        banco = "erro"

    
    return {
        "status": "ok",
        "banco": banco
    }
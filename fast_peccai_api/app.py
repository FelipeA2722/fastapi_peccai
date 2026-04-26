from fastapi import FastAPI
from fast_peccai_api.routers import router as peccai_router

app = FastAPI(
    title="Peccai API",
    version="1.0.0",
    description="Documentação da API"
)

app.include_router(peccai_router)

@app.get("/")
def root():
    return {"message": "Agora vai!"}
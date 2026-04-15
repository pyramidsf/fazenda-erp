from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from backend.database import engine, Base
from backend.routers import financeiro, estoque, rh, producao, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ERP Fazenda", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(financeiro.router, prefix="/api/financeiro", tags=["Financeiro"])
app.include_router(estoque.router, prefix="/api/estoque", tags=["Estoque"])
app.include_router(rh.router, prefix="/api/rh", tags=["RH"])
app.include_router(producao.router, prefix="/api/producao", tags=["Produção"])

frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def serve_frontend():
    return FileResponse(os.path.join(frontend_path, "index.html"))

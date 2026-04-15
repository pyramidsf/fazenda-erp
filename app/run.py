"""
Inicializador do ERP Fazenda.
Execute: python run.py
Acesse: http://localhost:8000
"""
import uvicorn
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("=" * 50)
    print("  🌱 ERP Fazenda — Iniciando...")
    print("  Acesse: http://localhost:8000")
    print("  Docs API: http://localhost:8000/docs")
    print("  Ctrl+C para encerrar")
    print("=" * 50)
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        app_dir=os.path.dirname(os.path.abspath(__file__))
    )

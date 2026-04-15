from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.database import get_db
from backend import models, schemas

router = APIRouter()

# Categorias
@router.get("/categorias", response_model=List[schemas.CategoriaFinanceiroOut])
def listar_categorias(db: Session = Depends(get_db)):
    return db.query(models.CategoriaFinanceiro).all()

@router.post("/categorias", response_model=schemas.CategoriaFinanceiroOut)
def criar_categoria(data: schemas.CategoriaFinanceiroCreate, db: Session = Depends(get_db)):
    obj = models.CategoriaFinanceiro(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/categorias/{id}")
def deletar_categoria(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.CategoriaFinanceiro).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

# Lançamentos
@router.get("/lancamentos", response_model=List[schemas.LancamentoOut])
def listar_lancamentos(
    tipo: Optional[str] = None,
    mes: Optional[int] = None,
    ano: Optional[int] = None,
    db: Session = Depends(get_db)
):
    q = db.query(models.Lancamento)
    if tipo: q = q.filter(models.Lancamento.tipo == tipo)
    if mes: q = q.filter(models.Lancamento.data.like(f"%-{mes:02d}-%") if hasattr(models.Lancamento.data, 'like') else models.Lancamento.data)
    return q.order_by(models.Lancamento.data.desc()).all()

@router.post("/lancamentos", response_model=schemas.LancamentoOut)
def criar_lancamento(data: schemas.LancamentoCreate, db: Session = Depends(get_db)):
    obj = models.Lancamento(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/lancamentos/{id}", response_model=schemas.LancamentoOut)
def atualizar_lancamento(id: int, data: schemas.LancamentoCreate, db: Session = Depends(get_db)):
    obj = db.query(models.Lancamento).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/lancamentos/{id}")
def deletar_lancamento(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Lancamento).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

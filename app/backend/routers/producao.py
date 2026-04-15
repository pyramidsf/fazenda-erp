from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.database import get_db
from backend import models, schemas

router = APIRouter()

# Talhões
@router.get("/talhoes", response_model=List[schemas.TalhaoOut])
def listar_talhoes(db: Session = Depends(get_db)):
    return db.query(models.Talhao).order_by(models.Talhao.nome).all()

@router.post("/talhoes", response_model=schemas.TalhaoOut)
def criar_talhao(data: schemas.TalhaoCreate, db: Session = Depends(get_db)):
    obj = models.Talhao(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/talhoes/{id}", response_model=schemas.TalhaoOut)
def atualizar_talhao(id: int, data: schemas.TalhaoCreate, db: Session = Depends(get_db)):
    obj = db.query(models.Talhao).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/talhoes/{id}")
def deletar_talhao(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Talhao).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

# Safras
@router.get("/safras", response_model=List[schemas.SafraOut])
def listar_safras(status: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(models.Safra)
    if status: q = q.filter(models.Safra.status == status)
    return q.order_by(models.Safra.data_plantio.desc()).all()

@router.post("/safras", response_model=schemas.SafraOut)
def criar_safra(data: schemas.SafraCreate, db: Session = Depends(get_db)):
    obj = models.Safra(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/safras/{id}", response_model=schemas.SafraOut)
def atualizar_safra(id: int, data: schemas.SafraCreate, db: Session = Depends(get_db)):
    obj = db.query(models.Safra).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/safras/{id}")
def deletar_safra(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Safra).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

# Aplicações de campo
@router.get("/aplicacoes", response_model=List[schemas.AplicacaoCampoOut])
def listar_aplicacoes(safra_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(models.AplicacaoCampo)
    if safra_id: q = q.filter(models.AplicacaoCampo.safra_id == safra_id)
    return q.order_by(models.AplicacaoCampo.data.desc()).all()

@router.post("/aplicacoes", response_model=schemas.AplicacaoCampoOut)
def criar_aplicacao(data: schemas.AplicacaoCampoCreate, db: Session = Depends(get_db)):
    obj = models.AplicacaoCampo(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/aplicacoes/{id}")
def deletar_aplicacao(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.AplicacaoCampo).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

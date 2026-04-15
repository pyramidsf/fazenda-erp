from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend import models, schemas

router = APIRouter()

@router.get("/itens", response_model=List[schemas.ItemEstoqueOut])
def listar_itens(db: Session = Depends(get_db)):
    return db.query(models.ItemEstoque).order_by(models.ItemEstoque.nome).all()

@router.get("/alertas")
def alertas_estoque(db: Session = Depends(get_db)):
    itens = db.query(models.ItemEstoque).filter(
        models.ItemEstoque.quantidade_atual <= models.ItemEstoque.quantidade_minima,
        models.ItemEstoque.quantidade_minima > 0
    ).all()
    return itens

@router.post("/itens", response_model=schemas.ItemEstoqueOut)
def criar_item(data: schemas.ItemEstoqueCreate, db: Session = Depends(get_db)):
    obj = models.ItemEstoque(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/itens/{id}", response_model=schemas.ItemEstoqueOut)
def atualizar_item(id: int, data: schemas.ItemEstoqueCreate, db: Session = Depends(get_db)):
    obj = db.query(models.ItemEstoque).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/itens/{id}")
def deletar_item(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.ItemEstoque).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

@router.get("/movimentacoes", response_model=List[schemas.MovimentacaoOut])
def listar_movimentacoes(item_id: int = None, db: Session = Depends(get_db)):
    q = db.query(models.MovimentacaoEstoque)
    if item_id: q = q.filter(models.MovimentacaoEstoque.item_id == item_id)
    return q.order_by(models.MovimentacaoEstoque.data.desc()).all()

@router.post("/movimentacoes", response_model=schemas.MovimentacaoOut)
def registrar_movimentacao(data: schemas.MovimentacaoCreate, db: Session = Depends(get_db)):
    item = db.query(models.ItemEstoque).get(data.item_id)
    if not item: raise HTTPException(404, "Item não encontrado")
    
    if data.tipo == "entrada":
        item.quantidade_atual += data.quantidade
    elif data.tipo == "saida":
        if item.quantidade_atual < data.quantidade:
            raise HTTPException(400, "Quantidade insuficiente em estoque")
        item.quantidade_atual -= data.quantidade
    # ajuste: set diretamente na quantidade
    
    obj = models.MovimentacaoEstoque(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

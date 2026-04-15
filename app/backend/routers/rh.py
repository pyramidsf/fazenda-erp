from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from backend.database import get_db
from backend import models, schemas

router = APIRouter()

@router.get("/funcionarios", response_model=List[schemas.FuncionarioOut])
def listar_funcionarios(ativo: Optional[bool] = None, db: Session = Depends(get_db)):
    q = db.query(models.Funcionario)
    if ativo is not None: q = q.filter(models.Funcionario.ativo == ativo)
    return q.order_by(models.Funcionario.nome).all()

@router.post("/funcionarios", response_model=schemas.FuncionarioOut)
def criar_funcionario(data: schemas.FuncionarioCreate, db: Session = Depends(get_db)):
    obj = models.Funcionario(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/funcionarios/{id}", response_model=schemas.FuncionarioOut)
def atualizar_funcionario(id: int, data: schemas.FuncionarioCreate, db: Session = Depends(get_db)):
    obj = db.query(models.Funcionario).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    for k, v in data.dict().items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/funcionarios/{id}")
def deletar_funcionario(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.Funcionario).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

@router.get("/ponto", response_model=List[schemas.RegistroPontoOut])
def listar_ponto(funcionario_id: Optional[int] = None, mes: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(models.RegistroPonto)
    if funcionario_id: q = q.filter(models.RegistroPonto.funcionario_id == funcionario_id)
    return q.order_by(models.RegistroPonto.data.desc()).all()

@router.post("/ponto", response_model=schemas.RegistroPontoOut)
def registrar_ponto(data: schemas.RegistroPontoCreate, db: Session = Depends(get_db)):
    obj = models.RegistroPonto(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.delete("/ponto/{id}")
def deletar_ponto(id: int, db: Session = Depends(get_db)):
    obj = db.query(models.RegistroPonto).get(id)
    if not obj: raise HTTPException(404, "Não encontrado")
    db.delete(obj); db.commit()
    return {"ok": True}

@router.get("/folha/{mes}/{ano}")
def calcular_folha(mes: int, ano: int, db: Session = Depends(get_db)):
    funcionarios = db.query(models.Funcionario).filter(models.Funcionario.ativo == True).all()
    resultado = []
    for f in funcionarios:
        registros = db.query(models.RegistroPonto).filter(
            models.RegistroPonto.funcionario_id == f.id,
            func.strftime('%Y', models.RegistroPonto.data) == str(ano),
            func.strftime('%m', models.RegistroPonto.data) == f"{mes:02d}"
        ).all()
        total_horas = sum(r.horas_trabalhadas for r in registros)
        total_extras = sum(r.hora_extra for r in registros)
        valor_hora_extra = (f.salario_base / 220) * 1.5 if f.salario_base > 0 else 0
        total_extras_valor = total_extras * valor_hora_extra
        resultado.append({
            "funcionario_id": f.id,
            "nome": f.nome,
            "tipo_contrato": f.tipo_contrato,
            "salario_base": f.salario_base,
            "horas_trabalhadas": total_horas,
            "horas_extras": total_extras,
            "valor_horas_extras": total_extras_valor,
            "total_bruto": f.salario_base + total_extras_valor,
        })
    return resultado

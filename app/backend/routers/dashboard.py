from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.database import get_db
from backend import models
from datetime import date

router = APIRouter()

@router.get("/resumo")
def resumo_dashboard(db: Session = Depends(get_db)):
    hoje = date.today()
    mes_atual = hoje.month
    ano_atual = hoje.year

    # Financeiro
    receitas = db.query(func.sum(models.Lancamento.valor)).filter(
        models.Lancamento.tipo == "receita",
        func.strftime('%Y', models.Lancamento.data) == str(ano_atual),
        func.strftime('%m', models.Lancamento.data) == f"{mes_atual:02d}"
    ).scalar() or 0

    despesas = db.query(func.sum(models.Lancamento.valor)).filter(
        models.Lancamento.tipo == "despesa",
        func.strftime('%Y', models.Lancamento.data) == str(ano_atual),
        func.strftime('%m', models.Lancamento.data) == f"{mes_atual:02d}"
    ).scalar() or 0

    # Estoque
    total_itens = db.query(func.count(models.ItemEstoque.id)).scalar() or 0
    itens_abaixo_minimo = db.query(func.count(models.ItemEstoque.id)).filter(
        models.ItemEstoque.quantidade_atual <= models.ItemEstoque.quantidade_minima,
        models.ItemEstoque.quantidade_minima > 0
    ).scalar() or 0

    # RH
    funcionarios_ativos = db.query(func.count(models.Funcionario.id)).filter(
        models.Funcionario.ativo == True
    ).scalar() or 0

    # Produção
    safras_ativas = db.query(func.count(models.Safra.id)).filter(
        models.Safra.status == "em_andamento"
    ).scalar() or 0
    safras_planejadas = db.query(func.count(models.Safra.id)).filter(
        models.Safra.status == "planejada"
    ).scalar() or 0

    # Últimos lançamentos
    ultimos_lancamentos = db.query(models.Lancamento).order_by(
        models.Lancamento.criado_em.desc()
    ).limit(5).all()

    return {
        "financeiro": {
            "receitas_mes": receitas,
            "despesas_mes": despesas,
            "saldo_mes": receitas - despesas,
        },
        "estoque": {
            "total_itens": total_itens,
            "itens_abaixo_minimo": itens_abaixo_minimo,
        },
        "rh": {
            "funcionarios_ativos": funcionarios_ativos,
        },
        "producao": {
            "safras_ativas": safras_ativas,
            "safras_planejadas": safras_planejadas,
        },
        "ultimos_lancamentos": [
            {
                "id": l.id,
                "descricao": l.descricao,
                "valor": l.valor,
                "tipo": l.tipo,
                "data": str(l.data),
            } for l in ultimos_lancamentos
        ]
    }

@router.get("/fluxo-caixa")
def fluxo_caixa(ano: int = None, db: Session = Depends(get_db)):
    if not ano:
        ano = date.today().year
    resultado = []
    for mes in range(1, 13):
        rec = db.query(func.sum(models.Lancamento.valor)).filter(
            models.Lancamento.tipo == "receita",
            func.strftime('%Y', models.Lancamento.data) == str(ano),
            func.strftime('%m', models.Lancamento.data) == f"{mes:02d}"
        ).scalar() or 0
        desp = db.query(func.sum(models.Lancamento.valor)).filter(
            models.Lancamento.tipo == "despesa",
            func.strftime('%Y', models.Lancamento.data) == str(ano),
            func.strftime('%m', models.Lancamento.data) == f"{mes:02d}"
        ).scalar() or 0
        resultado.append({"mes": mes, "receitas": rec, "despesas": desp, "saldo": rec - desp})
    return resultado

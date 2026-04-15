from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
from backend.models import TipoLancamento, CategoriaEstoque, TipoMovimentacao, TipoContrato, StatusSafra

class CategoriaFinanceiroCreate(BaseModel):
    nome: str
    tipo: TipoLancamento

class CategoriaFinanceiroOut(CategoriaFinanceiroCreate):
    id: int
    class Config:
        orm_mode = True

class LancamentoCreate(BaseModel):
    descricao: str
    valor: float
    tipo: TipoLancamento
    data: date
    categoria_id: Optional[int] = None
    observacoes: Optional[str] = None

class LancamentoOut(LancamentoCreate):
    id: int
    criado_em: Optional[datetime] = None
    categoria: Optional[CategoriaFinanceiroOut] = None
    class Config:
        orm_mode = True

class ItemEstoqueCreate(BaseModel):
    nome: str
    categoria: CategoriaEstoque
    unidade: str
    quantidade_atual: float = 0
    quantidade_minima: float = 0
    preco_unitario: float = 0
    fornecedor: Optional[str] = None
    observacoes: Optional[str] = None

class ItemEstoqueOut(ItemEstoqueCreate):
    id: int
    criado_em: Optional[datetime] = None
    class Config:
        orm_mode = True

class MovimentacaoCreate(BaseModel):
    item_id: int
    tipo: TipoMovimentacao
    quantidade: float
    data: date
    motivo: Optional[str] = None
    safra_id: Optional[int] = None

class MovimentacaoOut(MovimentacaoCreate):
    id: int
    criado_em: Optional[datetime] = None
    class Config:
        orm_mode = True

class FuncionarioCreate(BaseModel):
    nome: str
    cpf: Optional[str] = None
    funcao: str
    tipo_contrato: TipoContrato
    salario_base: float = 0
    data_admissao: date
    data_demissao: Optional[date] = None
    ativo: bool = True
    telefone: Optional[str] = None
    observacoes: Optional[str] = None

class FuncionarioOut(FuncionarioCreate):
    id: int
    criado_em: Optional[datetime] = None
    class Config:
        orm_mode = True

class RegistroPontoCreate(BaseModel):
    funcionario_id: int
    data: date
    horas_trabalhadas: float
    hora_extra: float = 0
    observacoes: Optional[str] = None

class RegistroPontoOut(RegistroPontoCreate):
    id: int
    criado_em: Optional[datetime] = None
    class Config:
        orm_mode = True

class TalhaoCreate(BaseModel):
    nome: str
    area_hectares: float
    descricao: Optional[str] = None

class TalhaoOut(TalhaoCreate):
    id: int
    class Config:
        orm_mode = True

class SafraCreate(BaseModel):
    talhao_id: int
    cultura: str
    data_plantio: Optional[date] = None
    data_colheita_prevista: Optional[date] = None
    data_colheita_real: Optional[date] = None
    producao_kg: Optional[float] = None
    status: StatusSafra = StatusSafra.planejada
    observacoes: Optional[str] = None

class SafraOut(SafraCreate):
    id: int
    criado_em: Optional[datetime] = None
    talhao: Optional[TalhaoOut] = None
    class Config:
        orm_mode = True

class AplicacaoCampoCreate(BaseModel):
    safra_id: int
    item_estoque_id: Optional[int] = None
    tipo_operacao: str
    data: date
    quantidade_utilizada: Optional[float] = None
    responsavel: Optional[str] = None
    observacoes: Optional[str] = None

class AplicacaoCampoOut(AplicacaoCampoCreate):
    id: int
    criado_em: Optional[datetime] = None
    class Config:
        orm_mode = True

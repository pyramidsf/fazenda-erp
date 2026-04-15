from __future__ import annotations
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey, Text, Enum, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.database import Base
import enum


class TipoLancamento(str, enum.Enum):
    receita = "receita"
    despesa = "despesa"

class CategoriaFinanceiro(Base):
    __tablename__ = "categorias_financeiro"
    id: int = Column(Integer, primary_key=True, index=True)
    nome: str = Column(String(100), nullable=False)
    tipo: str = Column(Enum(TipoLancamento), nullable=False)
    lancamentos = relationship("Lancamento", back_populates="categoria")

class Lancamento(Base):
    __tablename__ = "lancamentos"
    id: int = Column(Integer, primary_key=True, index=True)
    descricao: str = Column(String(255), nullable=False)
    valor: float = Column(Float, nullable=False)
    tipo: str = Column(Enum(TipoLancamento), nullable=False)
    data = Column(Date, nullable=False)
    categoria_id: int = Column(Integer, ForeignKey("categorias_financeiro.id"), nullable=True)
    observacoes: str = Column(Text, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    categoria = relationship("CategoriaFinanceiro", back_populates="lancamentos")


class CategoriaEstoque(str, enum.Enum):
    insumo = "insumo"
    equipamento = "equipamento"
    combustivel = "combustivel"
    semente = "semente"
    outro = "outro"

class ItemEstoque(Base):
    __tablename__ = "itens_estoque"
    id: int = Column(Integer, primary_key=True, index=True)
    nome: str = Column(String(150), nullable=False)
    categoria: str = Column(Enum(CategoriaEstoque), nullable=False)
    unidade: str = Column(String(20), nullable=False)
    quantidade_atual: float = Column(Float, default=0)
    quantidade_minima: float = Column(Float, default=0)
    preco_unitario: float = Column(Float, default=0)
    fornecedor: str = Column(String(150), nullable=True)
    observacoes: str = Column(Text, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    movimentacoes = relationship("MovimentacaoEstoque", back_populates="item")

class TipoMovimentacao(str, enum.Enum):
    entrada = "entrada"
    saida = "saida"
    ajuste = "ajuste"

class MovimentacaoEstoque(Base):
    __tablename__ = "movimentacoes_estoque"
    id: int = Column(Integer, primary_key=True, index=True)
    item_id: int = Column(Integer, ForeignKey("itens_estoque.id"), nullable=False)
    tipo: str = Column(Enum(TipoMovimentacao), nullable=False)
    quantidade: float = Column(Float, nullable=False)
    data = Column(Date, nullable=False)
    motivo: str = Column(String(255), nullable=True)
    safra_id: int = Column(Integer, ForeignKey("safras.id"), nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    item = relationship("ItemEstoque", back_populates="movimentacoes")
    safra = relationship("Safra")


class TipoContrato(str, enum.Enum):
    clt = "clt"
    temporario = "temporario"
    diarista = "diarista"
    autonomo = "autonomo"

class Funcionario(Base):
    __tablename__ = "funcionarios"
    id: int = Column(Integer, primary_key=True, index=True)
    nome: str = Column(String(200), nullable=False)
    cpf: str = Column(String(14), unique=True, nullable=True)
    funcao: str = Column(String(100), nullable=False)
    tipo_contrato: str = Column(Enum(TipoContrato), nullable=False)
    salario_base: float = Column(Float, default=0)
    data_admissao = Column(Date, nullable=False)
    data_demissao = Column(Date, nullable=True)
    ativo: bool = Column(Boolean, default=True)
    telefone: str = Column(String(20), nullable=True)
    observacoes: str = Column(Text, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    registros_ponto = relationship("RegistroPonto", back_populates="funcionario")

class RegistroPonto(Base):
    __tablename__ = "registros_ponto"
    id: int = Column(Integer, primary_key=True, index=True)
    funcionario_id: int = Column(Integer, ForeignKey("funcionarios.id"), nullable=False)
    data = Column(Date, nullable=False)
    horas_trabalhadas: float = Column(Float, nullable=False)
    hora_extra: float = Column(Float, default=0)
    observacoes: str = Column(String(255), nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    funcionario = relationship("Funcionario", back_populates="registros_ponto")


class Talhao(Base):
    __tablename__ = "talhoes"
    id: int = Column(Integer, primary_key=True, index=True)
    nome: str = Column(String(100), nullable=False)
    area_hectares: float = Column(Float, nullable=False)
    descricao: str = Column(Text, nullable=True)
    safras = relationship("Safra", back_populates="talhao")

class StatusSafra(str, enum.Enum):
    planejada = "planejada"
    em_andamento = "em_andamento"
    colhida = "colhida"
    cancelada = "cancelada"

class Safra(Base):
    __tablename__ = "safras"
    id: int = Column(Integer, primary_key=True, index=True)
    talhao_id: int = Column(Integer, ForeignKey("talhoes.id"), nullable=False)
    cultura: str = Column(String(100), nullable=False)
    data_plantio = Column(Date, nullable=True)
    data_colheita_prevista = Column(Date, nullable=True)
    data_colheita_real = Column(Date, nullable=True)
    producao_kg: float = Column(Float, nullable=True)
    status: str = Column(Enum(StatusSafra), default=StatusSafra.planejada)
    observacoes: str = Column(Text, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    talhao = relationship("Talhao", back_populates="safras")

class AplicacaoCampo(Base):
    __tablename__ = "aplicacoes_campo"
    id: int = Column(Integer, primary_key=True, index=True)
    safra_id: int = Column(Integer, ForeignKey("safras.id"), nullable=False)
    item_estoque_id: int = Column(Integer, ForeignKey("itens_estoque.id"), nullable=True)
    tipo_operacao: str = Column(String(100), nullable=False)
    data = Column(Date, nullable=False)
    quantidade_utilizada: float = Column(Float, nullable=True)
    responsavel: str = Column(String(150), nullable=True)
    observacoes: str = Column(Text, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())
    safra = relationship("Safra")
    item_estoque = relationship("ItemEstoque")
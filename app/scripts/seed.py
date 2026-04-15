"""
Script para popular o banco com dados de exemplo.
Execute: python scripts/seed.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import date, timedelta
from backend.database import SessionLocal, engine, Base
from backend import models

Base.metadata.create_all(bind=engine)
db = SessionLocal()

print("Populando banco com dados de exemplo...")

# Categorias financeiras
cats = [
    models.CategoriaFinanceiro(nome="Venda de Grãos", tipo="receita"),
    models.CategoriaFinanceiro(nome="Arrendamento", tipo="receita"),
    models.CategoriaFinanceiro(nome="Insumos Agrícolas", tipo="despesa"),
    models.CategoriaFinanceiro(nome="Combustível", tipo="despesa"),
    models.CategoriaFinanceiro(nome="Manutenção Máquinas", tipo="despesa"),
    models.CategoriaFinanceiro(nome="Folha de Pagamento", tipo="despesa"),
]
db.add_all(cats); db.commit()

# Lançamentos (últimos 3 meses)
hoje = date.today()
lancamentos = [
    models.Lancamento(descricao="Venda soja safra 23/24", valor=85000, tipo="receita", data=hoje - timedelta(days=60), categoria_id=1),
    models.Lancamento(descricao="Arrendamento Talhão C", valor=12000, tipo="receita", data=hoje - timedelta(days=45), categoria_id=2),
    models.Lancamento(descricao="Compra fertilizante MAP", valor=18500, tipo="despesa", data=hoje - timedelta(days=30), categoria_id=3),
    models.Lancamento(descricao="Diesel tanque", valor=4200, tipo="despesa", data=hoje - timedelta(days=20), categoria_id=4),
    models.Lancamento(descricao="Troca óleo trator", valor=1800, tipo="despesa", data=hoje - timedelta(days=10), categoria_id=5),
    models.Lancamento(descricao="Folha março", valor=9500, tipo="despesa", data=hoje - timedelta(days=5), categoria_id=6),
    models.Lancamento(descricao="Venda milho", valor=32000, tipo="receita", data=hoje - timedelta(days=3), categoria_id=1),
]
db.add_all(lancamentos); db.commit()

# Itens de estoque
itens = [
    models.ItemEstoque(nome="Ureia 45%", categoria="insumo", unidade="sc", quantidade_atual=80, quantidade_minima=20, preco_unitario=120, fornecedor="Agro Norte"),
    models.ItemEstoque(nome="MAP Fertilizante", categoria="insumo", unidade="sc", quantidade_atual=15, quantidade_minima=20, preco_unitario=180, fornecedor="AgroSul"),
    models.ItemEstoque(nome="Glifosato 480", categoria="insumo", unidade="L", quantidade_atual=200, quantidade_minima=50, preco_unitario=22, fornecedor="Defensivos BR"),
    models.ItemEstoque(nome="Semente Soja M8", categoria="semente", unidade="sc", quantidade_atual=120, quantidade_minima=100, preco_unitario=320, fornecedor="Sementes X"),
    models.ItemEstoque(nome="Diesel S-10", categoria="combustivel", unidade="L", quantidade_atual=800, quantidade_minima=500, preco_unitario=6.20, fornecedor="Posto Rural"),
    models.ItemEstoque(nome="Pulverizador 800L", categoria="equipamento", unidade="un", quantidade_atual=1, quantidade_minima=0, preco_unitario=8500, fornecedor="Maqagro"),
]
db.add_all(itens); db.commit()

# Funcionários
funcionarios = [
    models.Funcionario(nome="João Batista Silva", cpf="111.222.333-44", funcao="Tratorista", tipo_contrato="clt", salario_base=2800, data_admissao=date(2022, 3, 1), telefone="(65) 99123-4567"),
    models.Funcionario(nome="Maria Aparecida Costa", cpf="222.333.444-55", funcao="Auxiliar Administrativo", tipo_contrato="clt", salario_base=2200, data_admissao=date(2021, 7, 15)),
    models.Funcionario(nome="Pedro Oliveira", funcao="Operador de Máquinas", tipo_contrato="temporario", salario_base=2500, data_admissao=date(2024, 1, 10)),
    models.Funcionario(nome="Ana Lima", funcao="Técnica Agrícola", tipo_contrato="autonomo", salario_base=4500, data_admissao=date(2023, 9, 1)),
]
db.add_all(funcionarios); db.commit()

# Registros de ponto (semana atual)
for func_id in [1, 2, 3]:
    for dias_atras in range(5):
        db.add(models.RegistroPonto(
            funcionario_id=func_id,
            data=hoje - timedelta(days=dias_atras),
            horas_trabalhadas=8.0,
            hora_extra=0.5 if dias_atras == 0 else 0
        ))
db.commit()

# Talhões
talhoes = [
    models.Talhao(nome="Talhão A", area_hectares=45.5, descricao="Área plana, solo argiloso"),
    models.Talhao(nome="Talhão B", area_hectares=32.0, descricao="Área com curvas de nível"),
    models.Talhao(nome="Talhão C", area_hectares=68.0, descricao="Área arrendada — vizinho"),
    models.Talhao(nome="Talhão D", area_hectares=18.5, descricao="Reserva / pastagem"),
]
db.add_all(talhoes); db.commit()

# Safras
safras = [
    models.Safra(talhao_id=1, cultura="Soja", data_plantio=date(2024, 10, 15), data_colheita_prevista=date(2025, 3, 20), status="em_andamento"),
    models.Safra(talhao_id=2, cultura="Milho 2ª safra", data_plantio=date(2025, 1, 10), data_colheita_prevista=date(2025, 6, 30), status="em_andamento"),
    models.Safra(talhao_id=3, cultura="Soja", data_plantio=date(2024, 11, 5), data_colheita_prevista=date(2025, 4, 10), status="planejada"),
    models.Safra(talhao_id=1, cultura="Soja 23/24", data_plantio=date(2023, 10, 12), data_colheita_real=date(2024, 3, 18), producao_kg=148500, status="colhida"),
]
db.add_all(safras); db.commit()

# Aplicações de campo
aplicacoes = [
    models.AplicacaoCampo(safra_id=1, tipo_operacao="Plantio", data=date(2024, 10, 15), responsavel="João Batista Silva", item_estoque_id=4, quantidade_utilizada=60),
    models.AplicacaoCampo(safra_id=1, tipo_operacao="Adubação base", data=date(2024, 10, 15), responsavel="João Batista Silva", item_estoque_id=2, quantidade_utilizada=25),
    models.AplicacaoCampo(safra_id=1, tipo_operacao="Dessecação", data=date(2024, 10, 5), responsavel="Pedro Oliveira", item_estoque_id=3, quantidade_utilizada=45),
]
db.add_all(aplicacoes); db.commit()

db.close()
print("✅ Banco populado com sucesso! Execute 'python run.py' e acesse http://localhost:8000")

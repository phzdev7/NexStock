from models.produto import Produto
from repositories.produto_repository import ProdutoRepository


produto = Produto(
    nome="Arroz 5kg",
    codigo="ARZ001",
    categoria="Mercearia",
    quantidade=30,
    preco_custo=22.00,
    preco_venda=29.90,
    estoque_minimo=5
)

repository = ProdutoRepository()

resultado = repository.cadastrar(produto)

if resultado:
    print("Produto cadastrado com sucesso!")
else:
    print("Não foi possível cadastrar o produto.")
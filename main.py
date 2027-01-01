from repositories.produto_repository import ProdutoRepository
from models.produto import Produto

repository = ProdutoRepository()

produto = Produto(
    nome="Arroz Integral",
    codigo="001",
    categoria="Alimentos",
    quantidade=50,
    preco_custo=20,
    preco_venda=28,
    estoque_minimo=10,
    id=1
)

resultado = repository.atualizar(produto)

print("Produto atualizado!" if resultado else "Não foi possível atualizar.")

class Produto:

    def __init__(
        self,
        nome,
        codigo,
        categoria,
        quantidade,
        preco_custo,
        preco_venda,
        estoque_minimo,
        validade=None,
        id=None
    ):
        self.id = id
        self.nome = nome
        self.codigo = codigo
        self.categoria = categoria
        self.quantidade = quantidade
        self.preco_custo = preco_custo
        self.preco_venda = preco_venda
        self.estoque_minimo = estoque_minimo
        self.validade = validade
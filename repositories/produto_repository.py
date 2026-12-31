#É ele que vai fazer a
#  comunicação entre nossos objetos Python e o banco MySQL.

from database.connection import conectar


class ProdutoRepository:

    def cadastrar(self, produto):
        conexao = conectar()

        if conexao is None:
            return False

        try:
            cursor = conexao.cursor()

            sql = """
                INSERT INTO produtos (
                    nome,
                    codigo,
                    categoria,
                    quantidade,
                    preco_custo,
                    preco_venda,
                    estoque_minimo,
                    validade
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            valores = (
                produto.nome,
                produto.codigo,
                produto.categoria,
                produto.quantidade,
                produto.preco_custo,
                produto.preco_venda,
                produto.estoque_minimo,
                produto.validade
            )

            cursor.execute(sql, valores)
            conexao.commit()

            return True

        except Exception as erro:
            print(f"Erro ao cadastrar produto: {erro}")
            return False

        finally:
            if conexao.is_connected():
                cursor.close()
                conexao.close()
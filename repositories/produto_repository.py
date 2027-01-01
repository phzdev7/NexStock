#É ele que vai fazer a
#  comunicação entre nossos objetos Python e o banco MySQL.

from database.connection import conectar


class ProdutoRepository:

    #===============================
    #          CADASTRAR
    #==============================

    def cadastrar(self, produto):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = None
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
          if cursor is not None:
              cursor.close()

          if conexao.is_connected():
              conexao.close()

    #===============================
    #             LER
    #==============================

    def listar_todos(self):
        conexao = conectar()
        
        if conexao is None:
            return []

        cursor = None
        
        try:
            cursor = conexao.cursor(dictionary=True)

            sql = "SELECT * FROM produtos"

            cursor.execute(sql)

            produtos = cursor.fetchall()

            return produtos
        except Exception as erro:
            print(f'Erro ao listar produtos: {erro}')
            return[]

        finally:
            if cursor is not None:
                cursor.close()

            if conexao.is_connected():
                conexao.close()


    #===============================
    #         ATUALIZAR
    #==============================
    def atualizar(self, produto):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = None
        try:
            cursor = conexao.cursor()

            sql = """
                UPDATE produtos
                SET
                    nome = %s,
                    codigo = %s,
                    categoria = %s,
                    quantidade = %s,
                    preco_custo = %s,
                    preco_venda = %s,
                    estoque_minimo = %s,
                    validade = %s
                WHERE id = %s
            """        
            valores = (
                produto.nome,
                produto.codigo,
                produto.categoria,
                produto.quantidade,
                produto.preco_custo,
                produto.preco_venda,
                produto.estoque_minimo,
                produto.validade,
                produto.id
            )

            cursor.execute(sql, valores)
            conexao.commit()

            return cursor.rowcount > 0

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao atualizar produto: {erro}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if conexao.is_connected():
                conexao.close()

    #===============================
    #           APAGAR
    #==============================
def excluir(self, produto_id):
    conexao = conectar()

    if conexao is None:
        return False

    cursor = None

    try:
        cursor = conexao.cursor()

        sql = "DELETE FROM produtos WHERE id = %s"

        cursor.execute(sql, (produto_id,))
        conexao.commit()

        return cursor.rowcount > 0

    except Exception as erro:
        conexao.rollback()
        print(f"Erro ao excluir produto: {erro}")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if conexao.is_connected():
            conexao.close()

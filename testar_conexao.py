from database.connection import conectar

conexao = conectar()

if conexao:
    print("Conexão com MySQL realizada com sucesso!")
    conexao.close()
else:
    print("Não foi possível conectar ao banco.")
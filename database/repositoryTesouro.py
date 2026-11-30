from database.connection import get_db_connection()
from entities.tesouro import Tesouro

class CrudTesouro:
        def create(self, tesouro):
            
        connection = get_db_connection()
        try:
            cursor = connection.execute("INSERT INTO tesouro (nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)",(tesouro.nome, tesouro.valor, tesouro.encontrado, tesouro.raridade))            
            connection.commit()
            
            return cursor.lastrowid
        finally:
            connection.close()
        
        def update(self, tesouro):
            with closing(get_db_connection()) as conexao:
                cursor = conexao.cursor()
                cursor.execute("""UPDATE tesouroSET nome = ?, valor = ?, encontrado = ?, raridade = ?WHERE id = ?""",(tesouro.nome,tesouro.valor,int(tesouro.encontrado),tesouro.raridade,tesouro.id,),)
            conexao.commit()
            return cursor.rowcount > 0
from database.connection import get_db_connection
from contextlib import closing

class SobreviventeRepository:
    
    def create(self, nome, idade, infectado, habilidade):
        with closing(get_db_connection()) as conexao:
            cursor = conexao.cursor()
        
            cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade)
                VALUES (?, ?, ?, ?)""", (nome, idade, infectado, habilidade))
            
            conexao.commit()
            return cursor.latrowid()
        
    def pesquisar_registros(self):
        with closing(get_db_connection()) as conexao:
            cursor = conexao.cursor()
            
            cursor.execute("""
                SELECT * FROM sobrevivente
            """)
            
            sobreviventes = cursor.fetchall()
            return sobreviventes
        
    def pesquisar_registros_paginados(self, id):
        with closing(get_db_connection()) as conexao:
            cursor = conexao.cursor()
            
            cursor.execute("""
                SELECT * FROM sobrevivente WHERE id = ?""", (id,))
            
            sobrevivente = cursor.fetchone()
            return sobrevivente
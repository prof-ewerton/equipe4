from database.connection import get_db_connection
from entities.navio import Navio
from contextlib import closing

class RepositoryNavio:
    
    def create(self, navio):
        with closing(get_db_connection()) as connection:
            cursor = connection.cursor()
            
            cursor = connection.execute("""INSERT INTO navio (nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
            (navio.nome, navio.capacidade, navio.emViagem, navio.tipoNavio))
            
            connection.commit()
            
            return cursor.lastrowid
        
    def delete(self, id):
        with closing(get_db_connection()) as connection:
            cursor = connection.cursor()
             
            cursor.execute("""DELETE FROM navio WHERE id=?""", (id,))
             
            connection.commit()
    
    def list_all(self):
        with closing(get_db_connection()) as connection:
            cursor = connection.cursor()
             
            cursor.execute("""SELECT * FROM navio""")
             
            lista = cursor.fetchall()
            return lista
    
    def delete_by_choice(self,escolha,escolhido):
        with closing(get_db_connection()) as connection:
            cursor = connection.cursor()
            if escolha == "Tipo":
                cursor.execute("""DELETE FROM navio WHERE tipoNavio= ?""", (escolhido,))
            if escolha == "Boolean":
                cursor.execute("""DELETE FROM navio WHERE emViagem= ?""", (escolhido,))
            if escolha == "Integer":
                cursor.execute("""DELETE FROM navio WHERE capacidade= ?""", (escolhido,))            
            connection.commit()
            

if __name__ == "__main__":
    repo = RepositoryNavio()

    escolha = "Integer"

    lista = repo.list_all()
    for i in lista:
        if escolha == "Integer":
            repo.delete_by_choice(escolha,300)
        
    
    lista2 = repo.list_all()
    for i in lista:
        print(i)
        
            
     
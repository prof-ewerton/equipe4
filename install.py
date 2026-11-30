from database.connection import get_db_connection
from contextlib import closing

def install():
    with closing(get_db_connection()) as conexao:
        cursor = conexao.cursor()
        cursor.execute("""DROP TABLE IF EXISTS navio""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS navio
                    (nome TEXT NOT NULL,
                     capacidade INTEGER NOT NULL,
                     emViagem BOOLEAN NOT NULL DEFAULT 0,
                     tipoNavio TEXT NOT NULL,
                     id INTEGER PRIMARY KEY AUTOINCREMENT)""")
        

        cursor.execute("""INSERT INTO navio(nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
        ("sereia", 2000, True,"Carga"))
        cursor.execute("""INSERT INTO navio(nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
        ("concha do mar", 300, False,"Passeio"))
        cursor.execute("""INSERT INTO navio(nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
        ("amélia", 600, False,"Passeio"))
        cursor.execute("""INSERT INTO navio(nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
        ("destruidor de ondas", 2000, True,"Cruzeiro"))
        cursor.execute("""INSERT INTO navio(nome, capacidade, emViagem, tipoNavio) VALUES (?, ?, ?, ?)""",
        ("summer", 350, True,"Passeio"))
        
        cursor.execute("""DROP TABLE IF EXISTS tesouro""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS tesouro (id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL, valor INTEGER NOT NULL, encontrado BOOLEAN NOT NULL DEFAULT 0, raridade TEXT NOT NULL)""")
        
        cursor.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de madeira', 500 , False , 'comum'))
        cursor.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de ferro', 600 , False , 'comum'))
        cursor.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de cobre', 700 , False , 'raro'))
        cursor.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de ouro', 800 , False , 'raro'))
        cursor.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de diamante', 900 , False , 'lenda'))

        
        
        
        conexao.commit()
            
    
    
    #"""finally:
        #connection.close()
        
        
        #cursor.execute()"""
        
      # """" cursor.execute("""CREATE TABLE IF NOT EXISTS sobrevivente (id INTEGER PRIMARY KEY AUTOINCREMENT,
        #nome TEXT NOT NULL, idade INTEGER NOT NULL, infectado BOOLEAN, habilidade TEXT NOT NULL)""")""""
        
       # cursor.execute("""
            #INSERT INTO sobrevivente (nome, idade, infectado, habilidade)
                #VALUES
                   # ("Cruz", 19, 0, "rapido")
                    #("leh", 19, 0, "forte")
                    #("gusta", 19, 0, "forte")
                   # ("leh", 19, 0, "forte")
                   # ("leh", 19, 0, "forte")
        #""")
        
        #"""#

    #try:
        #connection.execute("""CREATE TABLE IF NOT EXISTS tesouro (id INTEGER PRIMARY KEY AUTOINCREMENT,
        #nome TEXT NOT NULL, valor INTEGER NOT NULL, encontrado BOOLEAN NOT NULL DEFAULT 0, raridade TEXT NOT NULL)""")
        #respostaTesouro = connection.execute("SELECT COUNT (*) FROM tesouro")
        #resultadoTesouro = resposta.fetchall()[0]
        #if resultadoTesouro == 0:
            #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""",
            #(tesouro.nome, tesouro.valor, tesouro.encontrado, tesouro.raridade))
        #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de madeira', 500 , False , 'pouco raro'))
        #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de ferro', 600 , False , 'medio raro'))
        #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de cobre', 700 , False , 'bastante raro'))
        #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de ouro', 800 , False , 'muito raro'))
        #connection.execute("""INSERT INTO tesouro(nome, valor, encontrado, raridade) VALUES (?, ?, ?, ?)""", ('Bau de diamante', 900 , False , 'extremamente raro'))
        
    
        #connection.commit()
    #finally:
        #connection.close()
        
        #"""
        
        #"""conexao.commit()""""

if __name__ == "__main__":
    install()
    print("Banco de dados instalado com sucesso.")

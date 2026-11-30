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

        
        
        
        
        cursor.execute("""DROP TABLE IF EXISTS sobrevivente""")
    
        
        cursor.execute("""CREATE TABLE IF NOT EXISTS sobrevivente (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, idade INTEGER NOT NULL, infectado BOOLEAN, habilidade TEXT NOT NULL)""")
        
        cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade) VALUES (?, ?, ?, ?)""", ("Cruz", 19, 0, "rapido"))
        cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade) VALUES (?, ?, ?, ?)""", ("leh", 20, 0, "forte"))
        cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade) VALUES (?, ?, ?, ?)""", ("gusta", 20, 0, "hacker"))
        cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade) VALUES (?, ?, ?, ?)""", ("João", 40, 0, "rapido"))
        cursor.execute("""INSERT INTO sobrevivente (nome, idade, infectado, habilidade) VALUES (?, ?, ?, ?)""", ("Marcelo", 30, 0, "forte"))
        
        
        
        
        conexao.commit()

if __name__ == "__main__":
    install()
    print("Banco de dados instalado com sucesso.")

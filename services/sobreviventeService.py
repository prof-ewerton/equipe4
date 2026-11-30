from database.repositorySobrevivente import SobreviventeRepository

class Services:
    
    def __init__(self, repository: SobreviventeRepository):
        self.repository = repository

    def validar_dados(self, nome, idade, infectado, habilidade):
        habilidades_validas = ["forte", "rapido", "hacker"]
        valores_infectado = ["s", "n"]
        
        if nome.strip() == "":
            raise ValueError("O nome não pode ser vazio")
                
        try:
            idade = int(idade)
        except ValueError:
            raise ValueError("A idade deve ser um número")
                
        if int(idade) < 0:
            raise ValueError("A idade não pode ser negativa")
                
        if not infectado.lower() in valores_infectado:
            raise ValueError("A condicao só pode receber s ou n como valor")
                
        if not habilidade in habilidades_validas:
            raise ValueError("O tipo de habilidade não é válido")
        
        infectado_bool = infectado.lower() == "s"

        return nome, idade, infectado_bool, habilidade
    
    def create(self, nome, idade, infectado, habilidade):
        nome, idade, infectado, habilidade = validar_dados(nome, idade, infectado, habilidade)
        
        self.repository.create(
            nome = nome,
            idade = idade,
            infectado = infectado,
            habilidade = habilidade
            )
        
    def pesquisar_registros(self):
        sobreviventes = self.repository.pesquisar_registros(self)
        return sobreviventes
    
    def pesquisar_registros_paginados(self, id):
        try:
            id = int(id)
        except ValueError:
            raise ValueError("O id tem que ser um número.")
        
        if id <= 0:
            raise ValueError("O id não pode ser negativo.")
        
        
        sobrevivente = self.repository.pesquisar_registros_paginados(self, id)
        
        if sobrevivente == None:
            raise ValueError("Sobrevivente não encontrado")
        
        return sobrevivente
            
            
            
            
            
            
            
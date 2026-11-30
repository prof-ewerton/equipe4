from database.repositoryNavio import RepositoryNavio
from entities.navio import Navio

class ServiceNavio:
    
   def __init__(self, NavioRepository):
        self.NavioRepository = NavioRepository

    def create(self, nome, capacidade, emViagem, tipoNavio):
        tipos = ["Passeio", "Carga", "Cruzeiro"]
        resposta = ["sim", "não"]
        if not nome or not nome.strip():
            raise ValueError("O nome não pode ser vazio")
        
        if not capacidade or int(capacidade) <=0:
            raise ValueError("A capacidadedeve ser maior que zero")
        
        if not emViagem or not str(emViagem).strip():
            raise ValueError("O estado do navio não pode ser vazio")
        
        if not tipoNavio or not tipoNavio.strip():
            raise ValueError("O nome não pode ser vazio")

        tipo_formatado = str(tipoNavio).strip().capitalize()
        if tipo_formatado not in tipos:
            raise ValueError("O Navio deve estar entre as seguintes catergorias: Passeio/Carga/Navio") 

        resposta_formatada = str(emViagem).strip().lower()
        if resposta_formatada not in resposta:
            raise ValueError("O estado do Navio deve estar sim/não")
        
        em_viagem_bool = True if resposta_formatada == "sim" else False
        
        navio = Navio(nome.strip(), int(capacidade),
        em_viagem_bool, tipo_formatado)
        navio.id = self.NavioRepository.create(navio)
        return navio
    
    def delete(self, id):
        if not id:
            raise ValueError("O id deve ser preenchido")
        busca = self.RepositoryNavio.list_by_id(id)
        if not busca:
            print("Não encontrado")
            return False
        print(f"Deletado: {busca}")
        self.NavioRepository.delete(id)
        restantes = self.RepositoryNavio.list_all()
        print(f"Restantes: {restantes}")
        
    def delete_by_choice(self, escolha, escolhido):
        if not escolha.strip():
            raise ValueError("A escolha deve ser preenchido")
        if not escolhido.strip():
            raise ValueError("O escolhido deve ser preenchido")
        self.RepositoryNavio.delete_by_choice(escolha, escolhido)
        print(f"Deletado(s)! lote: {escolha} registro:{escolhido}")
        restantes = self.RepositoryNavio.list_all()              
        

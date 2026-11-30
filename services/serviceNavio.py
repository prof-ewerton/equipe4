from database.repositoryNavio import RepositoryNavio
from entities.navio import Navio

class ServiceNavio:
    
    def __init(self, RepositoryNavio):
        self.RepositoryNavio = RepositoryNavio
        
    def create(self, nome, capacidade, emViagem, tipoNavio):
        tipos = ["Carga", "Passeio", "Cruzeiro"]
        viajando = ["sim", "não"]
        if not nome or not nome.strip():
            raise ValueError("ERRO! Nome não informado.")
        if not capacidade or int(capacidade) <=0 :
            raise ValueError("ERRO! Capacidade deve ser informada e maior que zero")
        if not tipoNavio or not tipoNavio.strip():
            raise ValueError("ERRO! Tipo do Navio não informado.")
        if not emViagem or not emViagem.strip():
            raise ValueError("ERRO!Não foi informado se o Navio está em viagem.")
        tipo_formatado = tipoNavio.capitalize().strip()
        if tipo_formatado not in tipos:
            raise ValueError("ERRO! O Navio deve estar entre as categorias: Carga, Passeio, Cruzeiro")
        viagem_formatado = emViagem.lower().strip()
        if viagem_formatado not in viajando:
            raise ValueError("ERRO! Deve informar se o navio está viajando(sim)/(não)")
        
        navio = Navio(nome.strip(), int(capacidade), bool(viagem_formatado), tipo_formatado)
        navio.id = self.RepositoryNavio.create(navio)
        
        return navio.id
    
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
        
if __name__ == "__main__":
    repo = RepositoryNavio()
    ser = ServiceNavio()
    
    
    resposta = ser.create("terra", 250, "sim", "Cruzeiro")
    print(f"feito id = {reposta}")
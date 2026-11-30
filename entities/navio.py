class Navio:
    def __init__(self,nome: str, capacidade: int, emViagem: bool, tipoNavio: str,  id = None):
        self.id = id
        self.nome = nome
        self.capacidade = capacidade
        self.emViagem = emViagem
        self.tipoNavio = tipoNavio
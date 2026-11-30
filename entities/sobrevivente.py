class Sobrevivente:
    def __init__(self, nome: str, idade: int, infectado: bool, habilidade: str, id: int | None = None):
        self.id = id
        self.nome = nome
        self.idade = idade
        self.infectado = infectado
        self.habilidade = habilidade
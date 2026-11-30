class Tesouro:
    def __init__(self, nome: str, valor: int, encontrado: bool, raridade: str, id: int | None = None):
        self.id = id
        self.nome = nome
        self.valor = valor
        self.encontrado = encontrado
        self.raridade = raridade
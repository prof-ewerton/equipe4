from database.repositoryTesouro import CrudTesouro
from entities.tesouro import Tesouro

class Service:
    RARIDADES_PERMITIDAS = ("comum", "raro", "lenda")

    def __init__(self, repository: CrudTesouro):
        self.repository = repository
    def _validar_dados(self, nome: str, valor: int, encontrado: bool, raridade: str):
        if not nome.strip():
            raise ValueError("O nome do tesouro não pode estar vazio.")

        if not isinstance(valor, int) or valor < 0:
            raise ValueError(
                "O valor do tesouro deve ser um número inteiro não negativo."
            )

        if not isinstance(encontrado, bool):
            raise ValueError("O campo 'encontrado' deve ser um valor booleano.")

        if raridade not in self.RARIDADES_PERMITIDAS:
            opcoes = ", ".join(self.RARIDADES_PERMITIDAS)
            raise ValueError(
                f"Raridade inválida, digite exatamente uma das opções: {opcoes}."
            )
    def create(self, nome, valor, raridade):
        if not nome or not nome.strip():
            raise ValueError("Nome não enviado")
        if not valor or not valor.strip():
            raise ValueError("Valor não enviado")
        if not raridade or not raridade.strip():
            raise ValueError("Raridade não enviada")
        
        tesouro = Tesouro()
        tesouro.nome = nome.strip()
        tesouro.valor = valor.strip()
        tesouro.encontrado = False
        tesouro.raridade = raridade.strip()
        tesouro.id = self.repositoryTesouro.create(tesouro)
        
        return tesouro
    def atualizar(self, tesouro_id: int,nome: str,valor: int,encontrado: bool,raridade: str,):
        self._validar_dados(nome, valor, encontrado, raridade)

        tesouro_atualizado = Tesouro(
            id=tesouro_id,
            nome=nome.strip(),
            valor=valor,
            encontrado=encontrado,
            raridade=raridade,
        )
        self.repository.update(tesouro_atualizado)

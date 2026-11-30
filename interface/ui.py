<<<<<<< HEAD
from services.serviceNavio import Services
=======
from services.sobreviventeService import Services
from database.repositorySobrevivente import SobreviventeRepository

class Ui:

    def __init__(self, sobrevivente_service: Services, repository: SobreviventeRepository):
        
        self.sobrevivente_service = Services
        self.repository = SobreviventeRepository

        self.MENU_OPTIONS = [
            (1, "Sobrevivente", self.menu_entity_one),
            (2, "Navio", self.menu_entity_two),
            (3, "Entidade Gusta", self.menu_entity_three),
        ]

    def show(self):
        while True:
            print("\n===== Navio Pirata =====")

            # Exibe as opções dinamicamente
            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break
            
            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_entity_one(self):
        print("\n===== Navio Pirata =====")
        print("= sobrevivente ==")
        
        print("(0) - retornar ao menu principal")
        print("(1) - cadastrar sobrevivente")
        print("(2) - pesquisar registros de sobrevivente")
        print("(3) - pesquisar registros de sobrevivente de forma paginada")
        
        option = input("Digite o que você quer fazer: ")
        
        if option == "0":
            return
        
        if option == "1":
            try:
                nome = input("Coloque o nome do novo sobrevivente: ")
                idade = int(input("Coloque a idade do novo sobrevivente: "))
                infectado = input("O sobrevivente está infectado? (s/n): ")
                habilidade = input("Qual a habilidade do sobrevivente? (rapido/forte/hacker): ")
                novo_sobrevivente = self.sobrevivente_service.create(self, nome, idade, infectado, habilidade)
                
            except ValueError as e:
                print(f"Erro: {e}")
                
            print(f"Sobrevivente criado com sucesso: {novo_sobrevivente}")
            
        if option == "2":
            sobreviventes = self.sobrevivente_service.pesquisar_registros(self)
            print(f"Todos os sobreviventes cadastrados: \n")
            print(sobreviventes)
            
        if option == "3":
            try:
                id_sobrevivente = input("Digite o id do sobrevivente que vc quer buscar: ")
                sobrevivente = self.sobrevivente_service.pesquisar_registros_paginados(self, id_sobrevivente)
            except ValueError as e:
                print(f"Erro: {e}")
            
            print(f"Sobrevivente encontrado: {sobrevivente}")
            
        
        
    def menu_entity_two(self):
        print("\n===== Naufrágio =====")
        print("= Navio ==")
        nome = input("Digite o nome do Navio: ")
        capacidade = int(input("Digite a capacidade do navio(KG): "))
        tipoNavio = input("Digite o tipo do Navio: ")
        
        try:
            navio = self.serviceNavio.create(nome, capacidade, tipoNavio)
            print(f"CADASTRADO COM SUCESSO => ID = {navio.id}")
            if navio.emViagem:
                confirma = "SIM"
            else:
                confirma = "NÃO"
            print(f"NOME: {navio.nome}// CAPACIDADE: {navio.capacidade} // TIPO: {navio.tipo} // EM VIAGEM? {confirma}")
        
        except:
            raise ValueError("Ocorreu algum erro, tente novamente...")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    def menu_entity_three(self):
        print("\n===== TEMA DA EQUIPE =====")
        print("= tema do estudante ==")
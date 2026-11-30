
from services.serviceNavio import Services

from services.sobreviventeService import Services
#from database.repositorySobrevivente import SobreviventeRepository#
from services.serviceNavio import ServiceNavio




class Ui:

    def __init__(self, sobrevivente_service: Services, navio_service: ServiceNavio):
        
        self.sobrevivente_service = sobrevivente_service
        self.navio_service = navio_service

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
        print("\n--- Menu Navio ---")
            print("0 - Voltar")
            print("1 - Cadastrar Navio")
            print("2 - Deletar Navio")
            print("3 - Deletar por escolha")

            opcao = input("Escolha uma opção: ")

            if opcao == "0":
                break

            elif opcao == "1":
                try:
                    nome = input("Nome do navio: ")
                    capacidade = int(input("Capacidade: "))
                    em_viagem = input("Está em viagem? (sim/não): ")
                    tipo_navio = input("Tipo do navio (Passeio/Carga/Cruzeiro): ")

                    navio = self.NavioService.create(nome, capacidade, em_viagem, tipo_navio)
                    print(f"Navio '{navio.nome}' cadastrado com sucesso! (ID: {navio.id})")
                except ValueError as e:
                    print(f"Erro: {e}")
            
            elif opcao == "2":
                try:
                    id_navio = int(input("Digite o ID do navio que deseja deletar: "))
                    escolha = input("Deseja de fato deletar? (s/n)")
                    if escolha == "s":
                        self.NavioService.delete(id_navio)
                    print("Deleção bloqueada")
                except ValueError as e:
                    print(f"Erro: {e}")
            elif opcao == "3":
                try:
                    escolha = (input("Digite o lote (Tipo/Boolean/Integer: "))
                    escolhido = (input("Digite o registro: "))
                    escolha = input("Deseja de fato deletar? (s/n)")
                    if escolha == "s":
                        self.NavioService.delete_by_choice(escolha, escolhido)
                except ValueError as e:
                    print(f"Erro: {e}")

            else:
                print("Opção inválida. Tente novamente.")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    def menu_entity_three(self):
        print("\n===== TEMA DA EQUIPE =====")
        print("= tema do estudante ==")
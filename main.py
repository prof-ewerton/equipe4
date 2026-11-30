from interface.ui import Ui
from database.repositorySobrevivente import SobreviventeRepository
from services.sobreviventeService import Services

def main():
    sobrevivente_repository = SobreviventeRepository()
    
    sobrevivente_service = Services(sobrevivente_repository)
    
    ui = Ui(sobrevivente_service)
    ui.show()

if __name__ == "__main__":
    install()
    main()
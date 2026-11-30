from interface.ui import Ui
from install import install
from database.repositorySobrevivente import SobreviventeRepository
from services.sobreviventeService import Services

def main():
    repositorySobrevivente = SobreviventeRepository()
    
    sobreviventeService = Services(repositorySobrevivente)
    
    ui = Ui(sobreviventeService, repositorySobrevivente)
    ui.show()

if __name__ == "__main__":
    install()
    main()
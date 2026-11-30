from interface.ui import Ui
from install import install
from database.repositorySobrevivente import SobreviventeRepository
from services.sobreviventeService import Services
from database.repositoryNavio import RepositoryNavio
from services.ServiceNavio import ServiceNavio

def main():
    repositorySobrevivente = SobreviventeRepository()
    
    sobreviventeService = Services(repositorySobrevivente)
    
    navio_repository = RepositoryNavio()
    navio_service - ServiceNavio(navio_service)
    
    ui = Ui(sobreviventeService,navio_service)
    ui.show()

if __name__ == "__main__":
    install()
    main()
from logger import logging
from service.database_service import database_service

def main():
    logging.info("Iniciando db service do programa main...")
    database_service()

if __name__ == '__main__':
    main()
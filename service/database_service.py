from factory.loader_database import get_db_factory
from logger import logging


def database_service():
    try:
        # 1. Obtém a fábrica correta (lendo o DB_TYPE do .env)
        factory = get_db_factory()

        # 2. Usa o Factory Method para criar o objeto de conexão
        db_conexao = factory.create_connection()

        # 3. Conecta e executa a query, usando a interface comum
        db_conexao.conecta()
        """if type(connection) == NoneType:
            logging.error("O tipo da connection no database_service está sendo NoneType")"""

        logging.info("Criando tabela na classe database_service")
        create_table = """
                       CREATE TABLE IF NOT EXISTS factory(
                           id SERIAL PRIMARY KEY,
                           name TEXT,
                           idade INTEGER
                       )"""
        db_conexao.execute_query(create_table)
        logging.info("Tabela criada com sucesso")

        insert_values = "INSERT INTO factory (name, idade) VALUES ('Alice', 12)"
        db_conexao.execute_query(insert_values)
        logging.info("Dados inseridos com sucesso")

        logging.info('ALL DONE - HAVE SUCCESSFULLY')

    except Exception as error:
        logging.error(error)

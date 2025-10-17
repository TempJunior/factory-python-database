import time
import pyodbc

from factory.connection import Connection
from logger import logging
from config import config


class PostgresConnection(Connection):
    def __init__(self):
        logging.info('Database service started, trying to connect to database')
        self.driver = config.get("postgres", "DRIVER")
        self.server = config.get("postgres", "SERVER")
        self.port = config.get("postgres", "PORT")
        self.database = config.get("postgres", "DATABASE")
        self.uid = config.get("postgres", "UID")
        self.pwd = config.get("postgres", "PWD")

    def conecta(self):
        conected = False
        while not conected:
            logging.info('Trying connect a postgres database')
            try:
                self.connection = pyodbc.connect(
                    f"DRIVER={self.driver};SERVER={self.server};PORT={self.port};DATABASE={self.database};UID={self.uid};PWD={self.pwd};"
                )
                self.cursor = self.connection.cursor()
                conected = True
            except pyodbc.Error as e:
                logging.error('Error connecting to database', e)
                time.sleep(20)

    def execute_query(self, query):
        if not self.connection:
            logging.info("Erro: Nenhuma conexão ativa.")
            return

        cursor = self.connection.cursor()
        try:
            cursor.execute(query)
            self.connection.commit()
            logging.info(f"Query executada: {query[:50]}...")
            return cursor.fetchall()
        except pyodbc.Error as ex:
            self.connection.rollback()
            logging.info(f"Erro na execução da query: {ex}")
        finally:
            cursor.close()

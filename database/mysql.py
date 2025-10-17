from factory.connection import Connection
from config import config
from logger import logging

import pyodbc
import time

class MySQLConnection(Connection):
    def __init__(self):
        logging.info('Database service started, trying to connect to database')
        self.driver = config.get("mysql", "DRIVER")
        self.server = config.get("mysql", "SERVER")
        self.port = config.get("mysql", "PORT")
        self.database = config.get("mysql", "DATABASE")
        self.uid = config.get("mysql", "UID")
        self.pwd = config.get("mysql", "PWD")

    def conecta(self):
        conected = False
        while not conected:
            logging.info('Trying connect a mysql database')
            try:
                self.connection = pyodbc.connect(
                    f"DRIVER={self.driver};SERVER={self.server};PORT={self.port};DATABASE={self.database};UID={self.uid};PWD={self.pwd};"
                )
                self.cursor = self.connection.cursor()
                conected = True
            except pyodbc.Error as e:
                logging.error('Error connecting to database', exc_info=True)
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
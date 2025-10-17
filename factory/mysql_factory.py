from database.mysql import MySQLConnection
from factory.connection import ConnectionFactory, Connection


class MySQLFactory(ConnectionFactory):
    def create_connection(self) -> Connection:
        return MySQLConnection()
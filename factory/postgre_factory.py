from factory.connection import ConnectionFactory
from factory.connection import Connection
from database.postgres import PostgresConnection

class PostgreFactory(ConnectionFactory):
    def create_connection(self) -> Connection:
        return PostgresConnection()
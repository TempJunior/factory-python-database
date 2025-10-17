from config import config
from factory.mysql_factory import MySQLFactory
from factory.postgre_factory import PostgreFactory
from logger import logging

def get_db_factory():
    db_type = config.get("type","DB_TYPE")
    logging.info(f"Tentando pegar a conexão do DB_TYPE {db_type}")

    if db_type == "PostgreSQL":
        return PostgreFactory()
    elif db_type == "MySQL":
        return MySQLFactory()
    else:
        raise ValueError(f"Unknown database type: {db_type}")
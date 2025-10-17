import configparser

config = configparser.ConfigParser()
config.read('.env', encoding='utf-8-sig')
import os
from database.zabbixConnection import ZabbixConnection
from database.dbcrud import HostRepository
from database.dbConnection import DBConnection
from zabbixApi.api import ZabbixAPI
from dotenv import load_dotenv

def main():
    
    # NEcessário para rodar localmente, mas no docker as variáveis de ambiente já estão disponíveis
    load_dotenv("docker/.env")

    # cria o client da API (alto nível)
    api = ZabbixAPI(conn, os.getenv("ZABBIX_USER"), os.getenv("ZABBIX_PASS"))
    

    # login (gera e armazena o token na conexão)
    api.login()
    print("Login realizado com sucesso")
    
    # busca eventos PROBLEM (value=1)
    events = api.get_events(value=1, limit=20)

if __name__ == "__main__":
    main()
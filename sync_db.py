import os
from database.zabbixConnection import ZabbixConnection
from database.dbcrud import HostRepository
from database.dbConnection import DBConnection
from zabbixApi.api import ZabbixAPI
from dotenv import load_dotenv

def main():
    
    # NEcessário para rodar localmente, mas no docker as variáveis de ambiente já estão disponíveis
    load_dotenv("docker/.env")
    
    # cria a conexão (baixo nível)
    conn = ZabbixConnection(os.getenv("ZABBIX_PRIMARY_URL"))

    # cria a conexão com o banco de dados
    dbconn = DBConnection(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 5432)),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
    )
    
    # cria o client da API (alto nível)
    api = ZabbixAPI(conn, os.getenv("ZABBIX_PRIMARY_USER"), os.getenv("ZABBIX_PRIMARY_PASS"))
    

    # login (gera e armazena o token na conexão)
    api.login()
    print("Login realizado com sucesso")

    hosts = api.get_all_hosts()

    # Update nos hosts no banco de dados
    dbconn.connect()
    repo = HostRepository(dbconn.conn)    
    repo.upsert_hosts(hosts)
    dbconn.close()

if __name__ == "__main__":
    main()
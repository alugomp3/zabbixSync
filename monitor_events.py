import os
from database.zabbixConnection import ZabbixConnection
from database.dbcrud import HostRepository
from services.host_sync_service import HostSyncService
from database.dbConnection import DBConnection
from zabbixApi.api import ZabbixAPI
from dotenv import load_dotenv

def main():
    
    # NEcessário para rodar localmente, mas no docker as variáveis de ambiente já estão disponíveis
    load_dotenv("docker/.env")

    # # cria o client da API (alto nível)
    # api = ZabbixAPI(conn, os.getenv("ZABBIX_USER"), os.getenv("ZABBIX_PASS"))
    

    # # login (gera e armazena o token na conexão)
    # api.login()
    # print("Login realizado com sucesso")
    
    # # busca eventos PROBLEM (value=1)
    # events = api.get_events(value=1, limit=20)

    # conexão Zabbix principal
    primary_conn = ZabbixConnection(os.getenv("ZABBIX_PRIMARY_URL"))
    primary_api = ZabbixAPI(
        primary_conn,
        os.getenv("ZABBIX_PRIMARY_USER"),
        os.getenv("ZABBIX_PRIMARY_PASS")
    )
    primary_api.login()

    # conexão Zabbix secundário
    secondary_conn = ZabbixConnection(os.getenv("ZABBIX_SECONDARY_URL"))
    secondary_api = ZabbixAPI(
        secondary_conn,
        os.getenv("ZABBIX_SECONDARY_USER"),
        os.getenv("ZABBIX_SECONDARY_PASS")
    )
    # Não precisa logar na secundária, pois usaremos zabbix_sender para enviar traps
    # secondary_api.login()

    # cria a conexão com o banco de dados
    dbconn = DBConnection(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 5432)),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
    )
    repo = HostRepository(dbconn)

    service = HostSyncService(repo, primary_api, os.getenv("ZABBIX_SECONDARY_SERVER"), zabbix_trapper_key=os.getenv("ZABBIX_TRAPPER_KEY"))
    service.run()

if __name__ == "__main__":
    main()
from zabbix.connection import ZabbixConnection
from zabbix.api import ZabbixAPI
import configparser

def main():
    config = configparser.ConfigParser()
    config.read("credentials.ini")
    user = config["zabbix"]["user"]
    password = config["zabbix"]["password"]
    
    # cria a conexão (baixo nível)
    conn = ZabbixConnection("https://cayenne.cpd.ufsm.br/zabbix")

    # cria o client da API (alto nível)
    api = ZabbixAPI(conn, user, password)

    # login (gera e armazena o token na conexão)
    api.login()
    print("Login realizado com sucesso")

    # busca eventos PROBLEM (value=1)
    events = api.get_events(value=1, limit=20)

    print(f"Eventos encontrados: {len(events)}")
    for event in events:
        print(
            f"EventID={event.get('eventid')} | "
            f"Clock={event.get('clock')} | "
            f"Value={event.get('value')} |"
            f"Acknowledged={event.get('acknowledged')} | "
            f"Severity={event.get('severity')} | "
        )
    
    for e in events:
        eventid = e["eventid"]
        detail = api.get_event_detail(eventid)
        print(f"Detalhes do Evento {eventid}: {detail}")

if __name__ == "__main__":
    main()

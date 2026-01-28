from zabbix.connection import ZabbixConnection
from zabbix.api import ZabbixAPI


def main():
    # cria a conexão (baixo nível)
    conn = ZabbixConnection("https://cayenne.cpd.ufsm.br/zabbix")

    # cria o client da API (alto nível)
    api = ZabbixAPI(conn, "Atendente", "zabbix")

    # login (gera e armazena o token na conexão)
    api.login()
    print("Login realizado com sucesso")

    # busca eventos PROBLEM (value=1)
    events = api.get_events(value=1, limit=10)

    print(f"Eventos encontrados: {len(events)}")
    for event in events:
        print(
            f"EventID={event.get('eventid')} | "
            f"Clock={event.get('clock')} | "
            f"Value={event.get('value')}"
        )


if __name__ == "__main__":
    main()

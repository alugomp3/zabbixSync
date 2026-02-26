import requests
import sqlite3
import os

ZABBIX_URL = os.getenv("ZABBIX_URL")
ZABBIX_USER = os.getenv("ZABBIX_USER")
ZABBIX_PASS = os.getenv("ZABBIX_PASS")

DB_FILE = "hosts.db"


def zabbix_request(method, params, auth=None):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }

    if auth:
        payload["auth"] = auth

    response = requests.post(
        f"{ZABBIX_URL}/api_jsonrpc.php",
        json=payload,
        headers={"Content-Type": "application/json"}
    )

    return response.json()


def login():
    result = zabbix_request(
        "user.login",
        {
            "username": ZABBIX_USER,
            "password": ZABBIX_PASS
        }
    )
    return result["result"]


def get_hosts(auth):
    result = zabbix_request(
        "host.get",
        {
            "output": ["hostid", "host", "status"]
        },
        auth
    )
    return result["result"]


def save_to_db(hosts):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS hosts (
            hostid TEXT,
            host TEXT,
            status INTEGER
        )
    """)

    c.execute("DELETE FROM hosts")

    for host in hosts:
        c.execute(
            "INSERT INTO hosts VALUES (?, ?, ?)",
            (host["hostid"], host["host"], host["status"])
        )

    conn.commit()
    conn.close()


def main():
    auth = login()
    hosts = get_hosts(auth)
    save_to_db(hosts)

    active = sum(1 for h in hosts if h["status"] == "0")
    inactive = sum(1 for h in hosts if h["status"] == "1")

    print(f"Hosts ativos: {active}")
    print(f"Hosts inativos: {inactive}")


if __name__ == "__main__":
    main()
import subprocess
from pyzabbix import ZabbixMetric, ZabbixSender

def get_secret(path):
    with open(path, "r") as f:
        return f.read().strip()

# def send_trap(host, key, value):
#     subprocess.run([
#         "zabbix_sender",
#         "-z", os.getenv("ZABBIX_SECONDARY_SERVER"),
#         "-s", host,
#         "-k", key,
#         "-o", str(value)
#     ], check=True)
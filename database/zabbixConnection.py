import requests

class ZabbixConnection:
    def __init__(self, url, timeout=30):
        self.url = url.rstrip("/") + "/api_jsonrpc.php"
        self.timeout = timeout
        self.auth_token = None
        self.request_id = 0

    def set_token(self, token):
        self.auth_token = token

    def call(self, method, params=None):
        self.request_id += 1

        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {},
            "id": self.request_id,
            "auth": self.auth_token
        }

        response = requests.post(
            self.url,
            json=payload,
            timeout=self.timeout
        )
        response.raise_for_status()

        data = response.json()
        if "error" in data:
            raise RuntimeError(data["error"])

        return data["result"]

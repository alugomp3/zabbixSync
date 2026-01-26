class ZabbixAPI:
    def __init__(self, connection, user, password):
        self.conn = connection
        self.user = user
        self.password = password

    def login(self):
        token = self.conn.call(
            "user.login",
            {
                "username": self.user,
                "password": self.password
            }
        )
        self.conn.set_token(token)
        
    def get_events(self, time_from=None, time_till=None, value=None, limit=100):
        params = {
            "output": "extend",
            "sortfield": ["clock"],
            "sortorder": "DESC",
            "limit": limit,
            "acknowledged": 0   # <- aqui
            }
        
        if time_from:
            params["time_from"] = time_from
            
        if time_till:
            params["time_till"] = time_till
            
        if value is not None:
            params["value"] = value
        
        return self.conn.call("event.get", params)

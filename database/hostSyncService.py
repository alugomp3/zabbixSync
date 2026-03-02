class HostSyncService:
    
    def __init__(self, db_repo, api_primary, zabbix_secondary_server, zabbix_trapper_key):
        self.db = db_repo
        self.primary = api_primary
        self.sender = ZabbixSender(zabbix_secondary_server)
        self.trapper_key = zabbix_trapper_key


    def run(self):
        try:
            print("Iniciando sincronização principal...")
            self.sync_database()
            self.reset_fail_counter()
            self.apply_inverted_status()
        except Exception as e:
            print("Erro na sincronização:", e)
            self.increment_fail_counter()

            if self.get_fail_counter() >= 3:
                print("Modo contingência ativado")
                self.apply_normal_status()

    # ------------------------
    # SINCRONIZAÇÃO PRINCIPAL
    # ------------------------
    def sync_database(self):
        hosts = self.primary.get_hosts()

        for host in hosts:
            status = "enabled" if int(host["status"]) == 0 else "disabled"
            self.db.upsert_host(host["hostid"], host["host"], status)

    # ------------------------
    # STATUS INVERTIDO
    # ------------------------
    def apply_inverted_status(self):
        hosts = self.db.get_all_hosts()

        # for host in hosts:
        #     inverted = "disabled" if host.status == "enabled" else "enabled"
        #     self.secondary.update_host_status(host.hostid, inverted)
        
        for host in hosts:
            
            value = 1 if host.status == "enabled" else 0
            
            # 🔥 CONTROLE DE ENVIO
            if host.last_sent_value != value:
                self._send_trap(host.host, value)
                self.db.update_last_sent_value(host.host, value)


    # ------------------------
    # STATUS NORMAL (FAIL SAFE)
    # ------------------------
    def apply_normal_status(self):
        print("Aplicando status NORMAL (fail-safe)")
        
        hosts = self.db.get_all_hosts()
        
        for host in hosts:
            
            value = 1 if host.status == "enabled" else 0
                
            # 🔥 CONTROLE DE ENVIO
            
            if host.last_sent_value != value:
                self._send_trap(host.host, value)
                self.db.update_last_sent_value(host.host, value)
        
        #hosts = self.db.get_all_hosts()

        # for host in hosts:
        #     self.secondary.update_host_status(host.hostid, host.status)

    # ------------------------
    # CONTROLE DE FALHAS
    # ------------------------
    def increment_fail_counter(self):
        self.db.increment_sync_failure()

    def reset_fail_counter(self):
        self.db.reset_sync_failure()

    def get_fail_counter(self):
        return self.db.get_sync_failure_count()
        
    # def sync_events(self):
    #     events = self.primary.get_events(value=1)
        
    #     for event in events:
    #         host = event["hosts"][0]["host"]
    #         send_trap(host, "remote.problem", 1)

    # def clear_events(self):
    #     events = self.primary.get_events(value=0)
        
    #     for event in events:
    #         host = event["hosts"][0]["host"]
    #         send_trap(host, "remote.problem", 0)
    
    def _send_trap(self, hostname, value, key=None):
        if key is None:
            key = self.trapper_key
        
        packet = [ZabbixMetric(hostname, key, value)]
        self.sender.send(packet)

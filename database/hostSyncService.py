class HostSyncService:
    
    def __init__(self, db_repo, api_primary, api_secondary):
        self.db = db_repo
        self.primary = api_primary
        self.secondary = api_secondary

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
            status = "enabled" if host["status"] == "0" else "disabled"
            self.db.upsert_host(host["hostid"], host["host"], status)

    # ------------------------
    # STATUS INVERTIDO
    # ------------------------
    def apply_inverted_status(self):
        hosts = self.db.get_all_hosts()

        for host in hosts:
            inverted = "disabled" if host.status == "enabled" else "enabled"
            self.secondary.update_host_status(host.hostid, inverted)

    # ------------------------
    # STATUS NORMAL (FAIL SAFE)
    # ------------------------
    def apply_normal_status(self):
        hosts = self.db.get_all_hosts()

        for host in hosts:
            self.secondary.update_host_status(host.hostid, host.status)

    # ------------------------
    # CONTROLE DE FALHAS
    # ------------------------
    def increment_fail_counter(self):
        self.db.increment_sync_failure()

    def reset_fail_counter(self):
        self.db.reset_sync_failure()

    def get_fail_counter(self):
        return self.db.get_sync_failure_count()
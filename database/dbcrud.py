import psycopg2

class HostRepository:

    def __init__(self, conn):
        self.conn = conn
        
    def upsert_hosts(self, hosts):
    
        query = """
            INSERT INTO hosts (hostid, host, status)
            VALUES (%s, %s, %s)
            ON CONFLICT (hostid)
            DO UPDATE SET
                host = EXCLUDED.host,
                status = EXCLUDED.status,
                updated_at = NOW();
        """

        values = [
            (h["hostid"], h["host"], h["status"])
            for h in hosts
        ]

        with self.conn.cursor() as cur:
            cur.executemany(query, values)

        self.conn.commit()
        
        
    def update_last_sent_value(self, hostname, value):
        query = """
            UPDATE hosts
            SET last_sent_value = %s,
            updated_at = NOW()
            WHERE host = %s
        """
        self.db.execute(query, (value, hostname))
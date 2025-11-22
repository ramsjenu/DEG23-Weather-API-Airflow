import psycopg2
import pandas as pd

class PostgresClient:
    def __init__(self, host, dbname, username, password, port=5432):
        self.conn = psycopg2.connect(
            host="localhost",
            dbname="vramsdb",
            user="admin",
            password="root",
            port=5433
        )

    def query(self, sql_query):
        """Execute a SELECT query and return a DataFrame"""
        return pd.read_sql_query(sql_query, self.conn)

    def execute(self, sql_query, params=None):
        """Execute INSERT/UPDATE/DELETE queries"""
        with self.conn.cursor() as cur:
            cur.execute(sql_query, params)
            self.conn.commit()

    def close(self):
        self.conn.close()

import psycopg2

class PostgresClient:
    def __init__(self, host, dbname, username, password):
        try:
            self.conn = psycopg2.connect(
                host="postgres-mstr",
                dbname="vramsdb",
                user="admin",
                password="root"
            )
            self.cur = self.conn.cursor()
            print('Connection Established')
        except psycopg2.Error as e:
            print(e)
    
    def execute_query(self, query, params=None):
        try:
            self.cur.execute(query, params)
            self.conn.commit()
            print('Query Executed!')
        except psycopg2.Error as e:
            self.conn.rollback()
            print(params)
            print(e)
    
    def connection_close(self):
        self.conn.close()

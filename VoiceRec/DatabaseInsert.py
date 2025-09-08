import mysql.connector
from VoiceRec import Sql_data


class DatabaseInsert:
    def __int__(self, **kwargs):
        super().__init__(**kwargs)

    def connect(self):
        conn = mysql.connector.connect(
            host=Sql_data.sql_host,
            user=Sql_data.sql_user,
            database=Sql_data.sql_database,
            password=Sql_data.sql_password,
            port=Sql_data.sql_port
        )
        cursor = conn.cursor()
        return conn, cursor

    def close(self, conn, cursor):
        cursor.close()
        conn.close()

    def add_voice(self, mic, text):
        conn, cursor = self.connect()
        cursor.execute(
            f"INSERT INTO Voice (mic, text) VALUES (%s, %s)",
            (mic, text)
        )
        conn.commit()
        self.close(conn, cursor)

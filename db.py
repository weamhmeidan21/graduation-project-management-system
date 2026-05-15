import psycopg2


def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="graduation_projects_db",
        user="postgres",
        password="0000",
        port="5432"
    )
    return conn

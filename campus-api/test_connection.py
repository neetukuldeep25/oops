from db_connection import get_conn

conn = get_conn()

print("Database connected successfully!")

conn.close()

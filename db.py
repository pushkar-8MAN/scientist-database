import mysql.connector
import os

password = os.getenv("DB_PASSWORD")

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password=password,
        database='project'
    )
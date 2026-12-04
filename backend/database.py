import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()
def get_connection():
    try:
        connection=mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME"),
            password=os.getenv("DB_PASSWORD")
        )
        print("database connected successfully")
        return connection
    except mysql.connector.Error as error:
        print("database connection failed")
        return None
from database import get_connection
db_connection=get_connection()
if db_connection is not None:
    if db_connection.is_connected():
        print("Database connected successful")
else:
    print("database Connection Failed")
import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Establishes a connection to the corporate database.
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='corp_data_management',
            user='root',
            password='Your_Password_here' 
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"⚠️ CRITICAL: Database connection failed. Error: {e}")
        return None
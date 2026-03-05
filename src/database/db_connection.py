import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseConnection:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                database=os.getenv('DB_NAME', 'job_portal'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', '')
            )
            if self.connection.is_connected():
                print("Connection successful")
            else:
                print("Connection failed")
        except Exception as e:
            print(f"Error: {e}")
    
    def get_connection(self):
        return self.connection
    
    def get_cursor(self):
        if self.connection:
            return self.connection.cursor()
        return None
    
    def commit(self):
        if self.connection:
            self.connection.commit()
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

# Global database instance
db = DatabaseConnection()
connection = db.get_connection()

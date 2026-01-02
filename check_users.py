import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), 'backend', '.env'))

from backend.config import DATABASE_CONFIG
import pymysql

# Connect to database the same way as troubleshoot script
conn = pymysql.connect(
    host=DATABASE_CONFIG["host"],
    user=DATABASE_CONFIG["user"],
    password=DATABASE_CONFIG["password"],
    port=DATABASE_CONFIG["port"]
)

cursor = conn.cursor()
cursor.execute(f"USE {DATABASE_CONFIG['database']}")
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("Users in database:")
for user in users:
    print(f"ID: {user[0]}, Username: {user[1]}, Email: {user[2]}, Password: {user[3]}, Role: {user[4]}")

cursor.close()
conn.close()
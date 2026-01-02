import pymysql

conn = pymysql.connect(
    host='localhost',
    user='root',
    password='Varshini@2005',
    database='itdashboard'
)
cursor = conn.cursor()

# Update admin user
cursor.execute("UPDATE users SET email='admin@gmail.com', password='admin123' WHERE username='admin'")
conn.commit()

print("Updated user credentials!")
print("Username: admin")
print("Password: admin123")
print("Email: admin@gmail.com")

# Verify
cursor.execute("SELECT * FROM users")
print("\nUsers in database:")
for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()

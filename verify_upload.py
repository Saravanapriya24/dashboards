import sqlite3

# Connect to the database
conn = sqlite3.connect('itdashboard.db')
cursor = conn.cursor()

# Check for the uploaded records
cursor.execute('SELECT * FROM students WHERE reg_no IN (?, ?)', ('TEST001', 'TEST002'))
rows = cursor.fetchall()
print('Uploaded records:', rows)

# Also check total count
cursor.execute('SELECT COUNT(*) FROM students')
total_count = cursor.fetchone()[0]
print(f'Total students in database: {total_count}')

conn.close()
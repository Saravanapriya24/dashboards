import sqlite3

# Connect to the database
conn = sqlite3.connect('itdashboard.db')
cursor = conn.cursor()

# Get all tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table";')
tables = cursor.fetchall()
print('Tables:', tables)

for table_name in tables:
    print(f'Table: {table_name[0]}')
    cursor.execute(f'PRAGMA table_info({table_name[0]})')
    columns = cursor.fetchall()
    for col in columns:
        print(f'  - {col[1]} ({col[2]})')

# Check if students table exists and has data
try:
    cursor.execute('SELECT COUNT(*) FROM students')
    count = cursor.fetchone()[0]
    print(f'Students table has {count} records')
    
    if count > 0:
        cursor.execute('SELECT * FROM students LIMIT 5')
        sample_data = cursor.fetchall()
        print('Sample data from students table:')
        for row in sample_data:
            print(f'  {row}')
except sqlite3.OperationalError as e:
    print(f'Error accessing students table: {e}')

conn.close()
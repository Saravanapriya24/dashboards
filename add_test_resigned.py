import sqlite3

# Connect to the database
conn = sqlite3.connect('itdashboard.db')
cursor = conn.cursor()

# Update an existing faculty record to have 'resigned' status
cursor.execute('UPDATE faculty SET status = "resigned" WHERE id = 4')
conn.commit()
print('Updated faculty with id 4 to resigned status')

# Also insert a new test resigned faculty record
cursor.execute('''
    INSERT INTO faculty (name, email, department, designation, status, created_at, updated_at) 
    VALUES (?, ?, ?, ?, ?, datetime("now"), datetime("now"))
''', ('Test Resigned Faculty', 'test.resigned@example.com', 'Information Technology', 'Professor', 'resigned'))
conn.commit()
print('Added new test resigned faculty')

# Verify the changes
cursor.execute('SELECT * FROM faculty WHERE status = "resigned"')
resigned_faculty = cursor.fetchall()
print(f'Now there are {len(resigned_faculty)} resigned faculty records:')
for faculty in resigned_faculty:
    print(f'  {faculty}')

conn.close()
import sqlite3

# Connect to the database
conn = sqlite3.connect('itdashboard.db')
cursor = conn.cursor()

# Check for the specific student we just added
cursor.execute("SELECT id, reg_no, name, department, year FROM students WHERE reg_no='NEW001'")
rows = cursor.fetchall()
print(f"Found {len(rows)} student(s) with reg_no NEW001:")
for row in rows:
    print(f"  ID: {row[0]}, Reg: {row[1]}, Name: {row[2]}, Dept: {row[3]}, Year: {row[4]}")

# Also check the most recently added student
cursor.execute("SELECT id, reg_no, name, department, year FROM students ORDER BY id DESC LIMIT 3")
recent_rows = cursor.fetchall()
print(f"\nMost recent 3 students:")
for row in recent_rows:
    print(f"  ID: {row[0]}, Reg: {row[1]}, Name: {row[2]}, Dept: {row[3]}, Year: {row[4]}")

conn.close()
import sqlite3
import os

# Check if database file exists
db_path = 'itdashboard.db'
if not os.path.exists(db_path):
    print(f"Database file not found at {db_path}")
else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Get all faculty records
    cursor.execute('SELECT * FROM faculty')
    all_faculty = cursor.fetchall()
    print(f"Total faculty records: {len(all_faculty)}")
    print("All faculty records:")
    for faculty in all_faculty:
        print(f"  {faculty}")
    
    print("\n" + "="*50 + "\n")
    
    # Get only resigned faculty records
    cursor.execute('SELECT * FROM faculty WHERE status = "resigned"')
    resigned_faculty = cursor.fetchall()
    print(f"Resigned faculty records: {len(resigned_faculty)}")
    print("Resigned faculty records:")
    for faculty in resigned_faculty:
        print(f"  {faculty}")
    
    conn.close()
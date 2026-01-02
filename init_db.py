#!/usr/bin/env python3
"""
Script to initialize the SQLite database with the students table
"""
import sqlite3
import os

def init_database():
    # Connect to database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create the students table with the proper schema
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        reg_no VARCHAR(50) UNIQUE,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255),
        year VARCHAR(20),
        department VARCHAR(100),
        status TEXT DEFAULT 'active',
        document_path VARCHAR(500),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Commit the changes
    conn.commit()
    
    # Verify the table was created
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='students';")
    table_exists = cursor.fetchone()
    
    if table_exists:
        print("✅ Students table created successfully!")
        
        # Check how many records exist
        cursor.execute("SELECT COUNT(*) FROM students")
        count = cursor.fetchone()[0]
        print(f"📊 Total students in database: {count}")
    else:
        print("❌ Failed to create students table")
    
    # Close connection
    conn.close()

if __name__ == "__main__":
    init_database()
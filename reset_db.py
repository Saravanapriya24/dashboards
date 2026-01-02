#!/usr/bin/env python3
"""
Script to reset and properly initialize the SQLite database with correct schema
"""
import sqlite3
import os

def reset_database():
    # Connect to database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    # Remove existing database file if it exists
    if os.path.exists(db_path):
        os.remove(db_path)
        print("🗑️  Removed existing database file")
    
    # Create new connection (this creates the file)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create the students table with the correct schema
    cursor.execute('''
    CREATE TABLE students (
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
        print("✅ Students table created successfully with correct schema!")
        
        # Check how many records exist (should be 0)
        cursor.execute("SELECT COUNT(*) FROM students")
        count = cursor.fetchone()[0]
        print(f"📊 Total students in database: {count}")
    else:
        print("❌ Failed to create students table")
    
    # Close connection
    conn.close()
    
    print("✅ Database reset completed successfully!")

if __name__ == "__main__":
    reset_database()
#!/usr/bin/env python3
"""
Script to add sample student data for years 2027-2034 to make them visible in the dashboard
"""
import sqlite3
import os

def add_sample_data():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check if we already have data for years 2027-2034
    print("Checking existing data for years 2027-2034...")
    
    for year in range(2027, 2035):
        cursor.execute("SELECT COUNT(*) FROM students WHERE year = ? OR year LIKE ?", 
                      (str(year), f"%-{year}"))
        count = cursor.fetchone()[0]
        print(f"Year {year}: {count} records found")
    
    # Add sample data for years 2027-2034
    print("\nAdding sample data for years 2027-2034...")
    
    # Sample data for each year
    sample_students = []
    for year in range(2027, 2035):
        start_year = year - 3  # Assuming 4-year programs
        end_year = year
        sample_students.extend([
            (f'IT{start_year}001', f'Student {year} Alpha', f'student{year}a@example.com', f'{start_year}-{end_year}', 'Information Technology', 'active'),
            (f'IT{start_year}002', f'Student {year} Beta', f'student{year}b@example.com', f'{start_year}-{end_year}', 'Information Technology', 'active'),
            (f'IT{start_year}003', f'Student {year} Gamma', f'student{year}c@example.com', f'{start_year}-{end_year}', 'Computer Science', 'active'),
        ])
    
    try:
        cursor.executemany("""
            INSERT OR IGNORE INTO students (reg_no, name, email, year, department, status) 
            VALUES (?, ?, ?, ?, ?, ?)
        """, sample_students)
        
        conn.commit()
        print(f"Added {len(sample_students)} sample student records for years 2027-2034")
        
        # Verify the data was added
        print("\nVerifying data after insertion:")
        for year in range(2027, 2035):
            cursor.execute("SELECT COUNT(*) FROM students WHERE year = ? OR year LIKE ?", 
                          (str(year), f"%-{year}"))
            count = cursor.fetchone()[0]
            print(f"Year {year}: {count} records found")
        
    except Exception as e:
        print(f"Error adding sample data: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    add_sample_data()
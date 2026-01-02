#!/usr/bin/env python3
"""
Script to clean up invalid year values in the student database
"""
import sqlite3
import os
import re

def clean_invalid_years():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("=== CLEANING INVALID YEAR VALUES ===")
    
    # Find invalid year values (not following YYYY or YYYY-YYYY format)
    cursor.execute("SELECT DISTINCT year FROM students WHERE year IS NOT NULL AND year != ''")
    all_years = cursor.fetchall()
    
    invalid_years = []
    valid_year_pattern = re.compile(r'^\d{4}$|^\d{4}-\d{4}$')  # YYYY or YYYY-YYYY format
    
    for year_row in all_years:
        year_val = year_row[0]
        if not valid_year_pattern.match(year_val):
            # Check if it looks like it could be a valid range with formatting issues
            cleaned = re.sub(r'[^\d\-]', '', year_val)  # Remove non-numeric characters except dash
            if not valid_year_pattern.match(cleaned):
                invalid_years.append(year_val)
    
    print(f"Invalid year values found: {invalid_years}")
    
    if invalid_years:
        print("Cleaning up invalid year values...")
        
        # Update invalid years to NULL so they can be properly set later
        placeholders = ','.join(['?' for _ in invalid_years])
        cursor.execute(f"UPDATE students SET year = NULL WHERE year IN ({placeholders})", invalid_years)
        
        conn.commit()
        print(f"Cleaned {len(invalid_years)} invalid year values")
    else:
        print("No invalid year values found.")
    
    # Show the current state after cleaning
    cursor.execute("SELECT COUNT(*) FROM students WHERE year IS NULL OR year = ''")
    empty_year_count = cursor.fetchone()[0]
    print(f"Students with empty year after cleaning: {empty_year_count}")
    
    # Show a few remaining records
    cursor.execute("SELECT id, reg_no, name, year FROM students WHERE year IS NULL OR year = '' ORDER BY id DESC LIMIT 10")
    null_year_students = cursor.fetchall()
    if null_year_students:
        print("Sample students with empty years:")
        for student in null_year_students:
            print(f"  ID: {student[0]}, Reg: {student[1]}, Name: {student[2]}, Year: '{student[3]}'")
    
    conn.close()
    print("\nCleanup complete. Now you can upload properly formatted Excel files.")

if __name__ == "__main__":
    clean_invalid_years()
#!/usr/bin/env python3
"""
Script to verify frontend display issues with student data
"""
import sqlite3
import os

def verify_frontend_display():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("=== VERIFYING FRONTEND DISPLAY ISSUES ===")
    
    # Show total students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_count = cursor.fetchone()[0]
    print(f"Total students in database: {total_count}")
    
    # Show students by year
    print("\nStudents by year:")
    for year in range(2023, 2035):
        cursor.execute("SELECT COUNT(*) FROM students WHERE year = ? OR year LIKE ?", 
                      (str(year), f"%-{year}"))
        count = cursor.fetchone()[0]
        print(f"  Year {year}: {count} students")
    
    # Show recent students to verify they exist
    print(f"\nRecent 5 students added:")
    cursor.execute("SELECT id, reg_no, name, year, department, status FROM students ORDER BY id DESC LIMIT 5")
    recent_students = cursor.fetchall()
    for student in recent_students:
        print(f"  ID: {student[0]}, Reg: {student[1]}, Name: {student[2]}, Year: {student[3]}, Dept: {student[4]}")
    
    # Check if there are students with valid years that should be showing up
    print(f"\nStudents with valid year formats (2023-2034):")
    valid_years = []
    for year in range(2023, 2035):
        cursor.execute("SELECT COUNT(*) FROM students WHERE year = ? OR year LIKE ?", 
                      (str(year), f"%-{year}"))
        count = cursor.fetchone()[0]
        if count > 0:
            valid_years.append((year, count))
    
    for year, count in valid_years:
        print(f"  Year {year}: {count} students")
    
    # Check for students that might have invalid year values
    cursor.execute("SELECT COUNT(*) FROM students WHERE year IS NULL OR year = '' OR year NOT LIKE '____' AND year NOT LIKE '____-____'")
    invalid_year_count = cursor.fetchone()[0]
    print(f"\nStudents with potentially invalid year values: {invalid_year_count}")
    
    if invalid_year_count > 0:
        cursor.execute("SELECT id, reg_no, name, year FROM students WHERE year IS NULL OR year = '' OR (year NOT LIKE '____' AND year NOT LIKE '____-____') ORDER BY id DESC LIMIT 5")
        invalid_students = cursor.fetchall()
        print("Sample invalid year records:")
        for student in invalid_students:
            print(f"  ID: {student[0]}, Reg: {student[1]}, Name: {student[2]}, Year: '{student[3]}'")
    
    conn.close()
    
    print("\n=== TROUBLESHOOTING STEPS ===")
    print("1. Make sure you're checking the correct year page in the frontend")
    print("2. Students appear only on their corresponding year page (e.g., 2025 students appear on 2025 page)")
    print("3. If you added students for year 2025, go to the 2025 page to see them")
    print("4. Verify your Excel file has the correct format with Year column filled properly")
    print("5. The Year column should be either 'YYYY' format or 'YYYY-YYYY' range format")

if __name__ == "__main__":
    verify_frontend_display()
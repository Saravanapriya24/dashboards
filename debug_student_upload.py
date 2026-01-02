#!/usr/bin/env python3
"""
Script to debug student upload issues by checking the database content
"""
import sqlite3
import os

def debug_student_upload():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("=== DEBUGGING STUDENT UPLOAD ===")
    
    # Count total students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_count = cursor.fetchone()[0]
    print(f"Total students in database: {total_count}")
    
    # Show all years present in the database
    cursor.execute("SELECT DISTINCT year FROM students ORDER BY year")
    years = cursor.fetchall()
    print(f"Years in database: {[year[0] for year in years]}")
    
    # Show recent students to see if uploads are working
    cursor.execute("SELECT id, reg_no, name, year, department, status FROM students ORDER BY id DESC LIMIT 10")
    recent_students = cursor.fetchall()
    print(f"\nRecent 10 students added:")
    for student in recent_students:
        print(f"  ID: {student[0]}, Reg: {student[1]}, Name: {student[2]}, Year: {student[3]}, Dept: {student[4]}")
    
    # Check for students with specific year patterns
    print(f"\n=== YEAR BREAKDOWN ===")
    for year in ['2023', '2024', '2025', '2026']:
        cursor.execute("SELECT COUNT(*) FROM students WHERE year = ? OR year LIKE ? OR year LIKE ?", 
                      (year, f"{year}-%", f"%-{year}"))
        count = cursor.fetchone()[0]
        print(f"Students for year {year}: {count}")
    
    # Check for students with empty years
    cursor.execute("SELECT COUNT(*) FROM students WHERE year IS NULL OR year = ''")
    empty_year_count = cursor.fetchone()[0]
    print(f"Students with empty year: {empty_year_count}")
    
    # Check for students added recently that might be from Excel uploads
    cursor.execute("SELECT id, reg_no, name, year, department FROM students WHERE name LIKE '%Test%' OR name LIKE '%Student%' ORDER BY id DESC LIMIT 10")
    test_students = cursor.fetchall()
    if test_students:
        print(f"\nTest/Temporary students (possibly from uploads):")
        for student in test_students:
            print(f"  ID: {student[0]}, Reg: {student[1]}, Name: {student[2]}, Year: {student[3]}")
    
    conn.close()

if __name__ == "__main__":
    debug_student_upload()
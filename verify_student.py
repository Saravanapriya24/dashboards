#!/usr/bin/env python3
"""
Script to verify that the student was added to the database
"""
import sqlite3

def verify_student():
    conn = sqlite3.connect('itdashboard.db')
    cursor = conn.cursor()

    # Check for the newly added student
    cursor.execute("SELECT * FROM students WHERE reg_no = 'IT2023001'")
    student = cursor.fetchone()
    if student:
        print('✅ Student found in database:', student)
    else:
        print('❌ Student not found in database')

    # Also check total count
    cursor.execute('SELECT COUNT(*) FROM students')
    count = cursor.fetchone()[0]
    print('📊 Total students in database:', count)
    
    # Check for 2023 students
    cursor.execute("SELECT COUNT(*) FROM students WHERE year LIKE '%2023%' OR year = '2023'")
    count_2023 = cursor.fetchone()[0]
    print('📊 Students from 2023:', count_2023)

    conn.close()

if __name__ == "__main__":
    verify_student()
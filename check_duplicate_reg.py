#!/usr/bin/env python3
"""
Script to check for duplicate registration numbers in the database
"""
import sqlite3
import os

def check_duplicate_reg():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check for the specific reg number mentioned
    cursor.execute("SELECT COUNT(*) FROM students WHERE reg_no = 'safsd'")
    count = cursor.fetchone()[0]
    print(f'Registration number safsd exists: {count} times')

    if count > 0:
        cursor.execute("SELECT id, name, year FROM students WHERE reg_no = 'safsd'")
        records = cursor.fetchall()
        print('Records found:')
        for record in records:
            print(f'  ID: {record[0]}, Name: {record[1]}, Year: {record[2]}')
    
    # Also check for other potentially problematic records
    cursor.execute("SELECT reg_no, COUNT(*) FROM students WHERE reg_no IS NOT NULL GROUP BY reg_no HAVING COUNT(*) > 1 LIMIT 10")
    duplicates = cursor.fetchall()
    if duplicates:
        print('\nOther duplicate registration numbers found:')
        for reg_no, count in duplicates:
            print(f'  {reg_no}: appears {count} times')
    
    # Show some sample of the registration numbers to understand the pattern
    cursor.execute("SELECT DISTINCT reg_no FROM students WHERE reg_no IS NOT NULL ORDER BY reg_no LIMIT 15")
    reg_numbers = cursor.fetchall()
    print(f'\nSample of registration numbers in database:')
    for reg_no in reg_numbers:
        print(f'  {reg_no[0]}')
    
    conn.close()

if __name__ == "__main__":
    check_duplicate_reg()
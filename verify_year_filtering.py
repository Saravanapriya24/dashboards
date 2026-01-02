#!/usr/bin/env python3
"""
Script to verify that year filtering works correctly for all years 2023-2034
"""
import sqlite3
import os

def verify_year_filtering():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Verifying year filtering for years 2023-2034...")
    print("="*50)
    
    # Check each year from 2023 to 2034
    for year in range(2023, 2035):
        # This mimics the backend filtering logic
        # First get all students
        cursor.execute('SELECT * FROM students ORDER BY id ASC')
        all_rows = cursor.fetchall()
        all_columns = [column[0] for column in cursor.description]
        
        # Filter in Python based on year logic (same as backend)
        filtered_rows = []
        for row in all_rows:
            row_dict = dict(zip(all_columns, row))
            student_year = row_dict.get('year', '')
            if student_year:
                student_year = student_year.strip()
            
            # Check for exact match
            if student_year == str(year):
                filtered_rows.append(row)
            # Check for range match
            elif student_year and '-' in student_year:  # Check if it's a year range
                try:
                    start_year, end_year = student_year.split('-')
                    start_year = start_year.strip()
                    end_year = end_year.strip()
                    
                    # Check if the requested year is part of the range
                    if str(year).isdigit() and start_year.isdigit() and end_year.isdigit():
                        req_year = int(year)
                        start_int = int(start_year)
                        end_int = int(end_year)
                        
                        if start_int <= req_year <= end_int:
                            filtered_rows.append(row)
                except ValueError:
                    continue
            # If student has no year assigned, include them
            elif not student_year:
                filtered_rows.append(row)
        
        print(f"Year {year}: {len(filtered_rows)} records found")
        
        # Show sample records for years with data
        if len(filtered_rows) > 0:
            print(f"  Sample records:")
            for i, row in enumerate(filtered_rows[:2]):  # Show first 2 records
                row_dict = dict(zip(all_columns, row))
                print(f"    {i+1}. {row_dict.get('reg_no', 'N/A')} - {row_dict.get('name', 'N/A')} (Year: {row_dict.get('year', 'N/A')})")
            if len(filtered_rows) > 2:
                print(f"    ... and {len(filtered_rows) - 2} more records")
    
    conn.close()
    print("\nVerification complete!")

if __name__ == "__main__":
    verify_year_filtering()
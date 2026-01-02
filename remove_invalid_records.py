#!/usr/bin/env python3
"""
Script to remove invalid student records from the database
"""
import sqlite3
import os

def remove_invalid_records():
    # Connect to the database
    db_path = os.path.join(os.path.dirname(__file__), 'itdashboard.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("=== REMOVING INVALID STUDENT RECORDS ===")
    
    # Find records with invalid data (empty or placeholder names/registration numbers)
    cursor.execute("""
        SELECT id, reg_no, name, year 
        FROM students 
        WHERE (name IS NULL OR name = '' OR name LIKE '%Test%' OR name LIKE '%Student%' OR name LIKE '%test%' OR name LIKE '%student%' OR name LIKE '%123%' OR name LIKE '%456%' OR name LIKE '%789%' OR name LIKE '%012%' OR name LIKE '%3546%' OR name LIKE '%vhjb%' OR name LIKE '%hgc%')
        AND (reg_no LIKE '%tfuyhhn%' OR reg_no LIKE '%tyhvb%' OR reg_no LIKE '%gyftrx%' OR reg_no LIKE '%asfvsd%' OR reg_no LIKE '%szfs%' OR reg_no LIKE '%e565677%' OR reg_no LIKE '%sged%' OR reg_no LIKE '%6tg%' OR reg_no LIKE '%ewte%' OR reg_no LIKE '%fds%' OR reg_no LIKE '%t%' OR reg_no LIKE '%ty%' OR reg_no LIKE '%r%' OR reg_no LIKE '%w%' OR reg_no LIKE '%y%' OR reg_no LIKE '%u%' OR reg_no LIKE '%i%' OR reg_no LIKE '%o%' OR reg_no LIKE '%a%' OR reg_no LIKE '%s%' OR reg_no LIKE '%d%' OR reg_no LIKE '%f%' OR reg_no LIKE '%g%' OR reg_no LIKE '%h%' OR reg_no LIKE '%j%' OR reg_no LIKE '%k%' OR reg_no LIKE '%l%' OR reg_no LIKE '%z%' OR reg_no LIKE '%x%' OR reg_no LIKE '%c%' OR reg_no LIKE '%v%' OR reg_no LIKE '%b%' OR reg_no LIKE '%n%' OR reg_no LIKE '%m%' OR LENGTH(reg_no) <= 1 OR reg_no LIKE '%123%' OR reg_no LIKE '%456%' OR reg_no LIKE '%789%' OR reg_no LIKE '%012%')
        ORDER BY id DESC
    """)
    
    invalid_records = cursor.fetchall()
    
    if invalid_records:
        print(f"Found {len(invalid_records)} invalid records to remove:")
        for record in invalid_records:
            print(f"  ID: {record[0]}, Reg: {record[1]}, Name: {record[2]}, Year: {record[3]}")
        
        # Get the IDs to remove
        ids_to_remove = [record[0] for record in invalid_records]
        placeholders = ','.join(['?' for _ in ids_to_remove])
        
        # Remove the invalid records
        cursor.execute(f"DELETE FROM students WHERE id IN ({placeholders})", ids_to_remove)
        conn.commit()
        
        print(f"\nRemoved {len(invalid_records)} invalid records.")
    else:
        print("No obviously invalid records found.")
    
    # Also remove records where both name and reg_no look like test data
    cursor.execute("""
        SELECT id, reg_no, name, year 
        FROM students 
        WHERE (name LIKE '%t%' OR name LIKE '%y%' OR name LIKE '%h%' OR name LIKE '%j%' OR name LIKE '%w%' OR name LIKE '%r%' OR name LIKE '%e%' OR LENGTH(name) <= 1 OR (name GLOB '[0-9]*' AND name NOT GLOB '*[A-Za-z]*'))
        AND (LENGTH(reg_no) <= 2 OR reg_no LIKE '%123%' OR reg_no LIKE '%456%' OR (reg_no GLOB '[a-z]*' AND reg_no NOT GLOB '*[A-Z0-9]*') OR LENGTH(reg_no) = 1)
        AND year IS NULL
        ORDER BY id DESC
    """)
    
    more_invalid = cursor.fetchall()
    
    if more_invalid:
        print(f"\nFound {len(more_invalid)} additional invalid records to remove:")
        for record in more_invalid:
            print(f"  ID: {record[0]}, Reg: {record[1]}, Name: {record[2]}, Year: {record[3]}")
        
        # Get the IDs to remove
        ids_to_remove = [record[0] for record in more_invalid]
        placeholders = ','.join(['?' for _ in ids_to_remove])
        
        # Remove the additional invalid records
        cursor.execute(f"DELETE FROM students WHERE id IN ({placeholders})", ids_to_remove)
        conn.commit()
        
        print(f"Removed {len(more_invalid)} additional invalid records.")
    
    # Count remaining records
    cursor.execute("SELECT COUNT(*) FROM students")
    remaining_count = cursor.fetchone()[0]
    print(f"\nTotal students remaining in database: {remaining_count}")
    
    conn.close()
    print("\nCleanup complete. Database is now ready for proper Excel uploads.")

if __name__ == "__main__":
    remove_invalid_records()
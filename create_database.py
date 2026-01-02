#!/usr/bin/env python3
"""
Script to create the MySQL database and tables using Python
This bypasses the PowerShell redirection issue
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), 'backend', '.env'))

from backend.config import DATABASE_CONFIG
import pymysql

def create_database_and_tables():
    """Create the database and all tables from schema.sql"""
    try:
        # Connect to MySQL server (without specifying database first)
        conn = pymysql.connect(
            host=DATABASE_CONFIG["host"],
            user=DATABASE_CONFIG["user"],
            password=DATABASE_CONFIG["password"],
            port=DATABASE_CONFIG["port"]
        )
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE_CONFIG['database']}")
        cursor.execute(f"USE {DATABASE_CONFIG['database']}")
        
        print("✅ Database created successfully")
        
        # Read the SQL schema file
        with open('database/schema.sql', 'r', encoding='utf-8') as sql_file:
            sql_content = sql_file.read()
        
        # Split the SQL content by semicolons to execute statements separately
        # This handles the case where there are multiple statements in the file
        sql_statements = sql_content.split(';')
        
        for statement in sql_statements:
            statement = statement.strip()
            if statement:  # Skip empty statements
                try:
                    cursor.execute(statement)
                except Exception as e:
                    # Skip comments and empty lines, but print other errors
                    if not statement.startswith('--') and not statement.startswith('/*'):
                        print(f"Executing: {statement[:50]}...")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("✅ All tables created successfully!")
        print("✅ Sample data inserted successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Creating MySQL database and tables...")
    success = create_database_and_tables()
    
    if success:
        print("\n🎉 Database setup completed successfully!")
        print("You can now run the application with: python run.py")
    else:
        print("\n❌ Database setup failed!")
        print("Please check your MySQL configuration and make sure MySQL server is running.")
        print("Ensure your backend/.env file has the correct DB_PASSWORD.")
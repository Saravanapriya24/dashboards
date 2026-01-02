#!/usr/bin/env python3
"""
Troubleshooting script to check database setup and create admin user
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), 'backend', '.env'))

from backend.config import DATABASE_CONFIG
import pymysql

def check_database_connection():
    """Check if we can connect to the database"""
    try:
        # Connect to MySQL server (without specifying database first)
        conn = pymysql.connect(
            host=DATABASE_CONFIG["host"],
            user=DATABASE_CONFIG["user"],
            password=DATABASE_CONFIG["password"],
            port=DATABASE_CONFIG["port"]
        )
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute("SHOW DATABASES")
        databases = [db[0] for db in cursor.fetchall()]
        
        if DATABASE_CONFIG['database'] in databases:
            print(f"✅ Database '{DATABASE_CONFIG['database']}' exists")
            
            # Connect to the specific database
            cursor.execute(f"USE {DATABASE_CONFIG['database']}")
            
            # Check if users table exists
            cursor.execute("SHOW TABLES")
            tables = [table[0] for table in cursor.fetchall()]
            
            if 'users' in tables:
                print("✅ 'users' table exists")
                
                # Check if admin user exists
                cursor.execute("SELECT * FROM users WHERE username='admin'")
                admin_user = cursor.fetchone()
                
                if admin_user:
                    print(f"✅ Admin user exists: ID={admin_user[0]}, Username={admin_user[1]}, Email={admin_user[2]}")
                    print("   (Password is stored, but not displayed for security)")
                else:
                    print("❌ Admin user does not exist - will create one")
                    
                    # Create admin user
                    cursor.execute("""
                        INSERT INTO users (username, email, password, role) 
                        VALUES (%s, %s, %s, %s)
                    """, ('admin', 'admin@gmail.com', 'admin123', 'admin'))
                    conn.commit()
                    print("✅ Admin user created successfully")
            else:
                print("❌ 'users' table does not exist")
                # Create the tables from schema
                print("Creating tables from schema...")
                with open('database/schema.sql', 'r', encoding='utf-8') as sql_file:
                    sql_content = sql_file.read()
                
                # Execute the schema (excluding the CREATE DATABASE statement)
                statements = sql_content.split(';')
                for statement in statements:
                    statement = statement.strip()
                    if statement and 'CREATE DATABASE' not in statement.upper():
                        try:
                            cursor.execute(statement)
                        except Exception as e:
                            if 'CREATE' in statement.upper() or 'INSERT' in statement.upper():
                                print(f"   (Note: {e})")
                
                conn.commit()
                print("✅ Tables created from schema")
                
                # Verify admin user exists after schema creation
                cursor.execute("SELECT * FROM users WHERE username='admin'")
                admin_user = cursor.fetchone()
                if admin_user:
                    print("✅ Admin user exists after schema creation")
                else:
                    # Create admin user manually
                    cursor.execute("""
                        INSERT INTO users (username, email, password, role) 
                        VALUES (%s, %s, %s, %s)
                    """, ('admin', 'admin@gmail.com', 'admin123', 'admin'))
                    conn.commit()
                    print("✅ Admin user created after schema")
        
        else:
            print(f"❌ Database '{DATABASE_CONFIG['database']}' does not exist")
            # Create database and tables
            cursor.execute(f"CREATE DATABASE {DATABASE_CONFIG['database']}")
            cursor.execute(f"USE {DATABASE_CONFIG['database']}")
            print(f"✅ Database '{DATABASE_CONFIG['database']}' created")
            
            # Create tables from schema
            with open('database/schema.sql', 'r', encoding='utf-8') as sql_file:
                sql_content = sql_file.read()
            
            statements = sql_content.split(';')
            for statement in statements:
                statement = statement.strip()
                if statement and 'CREATE DATABASE' not in statement.upper():
                    try:
                        cursor.execute(statement)
                    except Exception as e:
                        if 'CREATE' in statement.upper() or 'INSERT' in statement.upper():
                            print(f"   (Note: {e})")
            
            conn.commit()
            print("✅ Tables created from schema")
    
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure MySQL server is running")
        print("2. Check your backend/.env file has the correct DB_PASSWORD")
        print("3. Verify MySQL is installed and accessible from command line")
        print("4. Make sure the user 'root' exists and has proper permissions")
        return False

def test_backend_connection():
    """Test if the backend can connect to the database"""
    print("\n🔍 Testing backend database connection...")
    try:
        from backend.db import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        print("✅ Backend can connect to database")
        return True
    except Exception as e:
        print(f"❌ Backend database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Database Troubleshooting Tool")
    print("="*50)
    
    db_ok = check_database_connection()
    backend_ok = test_backend_connection()
    
    print("\n📋 Summary:")
    print(f"Database connection: {'✅ OK' if db_ok else '❌ FAILED'}")
    print(f"Backend connection: {'✅ OK' if backend_ok else '❌ FAILED'}")
    
    if db_ok and backend_ok:
        print("\n✅ Database is properly set up with admin user!")
        print("   Username: admin")
        print("   Password: admin123")
        print("   You can now start the application with: python run.py")
    else:
        print("\n❌ Database setup incomplete. Please fix the errors above.")
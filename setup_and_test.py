#!/usr/bin/env python3
"""
Setup and Test Script for IT Dashboard Project
This script will:
1. Create the MySQL database and tables
2. Insert sample data
3. Start the Flask application
4. Test the APIs
"""

import os
import sys
import subprocess
import time
import requests
import threading
from backend.config import DATABASE_CONFIG
import pymysql

def create_database():
    """Create the MySQL database and tables"""
    print("🔧 Creating MySQL database and tables...")
    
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
        
        # Close connection to server
        cursor.close()
        conn.close()
        
        print("✅ Database created successfully")
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False
    
    # Now run the schema SQL file
    try:
        result = subprocess.run([
            'mysql', 
            f'-h{DATABASE_CONFIG["host"]}', 
            f'-u{DATABASE_CONFIG["user"]}', 
            f'-p{DATABASE_CONFIG["password"]}', 
            f'-P{DATABASE_CONFIG["port"]}', 
            DATABASE_CONFIG['database']
        ], input=open('database/schema.sql', 'r').read(), text=True, capture_output=True)
        
        if result.returncode == 0:
            print("✅ Tables created successfully")
            return True
        else:
            print(f"❌ Error running schema: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ MySQL command not found. Please make sure MySQL is installed and in PATH.")
        print("Alternatively, you can manually run: mysql -u root -p < database/schema.sql")
        return False
    except Exception as e:
        print(f"❌ Error running schema: {e}")
        return False

def start_flask_app():
    """Start the Flask application in a separate thread"""
    print("🚀 Starting Flask application...")
    
    # Change to the project directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Import and start the Flask app
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
    
    from run import app
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def test_apis():
    """Test the APIs to make sure everything is working"""
    print("\n🔍 Testing APIs...")
    
    # Wait a bit for the server to start
    time.sleep(3)
    
    apis = [
        ('Students', 'http://127.0.0.1:5000/api/students'),
        ('Faculty', 'http://127.0.0.1:5000/api/faculty'),
        ('Events', 'http://127.0.0.1:5000/api/events'),
        ('Programs', 'http://127.0.0.1:5000/api/programs'),
        ('Achievements', 'http://127.0.0.1:5000/api/achievements'),
        ('Session Check', 'http://127.0.0.1:5000/api/session'),
    ]
    
    for name, url in apis:
        try:
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                data = r.json()
                if isinstance(data, list):
                    print(f'✅ {name}: {len(data)} records retrieved')
                else:
                    print(f'✅ {name}: Success - {data.get("status", "OK")}')
            else:
                print(f'❌ {name}: HTTP {r.status_code}')
        except Exception as e:
            print(f'❌ {name}: Error - {str(e)}')
        time.sleep(0.5)  # Small delay between requests

def main():
    print("🎓 IT Dashboard Setup and Test")
    print("="*50)
    
    # Step 1: Create database
    if not create_database():
        print("\n❌ Database setup failed. Please check your MySQL configuration.")
        return
    
    print("\n✅ Database setup completed successfully!")
    
    # Step 2: Start Flask app in a separate thread
    print("\n📋 Starting the application...")
    flask_thread = threading.Thread(target=start_flask_app, daemon=True)
    flask_thread.start()
    
    # Step 3: Test APIs
    test_apis()
    
    print("\n🎯 Setup and test completed!")
    print("\n💡 How to use the application:")
    print("   1. Backend API running at: http://localhost:5000")
    print("   2. Frontend available at: http://localhost:5000/index")
    print("   3. Login with: admin@gmail.com / admin / admin")
    print("   4. Excel upload: Use the upload button on the students page")
    print("   5. PDF export: Use the export button on relevant pages")
    print("\n📝 The application is now running. Press Ctrl+C to stop.")
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        sys.exit(0)

if __name__ == "__main__":
    main()
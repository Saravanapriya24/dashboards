import pymysql
from backend.config import DATABASE_CONFIG

def debug_users():
    """Check what users are actually in the database"""
    try:
        conn = pymysql.connect(
            host=DATABASE_CONFIG["host"],
            user=DATABASE_CONFIG["user"],
            password=DATABASE_CONFIG["password"],
            database=DATABASE_CONFIG["database"],
            port=DATABASE_CONFIG["port"]
        )
        cursor = conn.cursor()
        
        # Check all users
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        print("Users in database:")
        for user in users:
            print(f"ID: {user[0]}, Username: {user[1]}, Email: {user[2]}, Password: {user[3]}, Role: {user[4]}")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Error connecting to database: {e}")

def test_login():
    """Test login with different credentials"""
    import requests
    import json
    
    # Test different possible passwords
    passwords_to_test = ['admin', 'admin123', 'admin@gmail.com', '']
    
    for pwd in passwords_to_test:
        try:
            response = requests.post(
                'http://127.0.0.1:5000/api/login',
                headers={'Content-Type': 'application/json'},
                data=json.dumps({
                    'username': 'admin',
                    'password': pwd
                })
            )
            
            print(f"Trying password '{pwd}': Status {response.status_code}")
            if response.status_code == 200:
                print(f"  Success: {response.json()}")
            else:
                print(f"  Failed: {response.json()}")
                
        except Exception as e:
            print(f"Error testing password '{pwd}': {e}")

if __name__ == "__main__":
    print("=== Database User Check ===")
    debug_users()
    print("\n=== Login Test ===")
    test_login()
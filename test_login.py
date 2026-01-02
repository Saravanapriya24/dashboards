import requests
import json

# Test the login API
try:
    response = requests.post(
        'http://127.0.0.1:5000/api/login',
        headers={'Content-Type': 'application/json'},
        data=json.dumps({
            'username': 'admin',
            'password': 'admin123'
        })
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Login result: {data}")
    else:
        print(f"Login failed with status {response.status_code}")
        
except Exception as e:
    print(f"Error testing login: {e}")
    print("Make sure the server is running on http://127.0.0.1:5000")
#!/usr/bin/env python3
"""
Test script to verify that the add student functionality works
"""
import requests
import json

def test_add_student():
    # Test adding a student
    url = "http://127.0.0.1:5000/api/students"
    
    # Test data for a 2023 student
    student_data = {
        "reg_no": "IT2023001",
        "name": "Test Student 2023",
        "email": "test.student.2023@example.com",
        "year": "2023",
        "department": "Information Technology",
        "status": "active"
    }
    
    print("Attempting to add a student...")
    print(f"Data: {json.dumps(student_data, indent=2)}")
    
    try:
        response = requests.post(url, json=student_data, headers={'Content-Type': 'application/json'})
        print(f"Response Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
        
        if response.status_code == 201:
            print("✅ Student added successfully!")
        else:
            print("❌ Failed to add student")
            
    except Exception as e:
        print(f"❌ Error occurred: {e}")

if __name__ == "__main__":
    test_add_student()
#!/usr/bin/env python3
"""
Test script to verify API functionality
"""
import requests
import json

def test_api():
    print("Testing API functionality...")
    
    # Test adding a student
    url = 'http://127.0.0.1:5000/api/students'
    student_data = {
        'reg_no': 'IT2023003',
        'name': 'Third Test Student 2023',
        'email': 'third.test.2023@example.com',
        'year': '2023',
        'department': 'Information Technology',
        'status': 'active'
    }

    print("Adding student...")
    response = requests.post(url, json=student_data)
    print(f'Add student response: {response.status_code}')
    print(f'Response text: {response.text}')

    # Now get students for 2023 to verify
    print("\nGetting students for 2023...")
    response = requests.get('http://127.0.0.1:5000/api/students?year=2023')
    print(f'Get students response: {response.status_code}')
    if response.status_code == 200:
        data = response.json()
        print(f'Number of students returned: {len(data)}')
        for student in data:
            print(f'  Student: {student["name"]} (ID: {student["id"]}, Reg: {student["reg_no"]})')

if __name__ == "__main__":
    test_api()
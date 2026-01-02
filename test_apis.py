import requests

print('🔍 TESTING API DATA RETRIEVAL:')
print('=' * 60)

apis = [
    ('Students', 'http://127.0.0.1:5000/api/students'),
    ('Faculty', 'http://127.0.0.1:5000/api/faculty'),
    ('Events', 'http://127.0.0.1:5000/api/events'),
    ('Programs', 'http://127.0.0.1:5000/api/programs'),
    ('Achievements', 'http://127.0.0.1:5000/api/achievements')
]

for name, url in apis:
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            print(f'✅ {name}: {len(data)} records retrieved')
            if data:
                if isinstance(data[0], dict):
                    print(f'   First item keys: {list(data[0].keys())}')
                    print(f'   Sample data: {data[0]}')
                else:
                    print(f'   First item: {data[0]}')
        else:
            print(f'❌ {name}: HTTP {r.status_code}')
    except Exception as e:
        print(f'❌ {name}: Error - {str(e)}')
    print()

print('🎯 If APIs work but frontend shows no data:')
print('   1. Check browser console (F12) for JavaScript errors')
print('   2. Check Network tab for failed API calls')
print('   3. Verify frontend JS files are loading')
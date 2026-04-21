import requests

try:
    # Test without slash
    res = requests.post('http://localhost:8000/api/auth/register', json={'name': 'Test', 'email': 'test@example.com', 'password': 'password123'})
    print(f"Status (no slash): {res.status_code}")
    print(f"Response: {res.text}")
except Exception as e:
    print(f"Error: {e}")

try:
    # Test with slash
    res = requests.post('http://localhost:8000/api/auth/register/', json={'name': 'Test', 'email': 'test2@example.com', 'password': 'password123'})
    print(f"Status (with slash): {res.status_code}")
    print(f"Response: {res.text}")
except Exception as e:
    print(f"Error: {e}")

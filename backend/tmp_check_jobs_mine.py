from app import create_app

app = create_app()
with app.app_context():
    client = app.test_client()
    resp = client.post('/api/login', json={'email':'sarah.chen@techflow.com','password':'Password123!'})
    print('login', resp.status_code, resp.get_json())
    token = resp.get_json().get('token')
    headers = {'Authorization': f'Bearer {token}'}
    r = client.get('/api/jobs/mine', headers=headers)
    print('/api/jobs/mine', r.status_code)
    print(r.get_json())

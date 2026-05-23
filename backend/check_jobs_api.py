from app import create_app
app = create_app()
with app.test_client() as c:
    r = c.get('/api/jobs')
    print('status:', r.status_code)
    try:
        data = r.get_json()
        if isinstance(data, list):
            print('jobs returned:', len(data))
            print('sample types:', [j.get('job_type') for j in data[:10]])
        else:
            print('response not list:', data)
    except Exception as e:
        print('error parsing json:', e)

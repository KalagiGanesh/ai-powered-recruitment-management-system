import requests, json
base='http://127.0.0.1:5000/api'
# Register candidate
reg = requests.post(base+'/register', json={
  'full_name':'Test Candidate', 'email':'test.candidate@example.com', 'password':'password123', 'role':'candidate'
})
print('register', reg.status_code, reg.text)
# Login
log = requests.post(base+'/login', json={'email':'test.candidate@example.com','password':'password123'})
print('login', log.status_code, log.text)
if log.status_code==200:
    token = log.json()['token']
    print('TOKEN', token[:20])
else:
    token=None
# create a small PDF via PyMuPDF
import fitz
pdf_path='test_resume.pdf'
doc = fitz.open()
page = doc.new_page()
page.insert_text((72,72), 'Test Candidate\nPython, Flask, React, AWS, Docker')
doc.save(pdf_path)
print('Saved', pdf_path)
# Upload
if token:
    headers={'Authorization':f'Bearer {token}'}
    files={'file': open(pdf_path,'rb')}
    r = requests.post(base+'/resumes/upload', headers=headers, files=files)
    print('upload', r.status_code, r.text)
else:
    print('Login failed; cannot upload')

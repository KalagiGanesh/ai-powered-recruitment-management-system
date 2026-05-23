import os
os.environ['DATABASE_URL'] = 'sqlite:///recroot.db'

from app import create_app
from models import db
from sqlalchemy import text

app = create_app()
with app.app_context():
    # Create all tables first
    db.create_all()
    print("Tables created successfully!")
    
    # Read SQL file
    with open('instance/demo_data.sql', 'r') as f:
        sql_content = f.read()
    
    # Remove comments and split by semicolon
    lines = []
    for line in sql_content.split('\n'):
        if not line.strip().startswith('--'):
            lines.append(line)
    
    sql_content = '\n'.join(lines)
    
    # Execute each statement
    statements = [s.strip() for s in sql_content.split(';') if s.strip()]
    
    count = 0
    for statement in statements:
        if statement.strip():
            try:
                db.session.execute(text(statement))
                count += 1
            except Exception as e:
                print(f"Error: {e}")
                print(f"Statement: {statement[:100]}")
    
    db.session.commit()
    print(f"Executed {count} SQL statements!")
    
    # Verify
    from models import User, Company, Candidate, Job, Application, Resume, Interview, Notification
    print(f"\nData Summary:")
    print(f"  Users: {User.query.count()}")
    print(f"  Companies: {Company.query.count()}")
    print(f"  Candidates: {Candidate.query.count()}")
    print(f"  Jobs: {Job.query.count()}")
    print(f"  Applications: {Application.query.count()}")
    print(f"  Resumes: {Resume.query.count()}")
    print(f"  Interviews: {Interview.query.count()}")
    print(f"  Notifications: {Notification.query.count()}")

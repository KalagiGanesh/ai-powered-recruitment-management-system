from app import create_app
from models import db, Job, Company
from datetime import datetime, timedelta

app = create_app()

with app.app_context():

    existing_types = set()

    jobs = Job.query.all()

    for job in jobs:
        if job.job_type:
            existing_types.add(job.job_type.lower())

    company = Company.query.first()

    if not company:
        print("No company found in database.")
        exit()

    new_jobs = []

    if "remote" not in existing_types:
        new_jobs.append(
            Job(
                title="Frontend Developer Remote",
                description="Build responsive React applications remotely.",
                requirements="React, JavaScript, CSS",
                location="Remote",
                salary_range="80k-100k",
                job_type="Remote",
                status="open",
                deadline=datetime.now() + timedelta(days=30),
                company_id=company.company_id
            )
        )

    if "hybrid" not in existing_types:
        new_jobs.append(
            Job(
                title="Hybrid Backend Engineer",
                description="Develop scalable Flask APIs in hybrid mode.",
                requirements="Python, Flask, SQL",
                location="Hybrid",
                salary_range="90k-120k",
                job_type="Hybrid",
                status="open",
                deadline=datetime.now() + timedelta(days=30),
                company_id=company.company_id
            )
        )

    if "internship" not in existing_types:
        new_jobs.append(
            Job(
                title="Software Engineering Intern",
                description="Assist engineering team and learn modern development.",
                requirements="Python, HTML, CSS",
                location="Remote",
                salary_range="15k-25k",
                job_type="Internship",
                status="open",
                deadline=datetime.now() + timedelta(days=30),
                company_id=company.company_id
            )
        )

    if "contract" not in existing_types:
        new_jobs.append(
            Job(
                title="Contract UI Designer",
                description="Design modern interfaces for enterprise apps.",
                requirements="Figma, UI/UX",
                location="Remote",
                salary_range="50k-70k",
                job_type="Contract",
                status="open",
                deadline=datetime.now() + timedelta(days=30),
                company_id=company.company_id
            )
        )

    if "part-time" not in existing_types:
        new_jobs.append(
            Job(
                title="Part-Time Support Engineer",
                description="Handle support tickets and client issues.",
                requirements="Communication, Debugging",
                location="Hybrid",
                salary_range="30k-50k",
                job_type="Part-time",
                status="open",
                deadline=datetime.now() + timedelta(days=30),
                company_id=company.company_id
            )
        )

    if new_jobs:
        db.session.add_all(new_jobs)
        db.session.commit()
        print(f"Added {len(new_jobs)} new jobs.")
    else:
        print("All job types already exist.")
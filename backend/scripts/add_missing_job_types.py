"""
Run this script from the backend folder to add a small set of demo jobs for missing job types
without touching or deleting existing rows. Safe and idempotent.
Usage:
    python scripts/add_missing_job_types.py
"""

from app import create_app
from models import db, Job, Company

JOB_TEMPLATES = [
    {'title': 'Supplemental Remote Engineer', 'description': 'Remote role added safely.', 'requirements': 'Python, remote work', 'job_type': 'Remote', 'salary_range': '100k-130k'},
    {'title': 'Supplemental Hybrid Engineer', 'description': 'Hybrid role added safely.', 'requirements': 'DevOps, hybrid', 'job_type': 'Hybrid', 'salary_range': '110k-140k'},
    {'title': 'Supplemental Contract Developer', 'description': 'Contract role added safely.', 'requirements': 'Node.js, contract', 'job_type': 'Contract', 'salary_range': '70k-100k'},
    {'title': 'Supplemental Internship', 'description': 'Internship role added safely.', 'requirements': 'Learning mindset', 'job_type': 'Internship', 'salary_range': '20k-30k'},
    {'title': 'Supplemental Part-time Role', 'description': 'Part-time role added safely.', 'requirements': 'Flexible hours', 'job_type': 'Part-time', 'salary_range': '30k-50k'},
]


def main():
    app = create_app()
    with app.app_context():
        existing_types = {r[0] for r in db.session.query(Job.job_type).distinct().all()}
        needed = [t for t in ['Remote', 'Hybrid', 'Contract', 'Internship', 'Part-time'] if t not in existing_types]
        if not needed:
            print('All supplemental job types already present. No changes made.')
            return

        company = Company.query.first()
        if not company:
            print('No company found to attach jobs to. Create a company first or run seeder on empty DB.')
            return

        added = 0
        for tmpl in JOB_TEMPLATES:
            if tmpl['job_type'] in needed:
                job = Job(
                    company_id=company.company_id,
                    title=tmpl['title'],
                    description=tmpl['description'],
                    requirements=tmpl['requirements'],
                    status='open',
                    anonymous=False,
                    job_type=tmpl['job_type'],
                    salary_range=tmpl.get('salary_range')
                )
                db.session.add(job)
                added += 1

        if added:
            db.session.commit()
            print(f'Added {added} supplemental jobs: {needed}')
        else:
            print('Nothing to add.')


if __name__ == '__main__':
    main()

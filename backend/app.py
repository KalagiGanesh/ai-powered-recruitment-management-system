import os
from datetime import datetime, timedelta

from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager
from werkzeug.exceptions import HTTPException
from werkzeug.security import generate_password_hash
from config import Config
from models import db, User, Company, Candidate, Job
from routes.applications import apps_bp
from routes.resumes import resumes_bp

load_dotenv()


def seed_demo_data():
    demo_password = generate_password_hash('Password123!')

    companies = [
        {'company_name': 'TechFlow Labs', 'industry': 'SaaS & Cloud', 'location': 'San Francisco, CA'},
        {'company_name': 'CloudVenture', 'industry': 'Cloud Infrastructure', 'location': 'Seattle, WA'},
        {'company_name': 'AI Innovations Inc', 'industry': 'Artificial Intelligence', 'location': 'Boston, MA'},
        {'company_name': 'DataStream Solutions', 'industry': 'Big Data & Analytics', 'location': 'Austin, TX'},
        {'company_name': 'SecureNet Systems', 'industry': 'Cybersecurity', 'location': 'New York, NY'},
        {'company_name': 'DevOps Hub', 'industry': 'Infrastructure & DevOps', 'location': 'Portland, OR'},
        {'company_name': 'QuantumLeap Technologies', 'industry': 'Quantum Computing', 'location': 'Toronto, Canada'},
        {'company_name': 'NeuralPath AI', 'industry': 'Machine Learning', 'location': 'London, UK'},
        {'company_name': 'CloudForge Industries', 'industry': 'Edge Computing', 'location': 'Berlin, Germany'},
        {'company_name': 'ByteScale Ventures', 'industry': 'Full Stack Development', 'location': 'Singapore'}
    ]

    recruiters = [
        {'full_name': 'Sarah Chen', 'email': 'sarah.chen@techflow.com'},
        {'full_name': 'James Williams', 'email': 'james@cloudventure.com'},
        {'full_name': 'Priya Sharma', 'email': 'priya.sharma@aiinnovations.com'},
        {'full_name': 'Marcus Johnson', 'email': 'marcus@datastream.com'},
        {'full_name': 'Elena Rodriguez', 'email': 'elena@securenet.com'},
        {'full_name': 'David Park', 'email': 'david@devopshub.com'},
        {'full_name': 'Lisa Anderson', 'email': 'lisa@quantumleap.com'},
        {'full_name': 'Ahmed Hassan', 'email': 'ahmed@neuralpath.com'},
        {'full_name': 'Sophia Martinez', 'email': 'sophia@cloudforge.com'},
        {'full_name': 'Robert Chen', 'email': 'robert@bytescale.com'}
    ]

    demo_jobs = [
        {'title': 'Senior Full Stack Engineer', 'description': 'Build scalable web applications using Python Flask and React. Lead the platform team and own technical delivery.', 'requirements': 'Python, Flask, React, PostgreSQL, AWS, Kubernetes, 6+ years experience', 'job_type': 'Full-time', 'salary_range': '150k-200k'},
        {'title': 'AI Solutions Architect', 'description': 'Design and deploy AI-powered solutions across cloud platforms while shaping the technical roadmap.', 'requirements': 'AI, ML, cloud architecture, data pipelines, 8+ years', 'job_type': 'Remote', 'salary_range': '175k-215k'},
        {'title': 'Remote Product Data Analyst', 'description': 'Analyse product usage trends and build dashboards to guide go-to-market decisions.', 'requirements': 'SQL, Looker, analytics, experimentation, remote collaboration', 'job_type': 'Remote', 'salary_range': '100k-125k'},
        {'title': 'Hybrid DevOps Engineer', 'description': 'Implement hybrid cloud infrastructure and build resilient deployment pipelines.', 'requirements': 'Terraform, Kubernetes, AWS, hybrid cloud, CI/CD', 'job_type': 'Hybrid', 'salary_range': '130k-170k'},
        {'title': 'Contract API Developer', 'description': 'Ship a secure REST API integration for a high-growth SaaS business on a six-month contract.', 'requirements': 'Node.js, Express, API design, security, contract', 'job_type': 'Contract', 'salary_range': '90k-120k'},
        {'title': 'Internship: Frontend Engineer', 'description': 'Contribute to UI components, prototypes, and responsive page flows during a summer internship.', 'requirements': 'React, CSS, teamwork, fast learner', 'job_type': 'Internship', 'salary_range': '25k-30k'},
        {'title': 'Part-time Technical Writer', 'description': 'Produce documentation, release notes, and developer guides on a flexible part-time schedule.', 'requirements': 'Writing, markdown, technology, attention to detail', 'job_type': 'Part-time', 'salary_range': '40k-55k'},
        {'title': 'Remote Machine Learning Researcher', 'description': 'Conduct research on state-of-the-art ML models and publish internal technical reports.', 'requirements': 'Python, PyTorch, research, remote collaboration', 'job_type': 'Remote', 'salary_range': '150k-180k'},
        {'title': 'Hybrid Growth Marketer', 'description': 'Develop growth experiments and optimize acquisition funnels for B2B SaaS.', 'requirements': 'analytics, A/B testing, growth marketing, hybrid schedule', 'job_type': 'Hybrid', 'salary_range': '95k-120k'},
        {'title': 'Contract Cybersecurity Analyst', 'description': 'Deliver security assessments and patch management for enterprise systems on a fixed-term contract.', 'requirements': 'security audits, threat modeling, contract work', 'job_type': 'Contract', 'salary_range': '110k-140k'},
        {'title': 'Internship: Data Science', 'description': 'Work with mentorship to build models and dashboards supporting customer insights.', 'requirements': 'Python, SQL, statistics, teamwork', 'job_type': 'Internship', 'salary_range': '28k-35k'},
        {'title': 'Part-time UI/UX Researcher', 'description': 'Conduct user interviews and test prototypes for a leading product team.', 'requirements': 'UX research, wireframes, communication, part-time hours', 'job_type': 'Part-time', 'salary_range': '45k-60k'},
        {'title': 'Full-time Cloud Security Engineer', 'description': 'Build secure cloud controls and automate compliance across AWS and Azure.', 'requirements': 'cloud security, automation, AWS, Azure', 'job_type': 'Full-time', 'salary_range': '145k-180k'},
        {'title': 'Remote Backend Engineer', 'description': 'Build microservices and APIs for a remote-first engineering team.', 'requirements': 'Python, Django, REST, microservices', 'job_type': 'Remote', 'salary_range': '130k-165k'},
        {'title': 'Hybrid Sales Engineer', 'description': 'Partner with sales to deliver technical demos and solution proposals.', 'requirements': 'customer-facing, technical knowledge, hybrid onsite/offsite', 'job_type': 'Hybrid', 'salary_range': '95k-130k'},
        {'title': 'Contract QA Automation Engineer', 'description': 'Create automated regression suites and test flows for a six-month engagement.', 'requirements': 'Cypress, Selenium, automation, contract', 'job_type': 'Contract', 'salary_range': '90k-115k'},
        {'title': 'Internship: Software Engineering', 'description': 'Build core product features and learn architecture patterns with mentorship.', 'requirements': 'coding, collaboration, learning mindset', 'job_type': 'Internship', 'salary_range': '30k-38k'},
        {'title': 'Part-time Community Manager', 'description': 'Support developer community growth with events, content, and product feedback.', 'requirements': 'community, social media, part-time availability', 'job_type': 'Part-time', 'salary_range': '40k-52k'},
        {'title': 'Full-time Data Platform Engineer', 'description': 'Design data pipelines and maintain the analytics platform for high-volume data.', 'requirements': 'Airflow, SQL, Python, data engineering', 'job_type': 'Full-time', 'salary_range': '140k-175k'}
    ]

    recruiter_users = []
    company_objects = []
    for index, recruiter in enumerate(recruiters):
        user = User(
            full_name=recruiter['full_name'],
            email=recruiter['email'],
            password_hash=demo_password,
            role='recruiter'
        )
        recruiter_users.append(user)
        db.session.add(user)

    admin_user = User(
        full_name='Recroot Admin',
        email='admin@recroot.local',
        password_hash=demo_password,
        role='admin'
    )
    db.session.add(admin_user)
    db.session.flush()

    for idx, company in enumerate(companies):
        company_objects.append(Company(
            user_id=recruiter_users[idx].user_id,
            company_name=company['company_name'],
            industry=company['industry'],
            location=company['location']
        ))
        db.session.add(company_objects[-1])

    candidate_base = [
        {'full_name': 'Alex Martinez', 'email': 'alex.martinez@email.com', 'skills': 'Python, Flask, React, PostgreSQL, AWS, Docker, Kubernetes', 'experience_years': 6, 'education': 'BS Computer Science'},
        {'full_name': 'Rajesh Kumar', 'email': 'rajesh.kumar@email.com', 'skills': 'Java, Spring Boot, Microservices, GCP, Kafka, CI/CD', 'experience_years': 8, 'education': 'BE Information Technology'},
        {'full_name': 'Emma Thompson', 'email': 'emma.thompson@email.com', 'skills': 'TypeScript, Node.js, GraphQL, MongoDB, Redis, Linux', 'experience_years': 5, 'education': 'BS Software Engineering'},
        {'full_name': 'Yuki Tanaka', 'email': 'yuki.tanaka@email.com', 'skills': 'Python, TensorFlow, PyTorch, SQL, Spark, Hadoop', 'experience_years': 7, 'education': 'MS Machine Learning'},
        {'full_name': 'Carlos Silva', 'email': 'carlos.silva@email.com', 'skills': 'Go, Rust, C++, System Design, gRPC', 'experience_years': 9, 'education': 'BS Computer Engineering'},
        {'full_name': 'Nina Patel', 'email': 'nina.patel@email.com', 'skills': 'Python, Django, FastAPI, MySQL, Elasticsearch, Docker', 'experience_years': 4, 'education': 'BS Information Systems'},
        {'full_name': 'Marco Rossi', 'email': 'marco.rossi@email.com', 'skills': 'JavaScript, Vue.js, TypeScript, CSS, UI/UX, Figma', 'experience_years': 5, 'education': 'BFA Digital Design'},
        {'full_name': 'Lucia Gomez', 'email': 'lucia.gomez@email.com', 'skills': 'AWS, Terraform, Ansible, Prometheus, ELK Stack, Jenkins', 'experience_years': 7, 'education': 'BE Cloud Computing'},
        {'full_name': 'Oliver Müller', 'email': 'oliver.muller@email.com', 'skills': 'Python, Cybersecurity, Penetration Testing, SSL/TLS', 'experience_years': 6, 'education': 'MS Cybersecurity'},
        {'full_name': 'Asha Desai', 'email': 'asha.desai@email.com', 'skills': 'React, Next.js, Redux, Tailwind CSS, Webpack, Testing', 'experience_years': 4, 'education': 'BS Web Development'}
    ]

    for candidate in candidate_base:
        user = User(
            full_name=candidate['full_name'],
            email=candidate['email'],
            password_hash=demo_password,
            role='candidate'
        )
        db.session.add(user)
        db.session.flush()
        db.session.add(Candidate(
            user_id=user.user_id,
            skills=candidate['skills'],
            experience_years=candidate['experience_years'],
            education=candidate['education']
        ))

    db.session.flush()

    all_jobs = demo_jobs + [
        {'title': 'Remote Frontend Performance Engineer', 'description': 'Optimize React and TypeScript applications for fast load times and snappy interactions.', 'requirements': 'React, performance, Webpack, browser optimization', 'job_type': 'Remote', 'salary_range': '120k-150k'},
        {'title': 'Hybrid Infrastructure Automation Engineer', 'description': 'Automate hybrid cloud infrastructure and reduce manual operations with IaC.', 'requirements': 'Terraform, Ansible, CI/CD, hybrid-cloud', 'job_type': 'Hybrid', 'salary_range': '130k-165k'},
        {'title': 'Contract Data Visualization Specialist', 'description': 'Build dashboards and interactive reports for an analytics product on a 6-month contract.', 'requirements': 'Tableau, PowerBI, SQL, contract', 'job_type': 'Contract', 'salary_range': '90k-110k'},
        {'title': 'Internship: Technical Support Engineer', 'description': 'Resolve customer issues and learn tech support workflows during a summer internship.', 'requirements': 'communication, problem solving, technical curiosity', 'job_type': 'Internship', 'salary_range': '24k-30k'},
        {'title': 'Part-time Community Growth Lead', 'description': 'Help grow the developer community with events, content, and partnerships.', 'requirements': 'community, events, content creation, part-time', 'job_type': 'Part-time', 'salary_range': '45k-55k'}
    ]

    existing_job_count = Job.query.count()
    existing_types = {job.job_type for job in Job.query.all()}
    required_types = {'Full-time', 'Remote', 'Hybrid', 'Contract', 'Internship', 'Part-time'}

    jobs_to_add = []
    if existing_job_count == 0:
        jobs_to_add = all_jobs
    else:
        missing_types = [t for t in required_types if t not in existing_types]
        jobs_to_add = [job for job in all_jobs if job['job_type'] in missing_types]

        if existing_job_count + len(jobs_to_add) < 50:
            more_jobs = [job for job in all_jobs if job not in jobs_to_add]
            extra_needed = 50 - (existing_job_count + len(jobs_to_add))
            jobs_to_add.extend(more_jobs[:extra_needed])

    if jobs_to_add:
        current_count = existing_job_count
        for idx, template in enumerate(jobs_to_add):
            jobs.append(Job(
                company_id=company_objects[(current_count + idx) % len(company_objects)].company_id,
                title=template['title'],
                description=template['description'],
                requirements=template['requirements'],
                status='open' if (current_count + idx) % 7 != 0 else 'closed',
                anonymous=False,
                deadline=(datetime.utcnow() + timedelta(days=18 + current_count + idx)).date(),
                job_type=template['job_type'],
                salary_range=template.get('salary_range')
            ))
            db.session.add(jobs[-1])

        db.session.commit()
        print('Seeded demo data: %s recruiters, %s candidates, %s companies, %s jobs' % (
            len(recruiter_users), len(candidate_base), len(company_objects), len(jobs)
        ))

    elif existing_job_count == 0:
        print('No demo jobs were seeded due to missing data or configuration.')


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app,
         resources={r"/api/*": {"origins": "*"}},
         supports_credentials=True,
         allow_headers=["Content-Type", "Authorization"],
         expose_headers=["Authorization"])

    db.init_app(app)
    JWTManager(app)

    uploads_folder = app.config.get('UPLOAD_FOLDER')
    if uploads_folder:
        os.makedirs(uploads_folder, exist_ok=True)

    from routes.auth import auth_bp
    from routes.jobs import jobs_bp

    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(jobs_bp, url_prefix='/api')
    app.register_blueprint(apps_bp, url_prefix='/api')
    app.register_blueprint(resumes_bp, url_prefix='/api')

    @app.errorhandler(HTTPException)
    def handle_http_exception(err):
        response = err.get_response()
        response.data = jsonify({'success': False, 'error': err.description}).data
        response.content_type = 'application/json'
        return response

    @app.errorhandler(Exception)
    def handle_unhandled_exception(err):
        app.logger.exception('Unhandled exception')
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

    with app.app_context():
        db.create_all()
        # Ensure uploads folder exists
        try:
            uploads_dir = app.config.get('UPLOAD_FOLDER')
            if uploads_dir:
                os.makedirs(uploads_dir, exist_ok=True)
        except Exception:
            app.logger.exception('Failed to ensure upload folder')

        # Seed demo data only when database appears empty (safe, idempotent)
        try:
            from models import User, Job
            existing_users = User.query.count()
            existing_jobs = Job.query.count()
            if existing_users == 0 and existing_jobs == 0:
                seed_demo_data()
            else:
                app.logger.debug(f'Skipping seed: users={existing_users}, jobs={existing_jobs}')
        except Exception:
            app.logger.exception('Seed check failed; skipping seed')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)

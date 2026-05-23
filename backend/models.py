from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    candidate_profile = relationship('Candidate', back_populates='user', uselist=False)
    companies = relationship('Company', back_populates='user', lazy='dynamic')
    notifications = relationship('Notification', back_populates='user', lazy='dynamic')

class Company(db.Model):
    __tablename__ = 'companies'
    company_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    company_name = db.Column(db.String(150), nullable=False)
    industry = db.Column(db.String(100))
    location = db.Column(db.String(150))
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    user = relationship('User', back_populates='companies')
    jobs = relationship('Job', back_populates='company', lazy='dynamic')

class Job(db.Model):
    __tablename__ = 'jobs'
    job_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.company_id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    requirements = db.Column(db.Text)
    status = db.Column(db.String(20), default='open', nullable=False)
    anonymous = db.Column(db.Boolean, default=False)
    deadline = db.Column(db.Date)
    job_type = db.Column(db.String(20), default='Full-time')
    salary_range = db.Column(db.String(50), nullable=True)
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    company = relationship('Company', back_populates='jobs')
    applications = relationship('Application', back_populates='job', lazy='dynamic')

class Candidate(db.Model):
    __tablename__ = 'candidates'
    candidate_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False, unique=True)
    skills = db.Column(db.Text)
    experience_years = db.Column(db.Integer, default=0)
    education = db.Column(db.String(150))

    user = relationship('User', back_populates='candidate_profile')
    resumes = relationship('Resume', back_populates='candidate', lazy='dynamic')
    applications = relationship('Application', back_populates='candidate', lazy='dynamic')

class Resume(db.Model):
    __tablename__ = 'resumes'
    resume_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey('candidates.candidate_id'), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    extracted_text = db.Column(db.Text)
    uploaded_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    candidate = relationship('Candidate', back_populates='resumes')
    applications = relationship('Application', back_populates='resume', lazy='dynamic')

class Application(db.Model):
    __tablename__ = 'applications'
    application_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    candidate_id = db.Column(db.Integer, db.ForeignKey('candidates.candidate_id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.job_id'), nullable=False)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.resume_id'))
    status = db.Column(db.String(30), default='pending', nullable=False)
    ai_score = db.Column(db.Numeric(5, 2))
    ai_feedback = db.Column(db.Text)
    applied_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)
    __table_args__ = (
        db.UniqueConstraint('candidate_id', 'job_id', name='uq_candidate_job'),
    )

    candidate = relationship('Candidate', back_populates='applications')
    job = relationship('Job', back_populates='applications')
    resume = relationship('Resume', back_populates='applications')
    interview = relationship('Interview', back_populates='application', uselist=False)

class Interview(db.Model):
    __tablename__ = 'interviews'
    interview_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    application_id = db.Column(db.Integer, db.ForeignKey('applications.application_id'), nullable=False)
    scheduled_at = db.Column(db.DateTime)
    ai_questions = db.Column(db.JSON)
    feedback = db.Column(db.Text)

    application = relationship('Application', back_populates='interview')

class Notification(db.Model):
    __tablename__ = 'notifications'
    notification_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)

    user = relationship('User', back_populates='notifications')
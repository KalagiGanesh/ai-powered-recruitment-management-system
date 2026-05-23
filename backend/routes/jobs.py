from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import or_, func
from models import db, User, Job, Company, Resume, Application
from ai_screening import screen_resume
from datetime import datetime, date
import json

jobs_bp = Blueprint('jobs', __name__)


def parse_date(value):
    if not value:
        return None
    if isinstance(value, date):
        return value
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return datetime.strptime(value, '%Y-%m-%d').date()
        except ValueError:
            return None
    return None

# Get jobs with optional search and filters
@jobs_bp.route('/jobs', methods=['GET'])
def get_jobs():
    search = request.args.get('search', '').strip()
    job_type = request.args.get('job_type', '').strip()
    status = request.args.get('status', 'open').strip().lower()
    location = request.args.get('location', '').strip()
    company_name = request.args.get('company', '').strip()

    query = Job.query.join(Company)
    if status and status != 'all':
        query = query.filter(func.lower(Job.status) == status)
    if job_type and job_type.lower() != 'all':
        query = query.filter(func.lower(Job.job_type) == job_type.lower())
    if search:
        term = f'%{search}%'
        query = query.filter(or_(
            Job.title.ilike(term),
            Job.description.ilike(term),
            Job.requirements.ilike(term),
            Company.company_name.ilike(term)
        ))
    if location:
        query = query.filter(Company.location.ilike(f'%{location}%'))
    if company_name:
        query = query.filter(Company.company_name.ilike(f'%{company_name}%'))

    jobs = query.order_by(Job.created_at.desc()).all()
    result = []
    for j in jobs:
        company = j.company
        result.append({
            'job_id': j.job_id,
            'title': j.title,
            'description': j.description,
            'requirements': j.requirements,
            'company': 'Confidential' if j.anonymous else (company.company_name if company else 'Unknown'),
            'company_id': company.company_id if company else None,
            'location': company.location if company else None,
            'deadline': str(j.deadline) if j.deadline else None,
            'created_at': str(j.created_at),
            'job_type': j.job_type,
            'salary_range': j.salary_range,
            'status': j.status,
            'applications_count': Application.query.filter_by(job_id=j.job_id).count()
        })
    return jsonify(result), 200

# Get single job
@jobs_bp.route('/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    j = Job.query.get_or_404(job_id)
    company = j.company
    return jsonify({
        'job_id': j.job_id,
        'title': j.title,
        'description': j.description,
        'requirements': j.requirements,
        'company': company.company_name if company else 'Unknown',
        'company_id': company.company_id if company else None,
        'location': company.location if company else None,
        'status': j.status,
        'deadline': str(j.deadline) if j.deadline else None,
        'created_at': str(j.created_at),
        'job_type': j.job_type,
        'salary_range': j.salary_range,
        'anonymous': j.anonymous
    }), 200

# Create job (recruiter only)
@jobs_bp.route('/jobs', methods=['POST'])
@jwt_required()
def create_job():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role not in {'recruiter', 'admin'}:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    data = request.get_json(silent=True) or {}
    company_id = data.get('company_id')
    if company_id is not None and company_id != '':
        try:
            company_id = int(company_id)
        except (TypeError, ValueError):
            return jsonify({'success': False, 'error': 'Invalid company_id provided.'}), 400

        company = Company.query.get(company_id)
        if not company:
            return jsonify({'success': False, 'error': 'Company not found.'}), 400
        if user.role == 'recruiter' and company.user_id != user_id:
            return jsonify({'success': False, 'error': 'Unauthorized to post jobs for this company.'}), 403
    else:
        company = Company.query.filter_by(user_id=user_id).first()
        if not company:
            return jsonify({'success': False, 'error': 'No company profile found. Create a company first.'}), 400
        company_id = company.company_id

    deadline = parse_date(data.get('deadline'))
    if data.get('deadline') and deadline is None:
        return jsonify({'success': False, 'error': 'Invalid deadline format. Use YYYY-MM-DD.'}), 400

    job = Job(
        company_id=company_id,
        title=data.get('title', '').strip(),
        description=data.get('description', '').strip(),
        requirements=data.get('requirements', '').strip(),
        deadline=deadline,
        job_type=data.get('job_type', 'Full-time'),
        salary_range=data.get('salary_range'),
        anonymous=data.get('anonymous', False)
    )
    if not job.title:
        return jsonify({'success': False, 'error': 'Job title is required.'}), 400

    db.session.add(job)
    db.session.commit()

    return jsonify({'success': True, 'message': 'Job created', 'job_id': job.job_id}), 201

# Update job
@jobs_bp.route('/jobs/<int:job_id>', methods=['PUT'])
@jwt_required()
def update_job(job_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    job = Job.query.get_or_404(job_id)
    if not user or (user.role == 'recruiter' and (not job.company or job.company.user_id != user_id)):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    data = request.get_json(silent=True) or {}
    if 'status' in data:
        job.status = data['status']
    if 'title' in data:
        job.title = data['title']
    if 'description' in data:
        job.description = data['description']
    if 'requirements' in data:
        job.requirements = data['requirements']
    if 'deadline' in data:
        deadline = parse_date(data['deadline'])
        if data['deadline'] and deadline is None:
            return jsonify({'success': False, 'error': 'Invalid deadline format. Use YYYY-MM-DD.'}), 400
        job.deadline = deadline
    if 'job_type' in data:
        job.job_type = data['job_type']
    if 'salary_range' in data:
        job.salary_range = data['salary_range']
    if 'anonymous' in data:
        job.anonymous = data['anonymous']

    db.session.commit()
    return jsonify({'success': True, 'message': 'Job updated'}), 200

# Delete job
@jobs_bp.route('/jobs/<int:job_id>', methods=['DELETE'])
@jwt_required()
def delete_job(job_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    job = Job.query.get_or_404(job_id)
    if not user or (user.role == 'recruiter' and (not job.company or job.company.user_id != user_id)):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    db.session.delete(job)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Job deleted'}), 200

# Get recruiter's own jobs
@jobs_bp.route('/jobs/mine', methods=['GET'])
@jwt_required()
def my_jobs():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role not in {'recruiter', 'admin'}:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    company = Company.query.filter_by(user_id=user_id).first()
    if not company:
        return jsonify([]), 200

    jobs = Job.query.filter_by(company_id=company.company_id).order_by(Job.created_at.desc()).all()
    result = []
    for j in jobs:
        result.append({
            'job_id': j.job_id,
            'title': j.title,
            'description': j.description,
            'requirements': j.requirements,
            'company': company.company_name,
            'status': j.status,
            'job_type': j.job_type,
            'salary_range': j.salary_range,
            'deadline': str(j.deadline) if j.deadline else None,
            'created_at': str(j.created_at),
            'applications_count': Application.query.filter_by(job_id=j.job_id).count()
        })
    return jsonify(result), 200

# Get applicants for a job (recruiter view)
@jobs_bp.route('/jobs/<int:job_id>/applicants', methods=['GET'])
@jwt_required()
def job_applicants(job_id):
    from models import Application, Candidate, User, Interview
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role not in {'recruiter', 'admin'}:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    job = Job.query.get_or_404(job_id)
    if user.role == 'recruiter' and job.company.user_id != user_id:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    apps = Application.query.filter_by(job_id=job_id).order_by(Application.ai_score.desc()).all()
    result = []
    for a in apps:
        candidate = Candidate.query.get(a.candidate_id)
        user_candidate = User.query.get(candidate.user_id) if candidate else None
        interview = Interview.query.filter_by(application_id=a.application_id).first()
        if candidate and not user_candidate:
            current_app.logger.debug(f'Applicant lookup: candidate {candidate.candidate_id} has no user id {candidate.user_id}')
        result.append({
            'application_id': a.application_id,
            'candidate_name': user_candidate.full_name if user_candidate else 'Unknown',
            'candidate_email': user_candidate.email if user_candidate else None,
            'status': a.status,
            'ai_score': float(a.ai_score) if a.ai_score else None,
            'ai_feedback': a.ai_feedback,
            'applied_at': str(a.applied_at),
            'scheduled_at': str(interview.scheduled_at) if interview else None
        })
    return jsonify(result), 200

# Screening endpoint
@jobs_bp.route('/screen', methods=['POST'])
@jwt_required()
def screen_resume_route():
    data = request.get_json()
    resume_id = data.get('resume_id')
    job_id = data.get('job_id')

    resume = Resume.query.get(resume_id)
    job = Job.query.get(job_id)

    if not resume or not job:
        return jsonify({'error': 'Resume or job not found'}), 400

    if not resume.extracted_text:
        return jsonify({'error': 'No text extracted from resume'}), 400

    job_desc = (job.description or '') + "\n" + (job.requirements or "")

    try:
        result = screen_resume(resume.extracted_text, job_desc)
        return jsonify({
            'ai_score': result.get('score'),
            'ai_feedback': json.dumps({
                'strengths': result.get('strengths'),
                'gaps': result.get('gaps'),
                'questions': result.get('questions')
            })
        }), 200
    except Exception as e:
        return jsonify({'error': f'Screening failed: {str(e)}'}), 500

@jobs_bp.route('/companies/mine', methods=['GET'])
@jwt_required()
def my_companies():
    user_id = int(get_jwt_identity())
    companies = Company.query.filter_by(user_id=user_id).all()
    return jsonify([{
        'company_id': c.company_id,
        'company_name': c.company_name,
        'industry': c.industry,
        'location': c.location
    } for c in companies]), 200
import json
import requests
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Application, Candidate, Job, Resume, Company, User, Interview, Notification
from ai_screening import screen_resume


apps_bp = Blueprint('applications', __name__)

# -------------------------------------------------------------------
# ROUTE 1: Candidate applies to a job (WITH AI SCREENING)
# -------------------------------------------------------------------
@apps_bp.route('/applications', methods=['POST'])
@jwt_required()
def apply():
    user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}

    if 'job_id' not in data:
        return jsonify({'success': False, 'error': 'job_id is required'}), 400

    candidate = Candidate.query.filter_by(user_id=user_id).first()
    if not candidate:
        return jsonify({'success': False, 'error': 'Candidate profile not found'}), 400

    if data.get('resume_id'):
        resume = Resume.query.get(data['resume_id'])
        if not resume or resume.candidate_id != candidate.candidate_id:
            return jsonify({'success': False, 'error': 'Invalid resume selected'}), 400

    existing = Application.query.filter_by(
        candidate_id=candidate.candidate_id,
        job_id=data['job_id']
    ).first()
    if existing:
        return jsonify({'success': False, 'error': 'You already applied to this job'}), 409

    # Step 3: Get resume text (if candidate uploaded a resume)
    resume_id = data.get('resume_id')
    resume_text = ""
    if resume_id:
        resume = Resume.query.get(resume_id)
        if resume and resume.extracted_text:
            resume_text = resume.extracted_text

    # Step 4: Validate the job and build screening context
    job = Job.query.get(data['job_id'])
    if not job:
        return jsonify({'error': 'Job not found'}), 400
    if job.status.lower() != 'open':
        return jsonify({'error': 'Cannot apply to a closed job'}), 400

    job_desc = (job.description or '') + "\n" + (job.requirements or "")

    # Step 5: AI SCREENING — the core AI feature
    ai_score = None
    ai_feedback = None
    application_status = 'applied'

    if resume_text and job_desc:
        application_status = 'screening'
        try:
            result = screen_resume(resume_text, job_desc)
            ai_score = result.get('score')
            ai_feedback = json.dumps({
                'strengths': result.get('strengths'),
                'gaps': result.get('gaps'),
                'questions': result.get('questions')
            })
        except Exception as e:
            print(f"AI screening failed: {e}")

    # Step 6: Create the application record
    application = Application(
        candidate_id=candidate.candidate_id,
        job_id=data['job_id'],
        resume_id=resume_id,
        status=application_status,
        ai_score=ai_score,
        ai_feedback=ai_feedback
    )
    try:
        db.session.add(application)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'Application creation failed: {str(exc)}'}), 500

    return jsonify({
        'success': True,
        'message': 'Application submitted with AI screening',
        'application_id': application.application_id,
        'ai_score': ai_score
    }), 201


# -------------------------------------------------------------------
# ROUTE 2: Candidate views their own applications
# -------------------------------------------------------------------
@apps_bp.route('/applications/mine', methods=['GET'])
@jwt_required()
def my_applications():
    user_id = int(get_jwt_identity())
    candidate = Candidate.query.filter_by(user_id=user_id).first()
    if not candidate:
        return jsonify({'error': 'Candidate profile not found'}), 400

    apps = Application.query.filter_by(candidate_id=candidate.candidate_id).all()
    result = []
    for a in apps:
        job = Job.query.get(a.job_id)
        company = Company.query.get(job.company_id) if job else None
        interview = Interview.query.filter_by(application_id=a.application_id).first()
        result.append({
            'application_id': a.application_id,
            'job_id': a.job_id,
            'job_title': job.title if job else 'Unknown',
            'company': company.company_name if company else None,
            'status': a.status,
            'ai_score': float(a.ai_score) if a.ai_score else None,
            'ai_feedback': a.ai_feedback,
            'applied_at': str(a.applied_at),
            'scheduled_at': str(interview.scheduled_at) if interview else None
        })
    return jsonify(result), 200


# -------------------------------------------------------------------
# ROUTE 3: Recruiter sees all applications for a job (ranked by AI score)
# -------------------------------------------------------------------
@apps_bp.route('/jobs/<int:job_id>/applications', methods=['GET'])
@jwt_required()
def job_applications(job_id):
    # ORDER BY ai_score DESC = best candidates first
    apps = Application.query.filter_by(job_id=job_id)\
        .order_by(Application.ai_score.desc()).all()

    result = []
    for a in apps:
        candidate = Candidate.query.get(a.candidate_id)
        user = candidate.user if candidate else None
        job = Job.query.get(a.job_id)
        interview = Interview.query.filter_by(application_id=a.application_id).first()
        result.append({
            'application_id': a.application_id,
            'candidate_id': a.candidate_id,
            'candidate_name': user.full_name if user else 'Unknown',
            'candidate_email': user.email if user else None,
            'job_title': job.title if job else 'Unknown',
            'status': a.status,
            'ai_score': float(a.ai_score) if a.ai_score else None,
            'ai_feedback': a.ai_feedback,
            'applied_at': str(a.applied_at),
            'scheduled_at': str(interview.scheduled_at) if interview else None
        })
    return jsonify(result), 200

# -------------------------------------------------------------------
@apps_bp.route('/applications/<int:app_id>', methods=['PUT'])
@jwt_required()
def update_status(app_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role not in {'recruiter', 'admin'}:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    application = Application.query.get_or_404(app_id)
    job = Job.query.get(application.job_id)
    if user.role == 'recruiter' and job and job.company and job.company.user_id != user_id:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    data = request.get_json(silent=True) or {}
    new_status = data.get('status')
    if new_status:
        status_map = {
            'pending': 'applied',
            'hired': 'selected',
            'interview': 'interview_scheduled'
        }
        normalized = status_map.get(new_status, new_status).strip().lower()
        allowed = {'applied', 'screening', 'shortlisted', 'interview_scheduled', 'selected', 'rejected'}
        if normalized not in allowed:
            return jsonify({'success': False, 'error': 'Invalid status'}), 400
        application.status = normalized

    if 'ai_score' in data:
        application.ai_score = data['ai_score']
    if 'ai_feedback' in data:
        application.ai_feedback = data['ai_feedback']
    reason = data.get('reason')
    db.session.commit()

    try:
        candidate = Candidate.query.get(application.candidate_id)
        if candidate:
            candidate_user = User.query.get(candidate.user_id)
            if candidate_user:
                job_title = job.title if job else 'your job'
                message = f'Your application for {job_title} was updated to {application.status.replace("_", " ")}. '
                if application.status == 'rejected':
                    message = f'Your application for {job_title} was rejected.'
                    if reason:
                        message += f' Reason: {reason}'
                elif application.status == 'interview_scheduled':
                    message = f'Your application for {job_title} has been moved to Interview Scheduled.'
                elif application.status == 'selected':
                    message = f'Congratulations! Your application for {job_title} was selected.'

                notification = Notification(user_id=candidate_user.user_id, message=message)
                db.session.add(notification)
                db.session.commit()

                try:
                    requests.post('http://localhost:5678/webhook/status-change', json={
                        'application_id': app_id,
                        'candidate_name': candidate_user.full_name,
                        'candidate_email': candidate_user.email,
                        'job_id': application.job_id,
                        'new_status': application.status
                    }, timeout=5)
                except Exception as e:
                    print(f"n8n webhook failed: {e}")
    except Exception as exc:
        print(f'Notification send failed: {exc}')

    return jsonify({'success': True, 'message': 'Application updated'}), 200


# Schedule interview
@apps_bp.route('/applications/<int:app_id>/schedule', methods=['POST'])
@jwt_required()
def schedule_interview(app_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role not in {'recruiter', 'admin'}:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    data = request.get_json(silent=True) or {}
    scheduled_at = data.get('scheduled_at')
    if not scheduled_at:
        return jsonify({'success': False, 'error': 'scheduled_at is required'}), 400

    application = Application.query.get_or_404(app_id)
    job = Job.query.get(application.job_id)
    if user.role == 'recruiter' and job and job.company and job.company.user_id != user_id:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 403

    interview = Interview.query.filter_by(application_id=app_id).first()
    if interview:
        interview.scheduled_at = scheduled_at
        interview.ai_questions = data.get('ai_questions')
    else:
        interview = Interview(
            application_id=app_id,
            scheduled_at=scheduled_at,
            ai_questions=data.get('ai_questions')
        )
        db.session.add(interview)

    application.status = 'interview_scheduled'
    db.session.commit()

    try:
        candidate = Candidate.query.get(application.candidate_id)
        if candidate:
            candidate_user = User.query.get(candidate.user_id)
            if candidate_user:
                notification_text = f'Your interview for {job.title if job else "the role"} is scheduled for {scheduled_at}.'
                db.session.add(Notification(user_id=candidate_user.user_id, message=notification_text))
                db.session.commit()
                try:
                    requests.post('http://localhost:5678/webhook/interview-scheduled', json={
                        'application_id': app_id,
                        'candidate_name': candidate_user.full_name,
                        'candidate_email': candidate_user.email,
                        'job_id': application.job_id,
                        'scheduled_at': scheduled_at
                    }, timeout=5)
                except Exception as e:
                    print(f"n8n webhook failed: {e}")
    except Exception as exc:
        print(f'Interview notification failed: {exc}')

    return jsonify({'success': True, 'message': 'Interview scheduled'}), 200
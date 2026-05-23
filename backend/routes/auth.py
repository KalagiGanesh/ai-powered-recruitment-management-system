from flask import Blueprint, request, jsonify
from models import db, User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

auth_bp = Blueprint('auth', __name__)

VALID_ROLES = {'candidate', 'recruiter', 'admin'}


def json_error(message, status_code=400):
    return jsonify({'success': False, 'error': message}), status_code


def validate_payload(data, required_fields):
    if not data or not isinstance(data, dict):
        return 'Invalid JSON payload'
    for field in required_fields:
        if not data.get(field):
            return f"Missing required field: {field}"
    return None


@auth_bp.route('/register', methods=['POST'])
@auth_bp.route('/signup', methods=['POST'])
def register():
    data = request.get_json(silent=True) or {}
    validation_error = validate_payload(data, ['full_name', 'email', 'password'])
    if validation_error:
        return json_error(validation_error, 400)

    email = data['email'].strip().lower()
    full_name = data['full_name'].strip()
    password = data['password']
    role = data.get('role', 'candidate').strip().lower()
    if role not in VALID_ROLES:
        role = 'candidate'

    if User.query.filter_by(email=email).first():
        return json_error('Email already exists', 400)

    try:
        user = User(
            full_name=full_name,
            email=email,
            password_hash=generate_password_hash(password),
            role=role
        )
        db.session.add(user)
        db.session.commit()

        if role == 'candidate':
            from models import Candidate
            new_candidate = Candidate(user_id=user.user_id)
            db.session.add(new_candidate)
            db.session.commit()

        if role == 'recruiter':
            from models import Company
            company_name = data.get('company_name') or f"{full_name}'s Company"
            new_company = Company(
                user_id=user.user_id,
                company_name=company_name
            )
            db.session.add(new_company)
            db.session.commit()

        return jsonify({'success': True, 'message': 'User registered successfully'}), 201

    except Exception as err:
        db.session.rollback()
        return json_error(f'Registration failed: {str(err)}', 500)


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    validation_error = validate_payload(data, ['email', 'password'])
    if validation_error:
        return json_error(validation_error, 400)

    email = data['email'].strip().lower()
    password = data['password']
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return json_error('Invalid email or password', 401)

    token = create_access_token(identity=str(user.user_id))
    return jsonify({
        'success': True,
        'token': token,
        'user': {
            'id': user.user_id,
            'name': user.full_name,
            'role': user.role
        }
    }), 200


@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return json_error('User not found', 404)
    return jsonify({
        'success': True,
        'user': {
            'id': user.user_id,
            'name': user.full_name,
            'email': user.email,
            'role': user.role
        }
    }), 200


def require_admin():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user or user.role != 'admin':
        return None
    return user


@auth_bp.route('/admin/stats', methods=['GET'])
@jwt_required()
def admin_stats():
    if not require_admin():
        return json_error('Unauthorized', 403)

    from models import Job, Application
    total_users = User.query.count()
    total_jobs = Job.query.count()
    total_apps = Application.query.count()
    avg_score = db.session.query(db.func.avg(Application.ai_score)).scalar()

    return jsonify({
        'success': True,
        'totalUsers': total_users,
        'totalJobs': total_jobs,
        'totalApplications': total_apps,
        'avgAiScore': float(avg_score) if avg_score else 0
    }), 200


@auth_bp.route('/admin/users', methods=['GET'])
@jwt_required()
def admin_users():
    if not require_admin():
        return json_error('Unauthorized', 403)

    users = User.query.order_by(User.created_at.desc()).all()
    return jsonify([{
        'user_id': u.user_id,
        'full_name': u.full_name,
        'email': u.email,
        'role': u.role
    } for u in users]), 200


@auth_bp.route('/admin/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user_role(user_id):
    if not require_admin():
        return json_error('Unauthorized', 403)

    user = User.query.get_or_404(user_id)
    data = request.get_json(silent=True) or {}
    new_role = data.get('role', '').strip().lower()
    if new_role not in VALID_ROLES:
        return json_error('Invalid role', 400)

    user.role = new_role
    db.session.commit()
    return jsonify({'success': True, 'message': 'Role updated'}), 200


@auth_bp.route('/admin/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    if not require_admin():
        return json_error('Unauthorized', 403)

    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({'success': True, 'message': 'User deleted'}), 200


@auth_bp.route('/notifications', methods=['GET'])
@jwt_required()
def get_notifications():
    from models import Notification
    user_id = get_jwt_identity()
    notifs = Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).all()
    return jsonify([{
        'notification_id': n.notification_id,
        'message': n.message,
        'is_read': n.is_read,
        'created_at': str(n.created_at)
    } for n in notifs]), 200


@auth_bp.route('/admin/companies', methods=['GET'])
@jwt_required()
def admin_companies():
    if not require_admin():
        return json_error('Unauthorized', 403)

    from models import Company
    companies = Company.query.order_by(Company.created_at.desc()).all()
    return jsonify([{
        'company_id': c.company_id,
        'company_name': c.company_name,
        'industry': c.industry,
        'location': c.location,
        'user_id': c.user_id
    } for c in companies]), 200


@auth_bp.route('/admin/companies', methods=['POST'])
@jwt_required()
def create_company():
    if not require_admin():
        return json_error('Unauthorized', 403)

    from models import Company
    data = request.get_json(silent=True) or {}
    if not data.get('company_name'):
        return json_error('Company name is required', 400)

    company = Company(
        company_name=data['company_name'].strip(),
        industry=data.get('industry', '').strip(),
        location=data.get('location', '').strip(),
        user_id=data.get('user_id')
    )
    db.session.add(company)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Company created', 'company_id': company.company_id}), 201


@auth_bp.route('/admin/companies/<int:company_id>', methods=['DELETE'])
@jwt_required()
def delete_company(company_id):
    if not require_admin():
        return json_error('Unauthorized', 403)

    from models import Company, Job
    company = Company.query.get_or_404(company_id)
    job_count = Job.query.filter_by(company_id=company_id).count()
    if job_count > 0:
        return json_error(f'Cannot delete: {job_count} job(s) linked to this company. Delete jobs first.', 400)

    db.session.delete(company)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Company deleted'}), 200

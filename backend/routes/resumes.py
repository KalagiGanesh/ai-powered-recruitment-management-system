import fitz  # PyMuPDF
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Resume, Candidate
from werkzeug.utils import secure_filename
import os
import time

resumes_bp = Blueprint('resumes', __name__)

ALLOWED_EXTENSIONS = {'.pdf'}

def allowed_file(filename):
    return os.path.splitext(filename)[1].lower() in ALLOWED_EXTENSIONS


@resumes_bp.route('/resumes/upload', methods=['POST'])
@jwt_required()
def upload_resume():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400

        file = request.files['file']
        if not file or file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        filename = secure_filename(file.filename)
        if not allowed_file(filename):
            return jsonify({'error': 'Invalid file type; only PDF allowed'}), 400

        user_id = int(get_jwt_identity())
        candidate = Candidate.query.filter_by(user_id=user_id).first()
        if not candidate:
            return jsonify({'error': 'Candidate profile not found'}), 404

        uploads_dir = current_app.config.get('UPLOAD_FOLDER')
        if not uploads_dir:
            uploads_dir = os.path.join(os.path.dirname(__file__), '..', 'uploads')
        os.makedirs(uploads_dir, exist_ok=True)

        timestamp = int(time.time())
        saved_name = f"{user_id}_{timestamp}_{filename}"
        saved_path = os.path.join(uploads_dir, saved_name)

        file.stream.seek(0)
        file.save(saved_path)

        extracted_text = ''
        try:
            doc = fitz.open(saved_path)
            for page in doc:
                extracted_text += page.get_text()
        except Exception:
            current_app.logger.exception('Failed to extract PDF text from resume')

        new_resume = Resume(
            candidate_id=candidate.candidate_id,
            file_path=os.path.relpath(saved_path, os.path.dirname(__file__)),
            extracted_text=extracted_text
        )
        db.session.add(new_resume)
        db.session.commit()

        message = 'Resume uploaded successfully.'
        if not extracted_text:
            message = 'Resume uploaded successfully. Text extraction returned no text.'

        return jsonify({'message': message, 'resume_id': new_resume.resume_id}), 201

    except Exception as e:
        current_app.logger.exception('Unhandled error in resume upload')
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

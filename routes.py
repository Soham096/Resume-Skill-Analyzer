import os
import uuid
from flask import render_template, request, redirect, url_for, flash, jsonify, send_file
from werkzeug.utils import secure_filename
from app import app, db
from models import Resume, JobRole
from resume_analyzer import ResumeAnalyzer
import json

# Initialize the resume analyzer
analyzer = ResumeAnalyzer()

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    recent_resumes = Resume.query.order_by(Resume.upload_date.desc()).limit(5).all()
    return render_template('index.html', recent_resumes=recent_resumes)

@app.route('/upload', methods=['GET', 'POST'])
def upload_resume():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if file and file.filename and allowed_file(file.filename):
            try:
                # Generate unique filename
                original_filename = secure_filename(file.filename)
                file_extension = original_filename.rsplit('.', 1)[1].lower()
                unique_filename = f"{uuid.uuid4()}.{file_extension}"
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                
                # Save file
                file.save(file_path)
                
                # Create database entry
                resume = Resume(
                    filename=unique_filename,
                    original_filename=original_filename,
                    file_path=file_path,
                    file_type=file_extension
                )
                
                db.session.add(resume)
                db.session.commit()
                
                # Analyze the resume
                try:
                    analyzer.analyze_resume(resume)
                    db.session.commit()
                    flash('Resume uploaded and analyzed successfully!', 'success')
                    return redirect(url_for('view_analysis', resume_id=resume.id))
                except Exception as e:
                    app.logger.error(f"Analysis error: {str(e)}")
                    flash(f'Resume uploaded but analysis failed: {str(e)}', 'warning')
                    return redirect(url_for('view_analysis', resume_id=resume.id))
                    
            except Exception as e:
                app.logger.error(f"Upload error: {str(e)}")
                flash(f'Error uploading file: {str(e)}', 'error')
                return redirect(request.url)
        else:
            flash('Invalid file type. Please upload PDF or DOCX files only.', 'error')
            return redirect(request.url)
    
    return render_template('upload.html')

@app.route('/analysis/<int:resume_id>')
def view_analysis(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    
    # Get job roles for comparison
    job_roles = JobRole.query.all()
    
    return render_template('analysis.html', resume=resume, job_roles=job_roles)

@app.route('/dashboard')
def dashboard():
    resumes = Resume.query.order_by(Resume.upload_date.desc()).all()
    
    # Calculate statistics
    total_resumes = len(resumes)
    avg_score = sum(r.overall_score for r in resumes) / total_resumes if total_resumes > 0 else 0
    
    return render_template('dashboard.html', 
                         resumes=resumes, 
                         total_resumes=total_resumes,
                         avg_score=avg_score)

@app.route('/builder')
def resume_builder():
    return render_template('builder.html')

@app.route('/api/analyze_with_job/<int:resume_id>')
def analyze_with_job(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    job_role_id = request.args.get('job_role_id', type=int)
    
    if job_role_id:
        job_role = JobRole.query.get_or_404(job_role_id)
        analysis = analyzer.compare_with_job_role(resume, job_role)
        return jsonify(analysis)
    
    return jsonify({'error': 'No job role specified'})

@app.route('/api/chart_data/<int:resume_id>')
def get_chart_data(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    
    data = {
        'scores': {
            'ATS Compatibility': resume.ats_score,
            'Keyword Match': resume.keyword_score,
            'Format Quality': resume.format_score,
            'Readability': resume.readability_score
        },
        'overall': resume.overall_score
    }
    
    return jsonify(data)

@app.route('/delete/<int:resume_id>', methods=['POST'])
def delete_resume(resume_id):
    resume = Resume.query.get_or_404(resume_id)
    
    try:
        # Delete file from filesystem
        if os.path.exists(resume.file_path):
            os.remove(resume.file_path)
        
        # Delete from database
        db.session.delete(resume)
        db.session.commit()
        
        flash('Resume deleted successfully!', 'success')
    except Exception as e:
        app.logger.error(f"Delete error: {str(e)}")
        flash(f'Error deleting resume: {str(e)}', 'error')
    
    return redirect(url_for('dashboard'))

# Initialize job roles data
def init_job_roles():
    if JobRole.query.count() == 0:
        from keyword_db import JOB_ROLES_DATA
        
        for role_data in JOB_ROLES_DATA:
            job_role = JobRole(**role_data)
            db.session.add(job_role)
        
        db.session.commit()

# Call initialization after app context is created
with app.app_context():
    init_job_roles()

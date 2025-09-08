from datetime import datetime
from app import db
from sqlalchemy import func

class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.String(10), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Parsed content
    raw_text = db.Column(db.Text)
    parsed_data = db.Column(db.JSON)
    
    # Analysis results
    ats_score = db.Column(db.Float, default=0.0)
    keyword_score = db.Column(db.Float, default=0.0)
    format_score = db.Column(db.Float, default=0.0)
    readability_score = db.Column(db.Float, default=0.0)
    overall_score = db.Column(db.Float, default=0.0)
    
    # Analysis details
    identified_keywords = db.Column(db.JSON)
    missing_keywords = db.Column(db.JSON)
    identified_skills = db.Column(db.JSON)
    suggestions = db.Column(db.JSON)
    
    def __repr__(self):
        return f'<Resume {self.original_filename}>'

class JobRole(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    keywords = db.Column(db.JSON, nullable=False)
    required_skills = db.Column(db.JSON, nullable=False)
    
    def __repr__(self):
        return f'<JobRole {self.name}>'

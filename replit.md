# Resume Analyzer

## Overview

This is a Flask-based web application that provides AI-powered resume analysis and optimization. The system analyzes uploaded resumes (PDF/DOCX) using natural language processing to evaluate ATS compatibility, keyword optimization, formatting quality, and readability. Users can upload resumes, receive detailed scoring with actionable recommendations, and track their analysis history through a comprehensive dashboard.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **Dark Theme**: Uses Replit's bootstrap-agent-dark-theme for consistent styling
- **JavaScript Framework**: Vanilla JavaScript with Bootstrap components for interactivity
- **File Upload**: Drag-and-drop interface with real-time validation for PDF/DOCX files
- **Data Visualization**: Chart.js for displaying analysis scores and progress metrics

### Backend Architecture
- **Web Framework**: Flask with modular route organization
- **File Processing**: PyPDF2 for PDF extraction, python-docx for DOCX processing
- **NLP Engine**: spaCy with English language model for text analysis and entity extraction
- **Analysis Engine**: Custom ResumeAnalyzer class that evaluates multiple scoring dimensions
- **Session Management**: Flask sessions with configurable secret key
- **Error Handling**: Comprehensive logging and graceful error recovery

### Data Storage
- **Primary Database**: SQLAlchemy ORM with SQLite default (PostgreSQL compatible)
- **Resume Model**: Stores file metadata, parsed content, and analysis results
- **JobRole Model**: Manages job categories and associated keywords/skills
- **File Storage**: Local filesystem with UUID-based naming for uploaded files
- **JSON Fields**: Used for storing complex data like keywords, skills, and suggestions

### Analysis System
- **Multi-dimensional Scoring**: ATS compatibility, keyword matching, format quality, and readability
- **Keyword Database**: Categorized skill sets (programming, web tech, databases, cloud/DevOps)
- **Text Processing**: Extractors for contact info, skills, experience, and education sections
- **Readability Analysis**: Uses textstat library for linguistic complexity assessment
- **Recommendation Engine**: Generates actionable suggestions based on analysis results

## External Dependencies

### Core Framework Dependencies
- **Flask**: Web application framework with SQLAlchemy integration
- **Werkzeug**: WSGI utilities and secure filename handling
- **Jinja2**: Template rendering engine (included with Flask)

### Document Processing
- **PyPDF2**: PDF text extraction and parsing
- **python-docx**: Microsoft Word document processing
- **spaCy**: Advanced NLP library with English language model

### Analysis and Utilities
- **textstat**: Text readability and complexity analysis
- **uuid**: Unique identifier generation for file naming
- **collections.Counter**: Frequency analysis for keyword matching

### Frontend Libraries (CDN)
- **Bootstrap 5**: Responsive UI framework with dark theme
- **Font Awesome 6**: Icon library for consistent visual elements
- **Chart.js**: Data visualization for analysis results

### Development and Deployment
- **ProxyFix**: Werkzeug middleware for proper header handling in production
- **Python logging**: Built-in logging system for debugging and monitoring
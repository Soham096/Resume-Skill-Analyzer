import os
import re
import spacy
import PyPDF2
import docx
import textstat
from collections import Counter
from keyword_db import COMMON_KEYWORDS, SKILL_KEYWORDS, ATS_KEYWORDS
import logging

class ResumeAnalyzer:
    def __init__(self):
        """Initialize the resume analyzer with NLP models and keyword databases."""
        try:
            # Load spaCy English model
            self.nlp = spacy.load("en_core_web_sm")
        except IOError:
            logging.error("spaCy English model not found. Please install: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        self.common_keywords = COMMON_KEYWORDS
        self.skill_keywords = SKILL_KEYWORDS
        self.ats_keywords = ATS_KEYWORDS
    
    def extract_text_from_pdf(self, file_path):
        """Extract text from PDF file."""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
        except Exception as e:
            logging.error(f"Error extracting text from PDF: {str(e)}")
            return ""
    
    def extract_text_from_docx(self, file_path):
        """Extract text from DOCX file."""
        try:
            doc = docx.Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            logging.error(f"Error extracting text from DOCX: {str(e)}")
            return ""
    
    def extract_text(self, resume):
        """Extract text from resume file based on file type."""
        if resume.file_type.lower() == 'pdf':
            return self.extract_text_from_pdf(resume.file_path)
        elif resume.file_type.lower() == 'docx':
            return self.extract_text_from_docx(resume.file_path)
        else:
            return ""
    
    def parse_resume_data(self, text):
        """Parse resume data using NLP to extract structured information."""
        if not self.nlp or not text:
            return {}
        
        doc = self.nlp(text)
        
        # Extract entities
        entities = {
            "PERSON": [],
            "ORG": [],
            "GPE": [],
            "DATE": [],
            "EMAIL": [],
            "PHONE": []
        }
        
        for ent in doc.ents:
            if ent.label_ in entities:
                entities[ent.label_].append(ent.text.strip())
        
        # Extract email addresses using regex
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        entities["EMAIL"].extend(emails)
        
        # Extract phone numbers using regex
        phone_pattern = r'\b(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})\b'
        phones = re.findall(phone_pattern, text)
        entities["PHONE"].extend(['-'.join(phone) for phone in phones])
        
        # Extract sections
        sections = self.extract_sections(text)
        
        return {
            "entities": entities,
            "sections": sections,
            "word_count": len(text.split()),
            "sentence_count": len([sent for sent in doc.sents])
        }
    
    def extract_sections(self, text):
        """Extract common resume sections."""
        sections = {}
        
        # Common section headers
        section_patterns = {
            "experience": r"(?i)(work experience|experience|employment history|professional experience)",
            "education": r"(?i)(education|academic background|qualifications)",
            "skills": r"(?i)(skills|technical skills|core competencies|abilities)",
            "summary": r"(?i)(summary|profile|objective|about)",
            "projects": r"(?i)(projects|portfolio|work samples)",
            "certifications": r"(?i)(certifications?|certificates?|licenses?)"
        }
        
        for section_name, pattern in section_patterns.items():
            matches = re.search(pattern, text)
            if matches:
                sections[section_name] = True
            else:
                sections[section_name] = False
        
        return sections
    
    def analyze_keywords(self, text, target_keywords=None):
        """Analyze keywords in the resume text."""
        if not text:
            return {"identified": [], "missing": [], "score": 0}
        
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        
        # Use target keywords if provided, otherwise use common keywords
        keywords_to_check = target_keywords or self.common_keywords
        
        identified = []
        missing = []
        
        for keyword in keywords_to_check:
            keyword_lower = keyword.lower()
            if keyword_lower in text_lower:
                identified.append(keyword)
            else:
                missing.append(keyword)
        
        # Calculate keyword score
        total_keywords = len(keywords_to_check)
        identified_count = len(identified)
        score = (identified_count / total_keywords) * 100 if total_keywords > 0 else 0
        
        return {
            "identified": identified,
            "missing": missing[:10],  # Limit to top 10 missing
            "score": score
        }
    
    def analyze_skills(self, text):
        """Identify skills mentioned in the resume."""
        if not text:
            return {"identified": [], "categories": {}}
        
        text_lower = text.lower()
        identified_skills = []
        skill_categories = {}
        
        for category, skills in self.skill_keywords.items():
            category_skills = []
            for skill in skills:
                if skill.lower() in text_lower:
                    identified_skills.append(skill)
                    category_skills.append(skill)
            
            if category_skills:
                skill_categories[category] = category_skills
        
        return {
            "identified": list(set(identified_skills)),
            "categories": skill_categories
        }
    
    def calculate_ats_score(self, text, parsed_data):
        """Calculate ATS compatibility score based on various factors."""
        if not text or not parsed_data:
            return 0
        
        score = 0
        max_score = 100
        
        # Check for standard sections (30 points)
        sections = parsed_data.get("sections", {})
        section_score = sum(1 for has_section in sections.values() if has_section)
        section_max = len(sections)
        if section_max > 0:
            score += (section_score / section_max) * 30
        
        # Check for contact information (20 points)
        entities = parsed_data.get("entities", {})
        contact_score = 0
        if entities.get("EMAIL"):
            contact_score += 10
        if entities.get("PHONE"):
            contact_score += 10
        score += contact_score
        
        # Check for ATS-friendly keywords (25 points)
        ats_keyword_count = 0
        text_lower = text.lower()
        for keyword in self.ats_keywords:
            if keyword.lower() in text_lower:
                ats_keyword_count += 1
        
        if self.ats_keywords:
            ats_score = min((ats_keyword_count / len(self.ats_keywords)) * 25, 25)
            score += ats_score
        
        # Check formatting indicators (15 points)
        format_score = 0
        if len(text.split('\n')) > 5:  # Multiple lines indicate structure
            format_score += 5
        if re.search(r'\b\d{4}\b', text):  # Contains years
            format_score += 5
        if re.search(r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)', text, re.I):
            format_score += 5
        score += format_score
        
        # Length appropriateness (10 points)
        word_count = parsed_data.get("word_count", 0)
        if 300 <= word_count <= 800:  # Optimal length
            score += 10
        elif 200 <= word_count < 300 or 800 < word_count <= 1200:
            score += 5
        
        return min(score, max_score)
    
    def calculate_readability_score(self, text):
        """Calculate readability score using textstat library."""
        if not text:
            return 0
        
        try:
            # Get Flesch Reading Ease score (0-100, higher is better)
            flesch_score = textstat.flesch_reading_ease(text)
            
            # Convert to our scale (0-100)
            if flesch_score >= 70:
                return 100
            elif flesch_score >= 60:
                return 80
            elif flesch_score >= 50:
                return 60
            elif flesch_score >= 30:
                return 40
            else:
                return 20
        except:
            return 50  # Default score if calculation fails
    
    def generate_suggestions(self, resume_data, keyword_analysis, skill_analysis):
        """Generate improvement suggestions based on analysis."""
        suggestions = []
        
        # Keyword suggestions
        if keyword_analysis["score"] < 50:
            suggestions.append({
                "type": "keywords",
                "priority": "high",
                "message": "Your resume has a low keyword match. Consider adding more relevant industry keywords.",
                "details": f"Missing keywords: {', '.join(keyword_analysis['missing'][:5])}"
            })
        
        # Skills suggestions
        if len(skill_analysis["identified"]) < 5:
            suggestions.append({
                "type": "skills",
                "priority": "medium",
                "message": "Consider adding more technical skills to improve your profile.",
                "details": "Include both hard and soft skills relevant to your target role."
            })
        
        # Sections suggestions
        sections = resume_data.get("sections", {})
        missing_sections = [section for section, exists in sections.items() if not exists]
        if len(missing_sections) > 2:
            suggestions.append({
                "type": "structure",
                "priority": "medium",
                "message": "Your resume is missing some standard sections.",
                "details": f"Consider adding: {', '.join(missing_sections[:3])}"
            })
        
        # Contact information
        entities = resume_data.get("entities", {})
        if not entities.get("EMAIL") or not entities.get("PHONE"):
            suggestions.append({
                "type": "contact",
                "priority": "high",
                "message": "Ensure your resume includes complete contact information.",
                "details": "Add your email address and phone number prominently at the top."
            })
        
        # Length suggestions
        word_count = resume_data.get("word_count", 0)
        if word_count < 200:
            suggestions.append({
                "type": "content",
                "priority": "high",
                "message": "Your resume appears to be too short.",
                "details": "Consider adding more details about your experience and achievements."
            })
        elif word_count > 1200:
            suggestions.append({
                "type": "content",
                "priority": "medium",
                "message": "Your resume might be too long.",
                "details": "Consider condensing content to 1-2 pages for better readability."
            })
        
        return suggestions
    
    def analyze_resume(self, resume):
        """Main method to analyze a resume and update the database record."""
        try:
            # Extract text from file
            text = self.extract_text(resume)
            if not text:
                raise Exception("Could not extract text from resume file")
            
            resume.raw_text = text
            
            # Parse resume data
            parsed_data = self.parse_resume_data(text)
            resume.parsed_data = parsed_data
            
            # Analyze keywords
            keyword_analysis = self.analyze_keywords(text)
            resume.identified_keywords = keyword_analysis["identified"]
            resume.missing_keywords = keyword_analysis["missing"]
            resume.keyword_score = keyword_analysis["score"]
            
            # Analyze skills
            skill_analysis = self.analyze_skills(text)
            resume.identified_skills = skill_analysis["identified"]
            
            # Calculate scores
            resume.ats_score = self.calculate_ats_score(text, parsed_data)
            resume.format_score = min(resume.ats_score * 1.2, 100)  # Derived from ATS score
            resume.readability_score = self.calculate_readability_score(text)
            
            # Calculate overall score (weighted average)
            weights = {
                'ats': 0.3,
                'keyword': 0.3,
                'format': 0.2,
                'readability': 0.2
            }
            
            resume.overall_score = (
                resume.ats_score * weights['ats'] +
                resume.keyword_score * weights['keyword'] +
                resume.format_score * weights['format'] +
                resume.readability_score * weights['readability']
            )
            
            # Generate suggestions
            suggestions = self.generate_suggestions(parsed_data, keyword_analysis, skill_analysis)
            resume.suggestions = suggestions
            
            logging.info(f"Successfully analyzed resume: {resume.original_filename}")
            
        except Exception as e:
            logging.error(f"Error analyzing resume {resume.original_filename}: {str(e)}")
            raise e
    
    def compare_with_job_role(self, resume, job_role):
        """Compare resume with specific job role requirements."""
        if not resume.raw_text:
            return {"error": "Resume text not available"}
        
        # Analyze keywords against job role keywords
        job_keyword_analysis = self.analyze_keywords(resume.raw_text, job_role.keywords)
        
        # Check for required skills
        text_lower = resume.raw_text.lower()
        matched_skills = []
        missing_skills = []
        
        for skill in job_role.required_skills:
            if skill.lower() in text_lower:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)
        
        skill_match_score = (len(matched_skills) / len(job_role.required_skills)) * 100 if job_role.required_skills else 0
        
        return {
            "job_role": job_role.name,
            "keyword_analysis": job_keyword_analysis,
            "skill_match_score": skill_match_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills[:10],
            "recommendations": [
                f"Add missing skills: {', '.join(missing_skills[:5])}" if missing_skills else "Great skill match!",
                f"Include more keywords: {', '.join(job_keyword_analysis['missing'][:5])}" if job_keyword_analysis['missing'] else "Good keyword coverage!"
            ]
        }

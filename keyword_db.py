# Common keywords that appear frequently in job descriptions across industries
COMMON_KEYWORDS = [
    # Leadership & Management
    "leadership", "management", "team lead", "project management", "strategic planning",
    "budget management", "staff development", "performance management", "change management",
    
    # Communication & Collaboration
    "communication", "collaboration", "teamwork", "presentation", "negotiation",
    "client relations", "stakeholder management", "cross-functional", "interpersonal",
    
    # Problem Solving & Analysis
    "problem solving", "analytical", "critical thinking", "data analysis", "research",
    "troubleshooting", "innovation", "process improvement", "optimization",
    
    # Technical & Digital
    "technical skills", "software", "systems", "digital", "automation", "integration",
    "implementation", "maintenance", "support", "documentation",
    
    # Business & Strategy
    "business development", "strategy", "planning", "forecasting", "reporting",
    "compliance", "quality assurance", "risk management", "vendor management",
    
    # Results & Achievement
    "results-driven", "achievement", "performance", "productivity", "efficiency",
    "revenue", "cost reduction", "growth", "improvement", "success"
]

# Technical and soft skills categorized by type
SKILL_KEYWORDS = {
    "Programming Languages": [
        "Python", "Java", "JavaScript", "C++", "C#", "PHP", "Ruby", "Go", "Rust",
        "TypeScript", "Swift", "Kotlin", "Scala", "R", "MATLAB", "Perl", "Shell"
    ],
    "Web Technologies": [
        "HTML", "CSS", "React", "Angular", "Vue.js", "Node.js", "Express.js",
        "Django", "Flask", "Spring", "Laravel", "jQuery", "Bootstrap", "Sass"
    ],
    "Databases": [
        "SQL", "MySQL", "PostgreSQL", "MongoDB", "Oracle", "SQLite", "Redis",
        "Cassandra", "DynamoDB", "Firebase", "Elasticsearch", "Neo4j"
    ],
    "Cloud & DevOps": [
        "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes", "Jenkins",
        "Terraform", "Ansible", "Git", "GitHub", "GitLab", "CI/CD", "Linux"
    ],
    "Data Science & Analytics": [
        "Machine Learning", "Data Analysis", "Statistics", "Pandas", "NumPy",
        "TensorFlow", "PyTorch", "Scikit-learn", "Tableau", "Power BI", "Excel"
    ],
    "Mobile Development": [
        "iOS", "Android", "React Native", "Flutter", "Xamarin", "Cordova",
        "Swift", "Kotlin", "Objective-C", "Dart"
    ],
    "Design & UX": [
        "UI/UX Design", "Adobe Photoshop", "Adobe Illustrator", "Figma", "Sketch",
        "InVision", "Wireframing", "Prototyping", "User Research", "Graphic Design"
    ],
    "Project Management": [
        "Agile", "Scrum", "Kanban", "Waterfall", "JIRA", "Trello", "Asana",
        "Monday.com", "Microsoft Project", "PMP", "Prince2"
    ],
    "Business & Finance": [
        "Financial Analysis", "Accounting", "Budgeting", "Forecasting", "SAP",
        "QuickBooks", "Salesforce", "CRM", "ERP", "Business Intelligence"
    ],
    "Communication & Leadership": [
        "Leadership", "Team Management", "Public Speaking", "Written Communication",
        "Mentoring", "Training", "Conflict Resolution", "Strategic Planning"
    ]
}

# ATS-friendly keywords that help resumes pass automated screening
ATS_KEYWORDS = [
    "experience", "skills", "education", "certification", "training", "project",
    "achievement", "responsibility", "managed", "developed", "created", "implemented",
    "improved", "increased", "decreased", "maintained", "supported", "collaborated",
    "coordinated", "organized", "analyzed", "evaluated", "designed", "built",
    "established", "executed", "delivered", "supervised", "led", "directed"
]

# Job roles data with associated keywords and required skills
JOB_ROLES_DATA = [
    {
        "name": "Software Engineer",
        "category": "Technology",
        "keywords": [
            "software development", "programming", "coding", "algorithms", "data structures",
            "object-oriented programming", "software architecture", "version control", "debugging",
            "testing", "code review", "agile development", "software design", "API development"
        ],
        "required_skills": [
            "Python", "Java", "JavaScript", "Git", "SQL", "Problem Solving",
            "Object-Oriented Programming", "Data Structures", "Algorithms", "Testing"
        ]
    },
    {
        "name": "Data Scientist",
        "category": "Technology",
        "keywords": [
            "data analysis", "machine learning", "statistical modeling", "data mining",
            "predictive analytics", "big data", "data visualization", "statistical analysis",
            "hypothesis testing", "feature engineering", "model validation", "deep learning"
        ],
        "required_skills": [
            "Python", "R", "SQL", "Machine Learning", "Statistics", "Pandas", "NumPy",
            "Scikit-learn", "Data Visualization", "Mathematics"
        ]
    },
    {
        "name": "Product Manager",
        "category": "Business",
        "keywords": [
            "product strategy", "product roadmap", "user requirements", "market research",
            "competitive analysis", "product launch", "stakeholder management", "agile methodology",
            "user experience", "product development", "cross-functional collaboration", "KPIs"
        ],
        "required_skills": [
            "Product Management", "Strategic Planning", "Market Research", "Analytics",
            "Project Management", "Communication", "Leadership", "Agile", "User Research"
        ]
    },
    {
        "name": "Digital Marketing Specialist",
        "category": "Marketing",
        "keywords": [
            "digital marketing", "SEO", "SEM", "social media marketing", "content marketing",
            "email marketing", "PPC advertising", "Google Analytics", "conversion optimization",
            "brand management", "marketing campaigns", "lead generation", "marketing automation"
        ],
        "required_skills": [
            "SEO", "Google Analytics", "Social Media", "Content Marketing", "PPC",
            "Email Marketing", "Marketing Automation", "Analytics", "Communication"
        ]
    },
    {
        "name": "Financial Analyst",
        "category": "Finance",
        "keywords": [
            "financial analysis", "financial modeling", "budgeting", "forecasting",
            "financial reporting", "variance analysis", "investment analysis", "risk assessment",
            "financial planning", "cash flow analysis", "profitability analysis", "valuation"
        ],
        "required_skills": [
            "Excel", "Financial Modeling", "Accounting", "Financial Analysis", "SQL",
            "Statistics", "Financial Reporting", "Budgeting", "Forecasting"
        ]
    },
    {
        "name": "UX Designer",
        "category": "Design",
        "keywords": [
            "user experience", "user interface design", "wireframing", "prototyping",
            "user research", "usability testing", "information architecture", "interaction design",
            "design thinking", "user-centered design", "accessibility", "responsive design"
        ],
        "required_skills": [
            "Figma", "Sketch", "Adobe Creative Suite", "Prototyping", "User Research",
            "Wireframing", "UI Design", "UX Design", "Design Thinking", "Usability Testing"
        ]
    },
    {
        "name": "Sales Representative",
        "category": "Sales",
        "keywords": [
            "sales", "lead generation", "client relationship", "sales targets", "negotiation",
            "cold calling", "sales pipeline", "CRM", "account management", "sales presentations",
            "closing deals", "prospecting", "sales strategy", "customer acquisition"
        ],
        "required_skills": [
            "Sales", "Communication", "Negotiation", "CRM", "Lead Generation",
            "Customer Service", "Presentation", "Relationship Building", "Prospecting"
        ]
    },
    {
        "name": "Human Resources Specialist",
        "category": "Human Resources",
        "keywords": [
            "human resources", "recruitment", "talent acquisition", "employee relations",
            "performance management", "compensation", "benefits administration", "HR policies",
            "employee development", "training programs", "compliance", "workforce planning"
        ],
        "required_skills": [
            "Recruitment", "HR Management", "Employee Relations", "Performance Management",
            "HR Policies", "Training", "Communication", "Compliance", "Interviewing"
        ]
    }
]

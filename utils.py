import pdfplumber
import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "java", "c++", "c", "sql", "html", "css", "javascript",
    "react", "node", "flask", "django", "git", "linux", "cloud computing",
    "machine learning", "deep learning", "data analysis", "nlp", "nosql",
    "tensorflow", "pytorch", "r", "excel", "power bi", "tableau", "api", "json",

    "accounting", "finance", "taxation", "tally", "business analysis",
    "market research", "ms excel", "auditing", "supply chain", "erp", "crm",
    "forecasting", "budgeting", "data visualization",

    "graphic design", "illustrator", "photoshop", "canva", "figma", "adobe xd",
    "video editing", "premiere pro", "after effects", "storyboarding",
    "color theory", "3d modeling", "blender",

    "biotechnology", "genetics", "molecular biology", "research writing",
    "microscopy", "chemistry", "pharma", "clinical research", "data logging",

    "communication", "teamwork", "leadership", "public speaking", "creativity",
    "critical thinking", "problem solving", "adaptability", "empathy", "time management"
]

CAREER_PATHS = {
    "Data Scientist": {
        "skills": {"python", "machine learning", "data analysis", "sql", "tensorflow", "pytorch"},
        "guide": "Learn Python, Data Science, ML, build projects, and join internships."
    },
    "Web Developer": {
        "skills": {"html", "css", "javascript", "react", "node", "flask", "django"},
        "guide": "Master frontend & backend frameworks, build a portfolio site, learn Git."
    },
    "UI/UX Designer": {
        "skills": {"figma", "canva", "adobe xd", "color theory", "creativity"},
        "guide": "Practice design on Figma, learn user research, and build a Behance portfolio."
    },
    "Financial Analyst": {
        "skills": {"accounting", "excel", "finance", "budgeting", "data visualization"},
        "guide": "Understand finance concepts, master Excel & Power BI, explore internships."
    },
    "Biotech Researcher": {
        "skills": {"biotechnology", "genetics", "molecular biology", "research writing"},
        "guide": "Pursue lab internships, publish papers, and apply for research assistant roles."
    },
    "Graphic Designer": {
        "skills": {"illustrator", "photoshop", "canva", "color theory"},
        "guide": "Design logos/posters, use Adobe Suite, and build a Dribbble profile."
    },
    "Video Editor": {
        "skills": {"video editing", "premiere pro", "after effects"},
        "guide": "Edit videos with Premiere Pro, practice storytelling, and build a reel."
    },
    "Business Analyst": {
        "skills": {"ms excel", "data analysis", "power bi", "market research"},
        "guide": "Learn Excel, Power BI, SQL; solve case studies and join internships."
    }
}


def extract_text_from_pdf(uploaded_file):
    """Extract plain text from the uploaded resume PDF"""
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_skills(text):
    """Extract known skills from resume text"""
    doc = nlp(text.lower())
    found_skills = set()
    for token in doc:
        if token.text in SKILLS:
            found_skills.add(token.text)
    return list(found_skills)


def suggest_careers(skills):
    """Suggest matching careers based on detected skills"""
    suggestions = []
    for career, data in CAREER_PATHS.items():
        match_count = len(set(skills) & data["skills"])
        if match_count >= 2: 
            suggestions.append({
                "career": career,
                "matched_skills": list(set(skills) & data["skills"]),
                "missing_skills": list(data["skills"] - set(skills)),
                "guide": data["guide"]
            })
    return suggestions

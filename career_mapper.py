CAREER_PATHS = {
    "Data Scientist": ["python", "machine learning", "data analysis", "sql", "statistics"],
    "Web Developer": ["html", "css", "javascript", "react", "node", "sql"],
    "App Developer": ["java", "kotlin", "flutter", "android"],
    "Business Analyst": ["excel", "communication", "data analysis", "sql", "powerbi"],
    "Cybersecurity Analyst": ["networking", "linux", "python", "security", "firewall"],
    "UI/UX Designer": ["figma", "creativity", "design", "photoshop", "wireframing"]
}

def recommend_career(skills):
    scores = {}
    for career, required_skills in CAREER_PATHS.items():
        match_count = len(set(skills).intersection(required_skills))
        scores[career] = match_count / len(required_skills)
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)
def get_required_skills(career_name):
    career_skills = {
        "Data Scientist": ["python", "data analysis", "machine learning", "sql"],
        "Web Developer": ["html", "css", "javascript", "react", "node"],
        "Mobile App Developer": ["flutter", "kotlin", "android", "firebase"],
        "UI/UX Designer": ["figma", "creativity", "communication", "design principles"],
        "Database Admin": ["sql", "mysql", "backup", "linux", "data security"],
        # Add more careers
    }
    return career_skills.get(career_name, [])

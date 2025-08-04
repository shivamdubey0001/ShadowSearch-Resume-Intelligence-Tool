import re
from collections import Counter
from nltk.tokenize import word_tokenize

# Predefined skills database (can be expanded)
SKILLS_DB = {
    'python', 'django', 'aws', 'git', 'docker', 'javascript', 
    'react', 'sql', 'machine learning', 'automation', 'flask',
    'rest api', 'mongodb', 'postgresql', 'linux', 'bash'
}

def infer_skills(resume_keywords):
    """
    Infers skills from resume keywords using pattern matching and context.
    """
    if not resume_keywords:
        return []
    
    # Convert to lowercase for matching
    resume_text = ' '.join(resume_keywords).lower()
    
    # Direct skill matching
    found_skills = []
    for skill in SKILLS_DB:
        if skill in resume_text:
            found_skills.append(skill)
    
    # Context-based inference
    inferred_skills = []
    
    # Programming context
    if any(word in resume_text for word in ['code', 'program', 'develop', 'software']):
        if 'web' in resume_text:
            inferred_skills.extend(['web development', 'html', 'css'])
        if 'data' in resume_text:
            inferred_skills.extend(['data analysis', 'pandas'])
    
    # Project management context
    if any(word in resume_text for word in ['team', 'lead', 'manage', 'project']):
        inferred_skills.extend(['teamwork', 'leadership', 'project management'])
    
    # Combine and remove duplicates
    all_skills = found_skills + inferred_skills
    return list(set(all_skills))

def extract_verbs(text):
    """Extract action verbs (like 'built', 'developed')"""
    verbs = []
    # Simple regex to catch common verb patterns
    verb_patterns = re.findall(r'\b(?:built|created|developed|designed|led|automated|optimized)\b', text.lower())
    verbs.extend(verb_patterns)
    return verbs

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

# Download required NLTK data
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

# Skills Database
SKILLS_DB = {
    # Programming Languages
    'python', 'java', 'javascript', 'c++', 'c', 'c#', 'php', 'ruby', 'go', 'rust',
    'swift', 'kotlin', 'scala', 'r', 'matlab', 'sql', 'html', 'css', 'typescript',
    
    # Frameworks & Libraries
    'django', 'flask', 'react', 'angular', 'vue', 'nodejs', 'express', 'spring',
    'bootstrap', 'jquery', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'sklearn',
    
    # Tools & Technologies
    'git', 'docker', 'kubernetes', 'aws', 'azure', 'gcp', 'linux', 'windows',
    'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'jenkins',
    
    # Concepts & Skills
    'machine learning', 'data science', 'web development', 'mobile development',
    'devops', 'automation', 'testing', 'debugging', 'api', 'rest', 'graphql',
    'team leadership', 'project management', 'agile', 'scrum', 'problem solving'
}

def extract_verbs(text):
    """Extract verbs from text using POS tagging"""
    words = word_tokenize(text.lower())
    pos_tags = pos_tag(words)
    verbs = [word for word, pos in pos_tags if pos.startswith('VB')]
    return verbs

def infer_skills(resume_keywords):
    """
    Smartly infers skills from resume keywords:
    - Direct matches (e.g., "python" in skills)
    - Contextual hints (e.g., "built django apps" → 'django')
    - Action verbs (e.g., "automated scripts" → 'automation')
    """
    skills_found = set()

    # Step 1: Direct skill matches
    for word in resume_keywords:
        if word.lower() in SKILLS_DB:
            skills_found.add(word.lower())

    # Step 2: Detect skills from phrases (e.g., "worked with AWS")
    resume_text = ' '.join(resume_keywords)
    for skill in SKILLS_DB:
        if re.search(rf'\b{skill}\b', resume_text, re.IGNORECASE):
            skills_found.add(skill)

    # Step 3: Infer from verbs (e.g., "automated" → 'automation')
    verbs = extract_verbs(resume_text)
    if any(verb in verbs for verb in ['built', 'developed', 'created']):
        skills_found.add('software development')
    if 'automated' in verbs:
        skills_found.add('automation')
    if any(verb in verbs for verb in ['led', 'managed', 'supervised']):
        skills_found.add('team leadership')

    return sorted(list(skills_found))  # Return alphabetically sorted listd list
"""
Skill Inference Module - Detects skills from resume text
"""

# Basic skills database - can be expanded
SKILLS_DB = {
    # Programming Languages
    'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'swift',
    'kotlin', 'scala', 'r', 'matlab', 'perl', 'shell', 'bash', 'powershell',
    
    # Web Technologies
    'html', 'css', 'react', 'angular', 'vue', 'nodejs', 'express', 'django', 'flask',
    'spring', 'laravel', 'rails', 'bootstrap', 'jquery', 'sass', 'less',
    
    # Databases
    'mysql', 'postgresql', 'mongodb', 'redis', 'sqlite', 'oracle', 'sql', 'nosql',
    
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab',
    'ci/cd', 'terraform', 'ansible', 'vagrant',
    
    # Tools & Frameworks
    'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn', 'opencv', 'matplotlib',
    'tableau', 'powerbi', 'excel', 'jira', 'confluence',
    
    # Soft Skills
    'leadership', 'teamwork', 'communication', 'problem-solving', 'analytical',
    'project-management', 'agile', 'scrum', 'kanban'
}

def infer_skills(parsed_resume_words):
    """
    Infer skills from parsed resume words.
    Returns list of detected skills.
    """
    if not parsed_resume_words:
        return []
    
    # Convert to lowercase for comparison
    resume_text = ' '.join(parsed_resume_words).lower()
    
    detected_skills = []
    
    # Check each skill in our database
    for skill in SKILLS_DB:
        if skill in resume_text:
            detected_skills.append(skill.title())
    
    # Remove duplicates and return
    return list(set(detected_skills))

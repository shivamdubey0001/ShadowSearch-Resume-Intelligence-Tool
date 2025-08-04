import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from skill_inferer import SKILLS_DB  # Assume we have a skills database

def extract_jd_keywords(jd_text):
    """
    Extracts important keywords from Job Description (JD).
    Focuses on skills, tools, and requirements.
    """
    if not jd_text:
        return []  # Return empty if no JD provided

    # Step 1: Clean JD text (remove noise)
    jd_text = re.sub(r'[^\w\s]', '', jd_text.lower())  # Remove punctuation
    stop_words = set(stopwords.words('english'))
    words = word_tokenize(jd_text)
    filtered_words = [word for word in words if word not in stop_words]

    # Step 2: Match against known skills (from SKILLS_DB)
    jd_skills = []
    for word in filtered_words:
        if word in SKILLS_DB:  # Checks if word is a known skill (e.g., 'python', 'aws')
            jd_skills.append(word)

    return list(set(jd_skills))  # Remove duplicates

def analyze_jd(jd_text, resume_skills):
    """
    Compares JD keywords with resume skills.
    Returns missing skills (what JD wants but resume lacks).
    """
    if not jd_text:
        return []  # No JD → no missing skills

    jd_skills = extract_jd_keywords(jd_text)
    missing_skills = [skill for skill in jd_skills if skill not in resume_skills]

    return missing_skills
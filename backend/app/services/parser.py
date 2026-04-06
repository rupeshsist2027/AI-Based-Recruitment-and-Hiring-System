import pdfplumber
import docx
import spacy
import re
from io import BytesIO

# Load spaCy NLP model - usually requires: python -m spacy download en_core_web_sm
try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = None

# A basic list of common tech skills for demonstration
COMMON_SKILLS = [
    "python", "java", "c++", "javascript", "react", "node.js", "angular", "vue",
    "machine learning", "data science", "nlp", "sql", "nosql", "mongodb", "postgresql",
    "docker", "kubernetes", "aws", "azure", "gcp", "fastapi", "django", "flask",
    "html", "css", "tailwind", "git", "linux", "agile", "scrum", "spacy", "transformers"
]

def extract_text_from_file(file_bytes: bytes, filename: str) -> str:
    text = ""
    if filename.endswith(".pdf"):
        with pdfplumber.open(BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    elif filename.endswith(".docx"):
        doc = docx.Document(BytesIO(file_bytes))
        for para in doc.paragraphs:
            text += para.text + "\n"
    return text

def parse_resume(text: str) -> dict:
    details = {
        "name": "Unknown",
        "email": "Unknown",
        "skills": [],
        "experience": "",
        "education": "Not Found"
    }

    # Extract Email
    email_match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    if email_match:
        details["email"] = email_match.group(0)

    # NLP processing if spacy is loaded
    if nlp:
        doc = nlp(text)
        # Extract Name (Heuristic: First PERSON entity)
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                details["name"] = ent.text
                break
    
    # If spacy failed to find a name, fallback to first line
    if details["name"] == "Unknown":
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if lines:
            details["name"] = lines[0][:50]
        
    # Extract Skills by keyword matching (case insensitive)
    text_lower = text.lower()
    found_skills = set()
    for skill in COMMON_SKILLS:
        # Match word boundaries to avoid partial matches like "css" in "access"
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found_skills.add(skill.capitalize())
            
    details["skills"] = list(found_skills)
    
    # Extract Education (Heuristic)
    edu_keywords = ["university", "college", "institute", "bachelor", "master", "phd", "b.tech", "b.sc", "m.sc"]
    for sentence in text.split('.'):
        if any(keyword in sentence.lower() for keyword in edu_keywords):
            details["education"] = sentence.strip()[:200]
            break
            
    # Keep some snippet as experience
    details["experience"] = text[:500] + "..." # Just keeping a snippet for simplicity

    return details

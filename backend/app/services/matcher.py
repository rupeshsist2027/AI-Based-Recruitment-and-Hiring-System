from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def calculate_match(resume_text: str, jd_text: str, candidate_skills: list, jd_skills_str: str) -> dict:
    """
    Calculate semantic similarity and skill overlap between candidate and job description.
    """
    # 1. Semantic Match using TF-IDF (Term Frequency-Inverse Document Frequency)
    # This measures how similar the entire text of the resume is to the JD
    documents = [jd_text, resume_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        # Normalize to 0-100%
        similarity_score = round(cosine_sim * 100, 2)
    except:
        similarity_score = 0.0

    # 2. Skill Overlap
    jd_skills = [s.strip().lower() for s in jd_skills_str.split(',') if s.strip()]
    cand_skills_lower = [s.lower() for s in candidate_skills]
    
    matched_skills = []
    missing_skills = []
    
    for skill in jd_skills:
        if skill in cand_skills_lower:
            matched_skills.append(skill.capitalize() if hasattr(skill, "capitalize") else skill)
        else:
            # Maybe partial match
            found = False
            for cs in cand_skills_lower:
                if skill in cs or cs in skill:
                    matched_skills.append(skill)
                    found = True
                    break
            if not found:
                missing_skills.append(skill)

    skill_score = 0
    if jd_skills:
        skill_score = (len(matched_skills) / len(jd_skills)) * 100

    # Combine scores dynamically: 60% weight to skills, 40% to overall semantic match
    final_score = round((similarity_score * 0.4) + (skill_score * 0.6), 2)

    # Recommendation Logic
    recommendation = "Reject"
    if final_score >= 75:
        recommendation = "Select"
    elif final_score >= 50:
        recommendation = "Review"

    # Experience Heuristics
    exp_year_match = re.search(r'(\d+)\+?\s*years', resume_text.lower())
    exp_years = int(exp_year_match.group(1)) if exp_year_match else 0
    experience_match = "High" if exp_years >= 3 else ("Medium" if exp_years > 0 else "Low/Entry")
    
    # Generate AI Summary
    ai_summary = f"Candidate has a {final_score}% match with strong traits in {', '.join(matched_skills[:2]) if matched_skills else 'general skills'}."
    if missing_skills:
        ai_summary += f" However, they are missing {', '.join(missing_skills[:2])}."
    ai_summary += f" Their experience level appears to be {experience_match} relevant."

    return {
        "match_score": final_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "experience_match": experience_match,
        "ai_summary": ai_summary,
        "recommendation": recommendation
    }

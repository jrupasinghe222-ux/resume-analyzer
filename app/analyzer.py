from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.skill_extractor import extract_skills
from app.preprocessing import preprocess_text
from app.preprocessing import clean_up_text
from app.skill_extractor import extract_skills


def analyze_resume(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # resume_text =  " ".join(resume_skills)
    # job_description = " ".join(job_skills)

    # resume_text =  " ".join(clean_up_text(resume_text))
    # job_description = " ".join(clean_up_text(job_description))

    resume_text = preprocess_text(resume_text)
    job_description = preprocess_text(job_description)

    documents = [
        resume_text,
        job_description
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0],
        tfidf_matrix[1]
    )[0][0]


    matched_skills = sorted(
        resume_skills & job_skills
    )

    missing_skills = sorted(
        job_skills - resume_skills
    )

    return {
        "match_score": round(float(similarity) * 100, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
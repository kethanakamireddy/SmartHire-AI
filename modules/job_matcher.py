
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_text):

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    vectors = vectorizer.fit_transform([
        resume_text,
        job_text
    ])

    score = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(score * 100, 2)


def analyze_job_match(
    resume_text,
    job_text,
    resume_skills,
    job_skills
):

    if not job_skills:
        raise ValueError("No job skills found")

    matched = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    similarity = calculate_similarity(
        resume_text,
        job_text
    )

    skill_score = (
        len(matched) / len(job_skills)
    ) * 100

    final_score = (
        similarity * 0.6
        + skill_score * 0.4
    )

    return {
        "score": round(final_score, 2),
        "similarity": similarity,
        "matched": matched,
        "missing": missing
    }


import re

SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "react",
    "machine learning",
    "deep learning",
    "data science",
    "pandas",
    "numpy",
    "flask",
    "django",
    "streamlit",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "git",
    "github",
    "aws",
    "docker",
    "communication",
    "problem solving",
    "data analysis",
    "power bi",
    "excel",
    "mongodb",
    "rest api"
]


def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in SKILLS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills

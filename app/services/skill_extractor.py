TECH_SKILLS = [
    "python",
    "fastapi",
    "react",
    "node.js",
    "docker",
    "postgresql",
    "mongodb",
    "aws",
    "langchain",
    "redis",
    "kubernetes",
    "typescript",
    "javascript",
    "sql",
    "machine learning",
    "ai",
    "rag"
]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in TECH_SKILLS:

        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))
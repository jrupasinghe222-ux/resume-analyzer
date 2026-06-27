from app.preprocessing import preprocess_text


def load_skills(filepath="data/skills.txt"):

    with open(filepath, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


SKILL_DATABASE = load_skills()


def extract_skills(text):

    text = preprocess_text(text)

    found_skills = set()

    for skill in SKILL_DATABASE:

        if skill in text:
            found_skills.add(skill)

    return found_skills
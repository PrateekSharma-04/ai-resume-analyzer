import pandas as pd
import random

skills = [
    "python", "java", "react", "nodejs", "sql",
    "machine learning", "django", "spring", "html", "css"
]

roles = [
    "backend developer", "frontend developer",
    "machine learning engineer", "data analyst"
]

non_tech_roles = [
    "graphic designer", "marketing manager", "sales executive"
]

data = []

for _ in range(10000):

    # decide case type
    case_type = random.choice(["high", "medium", "low"])

    if case_type == "high":
        role = random.choice(roles)
        common_skills = random.sample(skills, 3)

        resume = f"{role} with experience in {' '.join(common_skills)}"
        jd = f"Looking for {role} with skills in {' '.join(common_skills[:2])}"

        score = random.randint(80, 95)

    elif case_type == "medium":
        role = random.choice(roles)
        resume_skills = random.sample(skills, 3)
        jd_skills = random.sample(skills, 3)

        resume = f"{role} with experience in {' '.join(resume_skills)}"
        jd = f"Looking for {role} with skills in {' '.join(jd_skills)}"

        score = random.randint(50, 75)

    else:  # LOW MATCH 
        resume_role = random.choice(non_tech_roles)
        jd_role = random.choice(roles)

        resume = f"{resume_role} with experience in design and creativity"
        jd = f"Looking for {jd_role} with python and backend skills"

        score = random.randint(5, 25)

    data.append([resume, jd, score])

df = pd.DataFrame(data, columns=["resume", "jd", "score"])
df.to_csv("dataset.csv", index=False)

print("Improved dataset created!")
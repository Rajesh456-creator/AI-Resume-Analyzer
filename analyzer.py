skills = ['python', 'sql', 'javascript', 'api', 'flask']

resume_text = input('Paste resume text: ').lower()

matched_skills = []

for skill in skills:
    if skill in resume_text:
        matched_skills.append(skill)

print('Matched Skills:', matched_skills)
print('Score:', len(matched_skills) * 20)

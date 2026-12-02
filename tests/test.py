
job_description = """
Position: Python Developer

Requirements:
- Python programming
- Django framework
- MySQL database
- REST API development
- Minimum 2 years of experience
"""

test_cases = [
    {
        "id": "TC001",
        "resume": """
Name: John Perera

Education:
BSc in Information Technology

Experience:
2 years as a Junior Software Developer.

Skills:
Python, Django, MySQL, Git, REST APIs.

Projects:
Developed a student management system using Django.
""",
        "expected_output": {
            "candidate_name": "John Perera",
            "experience_years": 2,
            "matched_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "missing_skills": [],
            "additional_skills": ["Git"],
            "recommendation": "MATCHED"
        }
    },
    {
        "id": "TC002",
        "resume": """
Name: Nimal Silva

Education:
BSc in Computer Science

Experience:
3 years as a Software Engineer.

Skills:
Python, Django, MySQL, REST APIs, Docker, Git.

Projects:
Developed REST APIs for an e-commerce application.
""",
        "expected_output": {
            "candidate_name": "Nimal Silva",
            "experience_years": 3,
            "matched_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "missing_skills": [],
            "additional_skills": ["Docker", "Git"],
            "recommendation": "MATCHED"
        }
    },
    {
        "id": "TC003",
        "resume": """
Name: Amali Fernando

Education:
BSc in Software Engineering

Experience:
4 years as a Backend Developer.

Skills:
Python, Django, PostgreSQL, REST APIs, Git.

Projects:
Developed backend services using Django and PostgreSQL.
""",
        "expected_output": {
            "candidate_name": "Amali Fernando",
            "experience_years": 4,
            "matched_skills": ["Python", "Django", "REST APIs"],
            "missing_skills": ["MySQL"],
            "additional_skills": ["PostgreSQL", "Git"],
            "recommendation": "PARTIALLY_MATCHED"
        }
    },
    {
        "id": "TC004",
        "resume": """
Name: Kamal Perera

Education:
BSc in Information Technology

Experience:
1 year as a Junior Python Developer.

Skills:
Python, Django, MySQL, REST APIs, Git.

Projects:
Created a REST API for a library management system.
""",
        "expected_output": {
            "candidate_name": "Kamal Perera",
            "experience_years": 1,
            "matched_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "missing_skills": [],
            "additional_skills": ["Git"],
            "recommendation": "PARTIALLY_MATCHED"
        }
    },
    {
        "id": "TC005",
        "resume": """
Name: Saman Jayasinghe

Education:
Diploma in Software Development

Experience:
3 years as a Java Developer.

Skills:
Java, Spring Boot, MySQL, Git, Hibernate.

Projects:
Developed an employee management application using Java.
""",
        "expected_output": {
            "candidate_name": "Saman Jayasinghe",
            "experience_years": 3,
            "matched_skills": ["MySQL"],
            "missing_skills": ["Python", "Django", "REST APIs"],
            "additional_skills": ["Java", "Spring Boot", "Git", "Hibernate"],
            "recommendation": "NOT_MATCHED"
        }
    },
    {
        "id": "TC006",
        "resume": """
Name: Ishara Silva

Education:
BSc in Computer Science

Experience:
5 years as a Senior Python Developer.

Skills:
Python, Django, MySQL, REST APIs, Docker, AWS, Git.

Projects:
Developed scalable web applications and REST APIs using Django.
""",
        "expected_output": {
            "candidate_name": "Ishara Silva",
            "experience_years": 5,
            "matched_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "missing_skills": [],
            "additional_skills": ["Docker", "AWS", "Git"],
            "recommendation": "MATCHED"
        }
    },
    {
        "id": "TC007",
        "resume": """
Name: Ruwan Perera

Education:
BSc in Information Technology

Experience:
2 years as a Software Developer.

Skills:
Python, MySQL, Git.

Projects:
Created Python scripts for database automation.
""",
        "expected_output": {
            "candidate_name": "Ruwan Perera",
            "experience_years": 2,
            "matched_skills": ["Python", "MySQL"],
            "missing_skills": ["Django", "REST APIs"],
            "additional_skills": ["Git"],
            "recommendation": "PARTIALLY_MATCHED"
        }
    },
    {
        "id": "TC008",
        "resume": """
Name: Tharushi Fernando

Education:
BSc in Information Technology

Experience:
3 years as a Web Developer.

Skills:
Python, Flask, PostgreSQL, JavaScript, Git.

Projects:
Developed web applications using Flask and PostgreSQL.
""",
        "expected_output": {
            "candidate_name": "Tharushi Fernando",
            "experience_years": 3,
            "matched_skills": ["Python"],
            "missing_skills": ["Django", "MySQL", "REST APIs"],
            "additional_skills": ["Flask", "PostgreSQL", "JavaScript", "Git"],
            "recommendation": "NOT_MATCHED"
        }
    },
    {
        "id": "TC009",
        "resume": """
Name: Kasun Silva

Education:
BSc in Software Engineering

Experience:
Not specified.

Skills:
Python, Django, MySQL, REST APIs, Git.

Projects:
Developed a Django-based inventory management application.
""",
        "expected_output": {
            "candidate_name": "Kasun Silva",
            "experience_years": None,
            "matched_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "missing_skills": [],
            "additional_skills": ["Git"],
            "recommendation": "INSUFFICIENT_INFORMATION"
        }
    },
    {
        "id": "TC010",
        "resume": """
Name: Dilshan Kumara

Education:
BSc in Information Technology

Experience:
3 years as a Software Developer.

Skills:
Not provided.

Projects:
Worked on several web development projects.
""",
        "expected_output": {
            "candidate_name": "Dilshan Kumara",
            "experience_years": 3,
            "matched_skills": [],
            "missing_skills": ["Python", "Django", "MySQL", "REST APIs"],
            "additional_skills": [],
            "recommendation": "INSUFFICIENT_INFORMATION"
        }
    }
]


generated_profiles = [
    ("Nadeesha Weerasinghe", "BSc in Computer Science", 6, "Senior Backend Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Docker"], "Built a logistics platform using Django REST APIs."),
    ("Mahesh Gunawardena", "BSc in Software Engineering", 5, "Python Engineer",
     ["Python", "Django", "MySQL", "REST APIs", "AWS", "Git"], "Developed cloud-hosted Python services."),
    ("Chamodi Rajapaksa", "BSc in Information Technology", 4, "Django Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Redis"], "Created a multi-user e-commerce platform."),
    ("Lakshan Rodrigo", "BEng in Software Engineering", 3, "Backend Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Linux"], "Designed RESTful APIs for an accounting system."),
    ("Dinithi Samarasinghe", "BSc in Computer Science", 2, "Junior Python Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Git"], "Developed a college attendance system."),
    ("Ravindu Fonseka", "Diploma in IT", 1, "Junior Developer",
     ["Python", "Django", "MySQL", "REST APIs"], "Created a Django task-management application."),
    ("Sanduni Dias", "BSc in Software Engineering", 7, "Lead Software Engineer",
     ["Python", "Django", "PostgreSQL", "REST APIs", "Docker", "Git"], "Led migration of a Django platform to microservices."),
    ("Pradeep Jayawardana", "BSc in Computer Science", 4, "Backend Engineer",
     ["Python", "Flask", "MySQL", "REST APIs", "Git"], "Built Flask services with MySQL data stores."),
    ("Harsha Wickramasinghe", "BSc in Information Technology", 3, "Full Stack Developer",
     ["Python", "Flask", "PostgreSQL", "JavaScript"], "Built a Flask inventory dashboard."),
    ("Thisara Madushanka", "Diploma in Software Development", 5, "Java Developer",
     ["Java", "Spring Boot", "MySQL", "Git", "Hibernate"], "Maintained Java enterprise applications."),
    ("Senali Karunaratne", "BSc in Software Engineering", 3, "Web Developer",
     ["JavaScript", "React", "Node.js", "MongoDB", "Git"], "Developed a MERN-stack booking application."),
    ("Oshadha Pathirana", "BSc in Information Technology", 2, "PHP Developer",
     ["PHP", "Laravel", "MySQL", "Git"], "Created a Laravel-based billing system."),
    ("Pawani Jayasekara", "BSc in Computer Science", 4, "Data Engineer",
     ["Python", "SQL", "Pandas", "PostgreSQL", "Airflow"], "Built automated data pipelines."),
    ("Chathura Ekanayake", "BSc in Software Engineering", 6, "DevOps Engineer",
     ["Python", "Docker", "Kubernetes", "AWS", "Linux", "Git"], "Automated deployment pipelines."),
    ("Anusha Senanayake", "BSc in Information Technology", 3, "QA Automation Engineer",
     ["Python", "Selenium", "Pytest", "Git", "REST APIs"], "Automated API and browser test suites."),
    ("Buddhika Gunasekara", "BSc in Computer Science", 8, "Principal Python Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Celery", "Docker"], "Architected distributed Django applications."),
    ("Iresha Abeywardena", "BSc in Software Engineering", 3, "Python Developer",
     ["Python", "Django", "PostgreSQL", "REST APIs"], "Built REST services for a healthcare portal."),
    ("Supun Hettiarachchi", "BSc in Information Systems", 2, "Application Developer",
     ["Python", "MySQL", "Git"], "Developed Python scripts for report generation."),
    ("Nethmi Bandara", "BSc in Computer Science", 5, "API Developer",
     ["Python", "FastAPI", "PostgreSQL", "REST APIs", "Docker"], "Implemented microservices with FastAPI."),
    ("Sasanka Rathnayake", "Diploma in ICT", 4, "Systems Developer",
     ["Java", "Spring", "Oracle", "Git"], "Maintained enterprise Java applications."),
    ("Dulanja Perera", "BSc in Software Engineering", 3, "Python Programmer",
     ["Python", "Pandas", "SQL", "Git"], "Created data-processing scripts in Python."),
    ("Malsha Liyanage", "BSc in Information Technology", 2, "Junior Web Developer",
     ["Python", "Flask", "SQLite", "HTML", "CSS"], "Developed a small Flask web application."),
    ("Kavinda Dissanayake", "BSc in Computer Science", 5, "Django Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Redis", "Celery"], "Developed asynchronous Django services."),
    ("Udari Wijesinghe", "BSc in Software Engineering", 1, "Graduate Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Git"], "Completed Django and REST API projects during employment."),
    ("Pasindu Silva", "BSc in Information Technology", 4, "Cloud Developer",
     ["Python", "Django", "MongoDB", "REST APIs", "AWS"], "Deployed Django applications on AWS."),
    ("Gayani Fernando", "BSc in Computer Science", 3, "Backend Programmer",
     ["Python", "Django", "MySQL", "PostgreSQL", "Git"], "Developed backend modules using Django."),
    ("Milinda Gamage", "Diploma in Software Development", 6, "Mobile Backend Developer",
     ["Python", "Django", "MongoDB", "REST APIs", "Docker"], "Built mobile application backend APIs."),
    ("Thejani De Silva", "BSc in Information Technology", 2, "Junior Software Engineer",
     ["Python", "SQL", "Git"], "Automated database tasks with Python."),
    ("Lasith Mendis", "BSc in Computer Science", 7, "Security Engineer",
     ["Python", "Linux", "Docker", "AWS", "Git"], "Developed security automation tools."),
    ("Yasasini Kodituwakku", "BSc in Software Engineering", 4, "Software Developer",
     ["Python", "Django", "MySQL", "REST APIs", "JavaScript"], "Developed a Django customer portal."),
    ("Janith Nanayakkara", "BSc in Information Technology", 3, "Support Developer",
     ["Python", "MySQL", "Linux", "Git"], "Automated support workflows with Python."),
    ("Imasha Premachandra", "BSc in Computer Science", 5, "Machine Learning Engineer",
     ["Python", "TensorFlow", "SQL", "Git", "Docker"], "Deployed machine-learning prediction models."),
    ("Chanaka Peiris", "Diploma in IT", 2, "Technical Assistant",
     ["Python", "Excel", "SQL"], "Created Python reports from spreadsheet data."),
    ("Dinara Hewage", "BSc in Software Engineering", 3, "Frontend Developer",
     ["JavaScript", "React", "TypeScript", "CSS", "Git"], "Developed responsive React interfaces."),
    ("Rashmi Vithanage", "BSc in Information Technology", 4, "Database Developer",
     ["Python", "MySQL", "SQL", "Git"], "Maintained database scripts and reporting tools."),
    ("Nuwanika Senarath", "BSc in Computer Science", 6, "Platform Engineer",
     ["Python", "Django", "PostgreSQL", "REST APIs", "Kubernetes"], "Operated a Django application platform."),
    ("Shehan Udawatta", "BSc in Software Engineering", None, "Software Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Git"], "Built Django applications, with no employment duration listed."),
    ("Minoli Alwis", "BSc in Information Technology", 3, "Web Developer",
     None, "Worked on several web-development projects."),
    ("Aruna Kularatne", "Diploma in Computer Applications", None, "IT Developer",
     ["Java", "Spring Boot", "PostgreSQL", "Git"], "Developed Java applications."),
    ("Thilini Ranaweera", "BSc in Computer Science", 5, "Python Developer",
     ["Python", "Django", "MySQL", "REST APIs", "Docker", "Git"], "Built scalable services for a SaaS application."),
]


def build_generated_test_cases(profiles):
    required_skills = ["Python", "Django", "MySQL", "REST APIs"]
    cases = []

    for index, (name, education, experience, role, skills, project) in enumerate(profiles, start=11):
        if skills is None:
            skill_text = "Not provided"
            skill_list = []
        else:
            skill_text = ", ".join(skills)
            skill_list = skills

        if experience is None:
            experience_text = "Not specified"
        else:
            experience_text = f"{experience} years as a {role}."

        resume = f"""
Name: {name}

Education:
{education}

Experience:
{experience_text}

Skills:
{skill_text}.

Projects:
{project}
"""
        matched_skills = [skill for skill in required_skills if skill in skill_list]
        missing_skills = [skill for skill in required_skills if skill not in skill_list]
        additional_skills = [skill for skill in skill_list if skill not in required_skills]

        if experience is None or skills is None:
            recommendation = "INSUFFICIENT_INFORMATION"
        elif experience < 2 and matched_skills == required_skills:
            recommendation = "PARTIALLY_MATCHED"
        elif len(matched_skills) <= 1:
            recommendation = "NOT_MATCHED"
        elif len(missing_skills) == 0:
            recommendation = "MATCHED"
        else:
            recommendation = "PARTIALLY_MATCHED"

        cases.append({
            "id": f"TC{index:03d}",
            "resume": resume,
            "expected_output": {
                "candidate_name": name,
                "experience_years": experience,
                "matched_skills": matched_skills,
                "missing_skills": missing_skills,
                "additional_skills": additional_skills,
                "recommendation": recommendation
            }
        })

    return cases


test_cases.extend(build_generated_test_cases(generated_profiles))

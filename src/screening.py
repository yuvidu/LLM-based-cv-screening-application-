
import json

from src.ollama_client import generate_response


SCREENING_PROMPT = """
You are an HR resume screening assistant.

Evaluate the candidate's resume against the job description.

Rules:
1. Only use information explicitly provided in the resume.
2. Never invent qualifications, skills or experience.
3. Distinguish academic projects from professional experience.
4. Identify matched and missing required skills.
5. Provide evidence for your findings.
6. If information is missing, use null or an empty list.
7. Do not make assumptions.

JOB DESCRIPTION:
{job_description}

CANDIDATE RESUME:
{resume}

Return JSON with this exact structure:

{{
    "candidate_name": null,
    "education": null,
    "experience_years": null,
    "matched_skills": [],
    "missing_skills": [],
    "additional_skills": [],
    "recommendation": "MATCHED, PARTIALLY_MATCHED, NOT_MATCHED or INSUFFICIENT_INFORMATION",
    "evidence": [],
    "uncertainties": []
}}
"""


def screen_resume(resume, job_description):

    prompt = SCREENING_PROMPT.format(
        resume=resume,
        job_description=job_description
    )

    result = generate_response(prompt)

    try:
        parsed_output = json.loads(result["content"])
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON returned by model: {error}"
        ) from error

    result["parsed_output"] = parsed_output

    return result

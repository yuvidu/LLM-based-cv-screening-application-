
import json
import re
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from src.ollama_client import generate_response
from tests.test import test_cases, job_description



def create_prompt(resume, job_description):
    return f"""
You are an HR resume screening assistant.

Evaluate the candidate against the job description.

CANDIDATE RESUME:
{resume}

JOB DESCRIPTION:
{job_description}

Return ONLY valid JSON with these fields:

{{
    "candidate_name": "Candidate name",
    "experience_years": 2,
    "matched_skills": [],
    "missing_skills": [],
    "additional_skills": [],
    "recommendation": "MATCHED"
}}

Recommendation must be one of:
MATCHED
PARTIALLY_MATCHED
NOT_MATCHED
INSUFFICIENT_INFORMATION

Only use information supported by the resume.
Do not invent candidate information.
"""


def parse_model_output(content):
    # Remove Markdown JSON fences if the model produces them.
    content = content.strip()
    content = re.sub(r"^```json\s*", "", content)
    content = re.sub(r"^```\s*", "", content)
    content = re.sub(r"\s*```$", "", content)

    return json.loads(content)


def normalize_skills(skills):
    return {
        str(skill).strip().lower()
        for skill in skills
    }


results = []

# Skill-level evaluation totals
skill_tp = 0
skill_fp = 0
skill_fn = 0

print("Starting HR Resume Evaluation")
print("=" * 50)

for case in test_cases:

    case_id = case["id"]
    resume = case["resume"]
    expected = case["expected_output"]

    print(f"\nTesting {case_id}...")

    prompt = create_prompt(resume, job_description)

    try:
        # Send the CV and job description to Ollama
        response = generate_response(prompt)

        actual = parse_model_output(response["content"])

        expected_recommendation = expected["recommendation"]
        actual_recommendation = actual["recommendation"]

        # Compare expected and predicted skills
        expected_skills = normalize_skills(
            expected["matched_skills"]
        )

        actual_skills = normalize_skills(
            actual.get("matched_skills", [])
        )

        # True positives, false positives and false negatives
        tp = len(expected_skills & actual_skills)
        fp = len(actual_skills - expected_skills)
        fn = len(expected_skills - actual_skills)

        skill_tp += tp
        skill_fp += fp
        skill_fn += fn

        # Check recommendation
        recommendation_correct = (
            expected_recommendation == actual_recommendation
        )

        results.append({
            "test_case_id": case_id,
            "candidate_name": expected["candidate_name"],
            "expected_recommendation": expected_recommendation,
            "actual_recommendation": actual_recommendation,
            "recommendation_correct": recommendation_correct,
            "expected_skills": ", ".join(expected["matched_skills"]),
            "predicted_skills": ", ".join(
                actual.get("matched_skills", [])
            ),
            "skill_TP": tp,
            "skill_FP": fp,
            "skill_FN": fn,
            "latency_seconds": response.get("latency_seconds", 0)
        })

        print("Expected:", expected_recommendation)
        print("Predicted:", actual_recommendation)
        print("Correct:", recommendation_correct)

    except Exception as error:
        print(f"Error testing {case_id}: {error}")

        results.append({
            "test_case_id": case_id,
            "candidate_name": expected["candidate_name"],
            "expected_recommendation": expected["recommendation"],
            "actual_recommendation": "ERROR",
            "recommendation_correct": False,
            "expected_skills": ", ".join(expected["matched_skills"]),
            "predicted_skills": "",
            "skill_TP": 0,
            "skill_FP": 0,
            "skill_FN": 0,
            "latency_seconds": 0
        })


# Convert results into a DataFrame
df = pd.DataFrame(results)

# Exclude failed model calls from classification metrics
valid_results = df[df["actual_recommendation"] != "ERROR"]

y_true = valid_results["expected_recommendation"]
y_pred = valid_results["actual_recommendation"]

if len(valid_results) > 0:

    # Recommendation accuracy
    accuracy = accuracy_score(y_true, y_pred)

    # Macro metrics across all recommendation classes
    macro_precision = precision_score(
        y_true, y_pred, average="macro", zero_division=0
    )

    macro_recall = recall_score(
        y_true, y_pred, average="macro", zero_division=0
    )

    macro_f1 = f1_score(
        y_true, y_pred, average="macro", zero_division=0
    )

    # Treat MATCHED as the positive class.
    # Other recommendation labels are treated as negative.
    matched_recall = recall_score(
        (y_true == "MATCHED"),
        (y_pred == "MATCHED"),
        zero_division=0
    )

    # Skill-level metrics
    skill_precision = skill_tp / (skill_tp + skill_fp) if (
        skill_tp + skill_fp
    ) else 0

    skill_recall = skill_tp / (skill_tp + skill_fn) if (
        skill_tp + skill_fn
    ) else 0

    skill_f1 = (
        2 * skill_precision * skill_recall /
        (skill_precision + skill_recall)
        if (skill_precision + skill_recall) else 0
    )

    print("\n" + "=" * 50)
    print("EVALUATION RESULTS")
    print("=" * 50)

    print(f"Successful test cases: {len(valid_results)}")
    print(f"Failed test cases: {len(df) - len(valid_results)}")

    print(f"\nRecommendation Accuracy: {accuracy * 100:.2f}%")
    print(f"Macro Precision: {macro_precision * 100:.2f}%")
    print(f"Macro Recall: {macro_recall * 100:.2f}%")
    print(f"Macro F1 Score: {macro_f1 * 100:.2f}%")

    print(
        f"\nMATCHED Candidate Recall: "
        f"{matched_recall * 100:.2f}%"
    )

    print(f"\nSkill Precision: {skill_precision * 100:.2f}%")
    print(f"Skill Recall: {skill_recall * 100:.2f}%")
    print(f"Skill F1 Score: {skill_f1 * 100:.2f}%")

    print("\nClassification Report:")
    print(classification_report(
        y_true,
        y_pred,
        zero_division=0
    ))

    print("\nConfusion Matrix:")
    labels = [
        "MATCHED",
        "PARTIALLY_MATCHED",
        "NOT_MATCHED",
        "INSUFFICIENT_INFORMATION"
    ]

    print(confusion_matrix(
        y_true,
        y_pred,
        labels=labels
    ))

    # Save individual results
    df.to_csv(
        "results/evaluation_results.csv",
        index=False
    )

    print("\nResults saved to results/evaluation_results.csv")

else:
    print("\nNo successful test cases. Check your Ollama connection.")


from src.ollama_client import check_connection
from src.screening import screen_resume


def main():

    print("HR Resume Screening System")
    print("=" * 40)

    connected, message = check_connection()
    print(message)

    if not connected:
        return

    resume = """
    Name: John Perera

    Education:
    BSc in Information Technology

    Experience:
    2 years as a Junior Software Developer.

    Skills:
    Python, Django, MySQL, Git, REST APIs.

    Projects:
    Developed a student management system using Django.
    """

    job_description = """
    Position: Python Developer

    Requirements:
    - Python programming
    - Django framework
    - MySQL database
    - REST API development
    - Minimum 2 years of experience
    """

    print("\nScreening candidate...")

    result = screen_resume(
        resume,
        job_description
    )

    print("\nSCREENING RESULT")
    print("=" * 40)

    for key, value in result["parsed_output"].items():
        print(f"\n{key}: {value}")

    print("\nPERFORMANCE")
    print("=" * 40)

    print(f"Model: {result['model']}")
    print(f"Latency: {result['latency_seconds']} seconds")
    print(f"Prompt tokens: {result['prompt_tokens']}")
    print(f"Generated tokens: {result['generated_tokens']}")


if __name__ == "__main__":
    main()

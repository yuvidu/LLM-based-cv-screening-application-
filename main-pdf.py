
from src.ollama_client import check_connection
from src.screening import screen_resume
from src.pdf_reader import extract_text_from_pdf


def main():

    print("HR Resume Screening System")
    print("=" * 40)

    # Check Ollama connection
    connected, message = check_connection()
    print(message)

    if not connected:
        return

    # Candidate CV PDF path
    pdf_path = r"C:\Users\User\Desktop\cv-screening-app\cv-screening-app\sample_python_developer_cv.pdf"

    try:
        # Extract resume text
        print("\nExtracting CV text...")

        resume_text = extract_text_from_pdf(pdf_path)

        print("\nCV text extracted successfully!")
        print(f"Extracted characters: {len(resume_text)}")

        # Job description
        job_description = """
        Position: Python Developer

        Requirements:
        - Python programming
        - Django framework
        - MySQL database
        - REST API development
        - Minimum 2 years of experience
        """

        # Screen resume
        print("\nScreening candidate...")

        result = screen_resume(
            resume_text,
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

    except Exception as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()

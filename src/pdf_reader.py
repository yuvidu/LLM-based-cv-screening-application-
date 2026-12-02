
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF resume.
    """

    file_path = Path(pdf_path)

    # Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    # Check file extension
    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    # Read PDF
    reader = PdfReader(str(file_path))

    # Extract text from every page
    extracted_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_text.append(page_text)

    full_text = "\n".join(extracted_text).strip()

    # Check whether any text was extracted
    if not full_text:
        raise ValueError(
            "No text could be extracted. "
            "This PDF may be scanned or image-based."
        )

    return full_text

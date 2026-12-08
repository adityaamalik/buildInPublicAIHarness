from pypdf import PdfReader
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

ALLOWED_FOLDERS = {
    "candidates": PROJECT_ROOT / "candidates",
    "jobs": PROJECT_ROOT / "jobs"
}

def read_pdf(document_path: str) -> str:

    path = (PROJECT_ROOT / document_path).resolve()

    if path.parent not in ALLOWED_FOLDERS.values():
        raise ValueError("Access to this directory is not allowed.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed.")

    reader = PdfReader(path)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        extracted_pages.append(
            f"--- Page {page_number} ---\n{page.extract_text()}"
        )
    
    final_extracted_pdfs = "\n\n".join(extracted_pages)
    return f"Document: {document_path}\n\n{final_extracted_pdfs}"

def list_pdfs(directory_path: str) -> str:
    if directory_path not in ALLOWED_FOLDERS:
        raise ValueError("Directory access is not allowed.")

    directory = ALLOWED_FOLDERS[directory_path]

    if directory.is_symlink():
        raise ValueError("Symbolic link directories are not allowed.")
    list_of_pdfs = []
    for file in sorted(directory.glob("*.pdf")):
        if file.is_file() and not file.is_symlink():
            list_of_pdfs.append(str(file.relative_to(PROJECT_ROOT)))
    
    final_pdf_list = "\n\n".join(list_of_pdfs)
    return final_pdf_list
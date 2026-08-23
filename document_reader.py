import fitz
from docx import Document


def read_pdf(file):
    """Extract text from a PDF file."""

    text = ""

    pdf = fitz.open(
        stream=file.read(),
        filetype="pdf"
    )

    for page in pdf:
        page_text = page.get_text()

        if page_text:
            text += page_text + "\n"

    pdf.close()

    return text


def read_docx(file):
    """Extract text from a DOCX file."""

    document = Document(file)

    text = []

    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            text.append(paragraph.text.strip())

    return "\n".join(text)


def extract_text(file):
    """Detect file type and extract text."""

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return read_pdf(file)

    if filename.endswith(".docx"):
        return read_docx(file)

    raise ValueError(
        "Only PDF and DOCX files are supported."
    )
from docx import Document
import PyPDF2

def count_words_in_text(text):
    words = text.split()
    return len(words)

def read_txt(file):
    return file.read().decode("utf-8")

def read_docx(file):
    doc = Document(file)
    full_text = ""
    for para in doc.paragraphs:
        full_text += para.text + " "
    return full_text

def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + " "
    return text

def read_any_file(file, filename):
    if filename.endswith(".txt"):
        return read_txt(file)
    elif filename.endswith(".docx"):
        return read_docx(file)
    elif filename.endswith(".pdf"):
        return read_pdf(file)
    else:
        return None

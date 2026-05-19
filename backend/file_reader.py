import tempfile

import docx
import pdfplumber


def read_file(uploaded_file):
    file_name = uploaded_file.name.lower()

    uploaded_file.seek(0)

    # reading pdf file
    if file_name.endswith(".pdf"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp.flush()

            with pdfplumber.open(tmp.name) as pdf:
                text = []
                for page in pdf.pages:
                    content = page.extract_text()
                    if content:
                        text.append(content)
                return "\n".join(text)

    # reading docx file
    elif file_name.endswith(".docx"):
        doc = docx.Document(uploaded_file)
        all_text = []
        for p in doc.paragraphs:
            all_text.append(p.text)
        return "\n".join(all_text)

    # normal text file
    return uploaded_file.read().decode("utf-8")


def process_files(resume_file, jd_file):
    resume_text = read_file(resume_file)
    jd_text = read_file(jd_file)
    return resume_text, jd_text

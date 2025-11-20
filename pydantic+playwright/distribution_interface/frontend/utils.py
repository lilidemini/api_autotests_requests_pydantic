import re
import zipfile

from pathlib import Path

import pypdf


def format_str_to_backend_style(text: str) -> object:
    return re.sub(r"(«|»)", '"', text).replace(" ", " ")


def parse_pdf_file(file):
    reader = pypdf.PdfReader(file)
    return "".join(page.extract_text() for page in reader.pages)


def read_from_pdf(path):
    with Path(path).open("rb") as file:
        return parse_pdf_file(file)


def read_from_zip(path):
    files = []
    with zipfile.ZipFile(path, "r") as zip_ref:
        for file in zip_ref.filelist:
            with zip_ref.open(file.filename, "r") as pdf_file:
                files.append(parse_pdf_file(pdf_file))
    return files

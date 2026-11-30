
from pathlib import Path
import pymupdf
import pandas as pd


def load_pdf(file_path):
    """Extract text from a PDF file."""
    documents = []

    pdf = pymupdf.open(file_path)

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text("text").strip()

        if text:
            documents.append({
                "text": text,
                "metadata": {
                    "filename": Path(file_path).name,
                    "file_type": "pdf",
                    "page_number": page_number
                }
            })

    pdf.close()
    return documents


def load_txt(file_path):
    """Extract text from a TXT file."""
    text = Path(file_path).read_text(encoding="utf-8")

    if not text.strip():
        return []

    return [{
        "text": text,
        "metadata": {
            "filename": Path(file_path).name,
            "file_type": "txt",
            "page_number": None
        }
    }]


def load_csv(file_path):
    """Extract CSV data as readable text."""
    dataframe = pd.read_csv(file_path)

    documents = []

    for index, row in dataframe.iterrows():
        row_text = ", ".join(
            f"{column}: {value}"
            for column, value in row.items()
        )

        documents.append({
            "text": row_text,
            "metadata": {
                "filename": Path(file_path).name,
                "file_type": "csv",
                "row_number": int(index) + 1
            }
        })

    return documents


def load_document(file_path):
    """Automatically identify and load supported files."""
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    elif extension == ".csv":
        return load_csv(file_path)

    else:
        raise ValueError("Unsupported file format!")

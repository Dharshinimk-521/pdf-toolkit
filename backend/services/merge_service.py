import fitz  # PyMuPDF
from utils.file_handler import new_output_path


def merge_pdfs(file_paths: list[str]) -> str:
    # file_paths: list of temp file paths, in the exact order the client wants them merged
    merged_doc = fitz.open()  # start with an empty PDF

    for path in file_paths:
        with fitz.open(path) as src:
            # insert_pdf copies every page from src into merged_doc, preserving formatting
            merged_doc.insert_pdf(src)

    output_path = new_output_path(suffix=".pdf")
    merged_doc.save(output_path)
    
    merged_doc.close()

    return output_path
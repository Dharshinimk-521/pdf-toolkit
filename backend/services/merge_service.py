<<<<<<< HEAD
import fitz
from fastapi import HTTPException
from utils.file_handler import new_output_path

#split pdf
def split_pdf(input_path:str,start_page:int,end_page:int)->str:
    with fitz.open(input_path) as doc:
        tot_pages=doc.page_count
        if start_page <1 or end_page>tot_pages or start_page>end_page:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid page range. This PDF has {tot_pages} pages."
            )
        # Convert to 0-indexed for PyMuPDF's internal AP
        new_doc=fitz.open()
        new_doc.insert_pdf()
=======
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
>>>>>>> 67ae4aa3c815a8f646ca8948274517c13cce4332

import fitz  # PyMuPDF
from fastapi import HTTPException
from utils.file_handler import new_output_path

#split pdf
def split_pdf(input_path:str,start_page:int,end_page:int)->str:
    # start_page/end_page are 1-indexed and inclusive, matching what a normal user expects
    with fitz.open(input_path) as doc:
        tot_pages=doc.page_count
        if start_page<1 or end_page>tot_pages or start_page>end_page:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid page range . This has {tot_pages} pages."
                
            )
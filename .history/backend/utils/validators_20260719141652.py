import os
from fastapi import UploadFile, HTTPException
from config import ALLOWED_PDF_EXTENSIONS, MAX_FILE_SIZE_BYTES


def validate_pdf_extension(filename: str) -> None:
    # Check the file extension matches .pdf - cheap first line of defense
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_PDF_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"'{filename}' is not a PDF file")


def validate_pdf_header(file_bytes: bytes) -> None:
    # Real PDFs start with this header - catches renamed/fake .pdf files
    if not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="File is not a valid PDF (bad header)")


def validate_file_size(file_bytes: bytes) -> None:
    # Reject anything over our configured limit to avoid abuse / server strain
    if len(file_bytes) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds the 25MB size limit")


async def read_and_validate_pdf(upload_file: UploadFile) -> bytes:
    # One-stop check: extension, size, and real PDF content - used by every PDF-input route
    validate_pdf_extension(upload_file.filename)
    file_bytes = await upload_file.read()
    validate_file_size(file_bytes)
    validate_pdf_header(file_bytes)
    return file_bytes
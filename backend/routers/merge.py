from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from utils.validators import read_and_validate_pdf
from utils.file_handler import save_temp_file
from services.merge_service import merge_pdfs

router = APIRouter()


@router.post("/merge")
async def merge_endpoint(files: list[UploadFile] = File(...)):
    # files arrive in the order the client uploaded/arranged them - that order is preserved
    saved_paths = []

    for upload in files:
        file_bytes = await read_and_validate_pdf(upload)
        saved_paths.append(save_temp_file(file_bytes))

    output_path = merge_pdfs(saved_paths)

    return FileResponse(output_path, filename="merged.pdf", media_type="application/pdf")
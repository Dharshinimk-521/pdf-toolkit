from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from utils.validators import read_and_validate_pdf
from utils.file_handler import save_temp_file
from services.compress_service import compress_pdf

router = APIRouter()


@router.post("/compress")
async def compress_endpoint(file: UploadFile = File(...)):
    file_bytes = await read_and_validate_pdf(file)
    input_path = save_temp_file(file_bytes)

    output_path = compress_pdf(input_path)

    return FileResponse(output_path, filename="compressed.pdf", media_type="application/pdf")
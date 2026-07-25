from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
from utils.validators import read_and_validate_pdf
from utils.file_handler import save_temp_file
from services.watermark_service import watermark_pdf

router = APIRouter()


@router.post("/watermark")
async def watermark_endpoint(
    file: UploadFile = File(...),
    text: str = Form(...),
):
    file_bytes = await read_and_validate_pdf(file)
    input_path = save_temp_file(file_bytes)

    output_path = watermark_pdf(input_path, text)

    return FileResponse(output_path, filename="watermarked.pdf", media_type="application/pdf")
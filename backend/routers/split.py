from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
from utils.validators import read_and_validate_pdf
from utils.file_handler import save_temp_file
from services.split_service import split_pdf

router = APIRouter()


@router.post("/split")
async def split_endpoint(
    file: UploadFile = File(...),
    start_page: int = Form(...),
    end_page: int = Form(...),
):
    file_bytes = await read_and_validate_pdf(file)
    input_path = save_temp_file(file_bytes)

    output_path = split_pdf(input_path, start_page, end_page)

    return FileResponse(output_path, filename="split.pdf", media_type="application/pdf")
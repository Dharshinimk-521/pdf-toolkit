import json
from fastapi import APIRouter, Form, HTTPException
from fastapi.responses import FileResponse
from services.invoice_service import generate_invoice

router = APIRouter()


@router.post("/invoice")
async def invoice_endpoint(
    business_name: str = Form(...),
    business_address: str = Form(...),
    client_name: str = Form(...),
    client_address: str = Form(...),
    invoice_number: str = Form(...),
    due_date: str = Form(...),
    tax_percent: float = Form(0.0),
    items_json: str = Form(...),  # frontend sends line items as a JSON string, e.g. '[{"description":"Design work","qty":2,"unit_price":50}]'
):
    try:
        items = json.loads(items_json)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="items_json is not valid JSON")

    if not items:
        raise HTTPException(status_code=400, detail="At least one line item is required")

    output_path = generate_invoice(
        business_name=business_name,
        business_address=business_address,
        client_name=client_name,
        client_address=client_address,
        invoice_number=invoice_number,
        due_date=due_date,
        items=items,
        tax_percent=tax_percent,
    )

    return FileResponse(output_path, filename=f"invoice_{invoice_number}.pdf", media_type="application/pdf")
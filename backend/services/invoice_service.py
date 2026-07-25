from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from utils.file_handler import new_output_path


def generate_invoice(
    business_name: str,
    business_address: str,
    client_name: str,
    client_address: str,
    invoice_number: str,
    due_date: str,
    items: list[dict],   # each item: {"description": str, "qty": float, "unit_price": float}
    tax_percent: float = 0.0,
) -> str:
    output_path = new_output_path(suffix=".pdf")
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=20 * mm, bottomMargin=20 * mm)
    styles = getSampleStyleSheet()
    elements = []

    # --- Header: business info + invoice metadata ---
    elements.append(Paragraph(f"<b>{business_name}</b>", styles["Title"]))
    elements.append(Paragraph(business_address, styles["Normal"]))
    elements.append(Spacer(1, 10 * mm))
    elements.append(Paragraph(f"<b>Invoice #:</b> {invoice_number}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Due Date:</b> {due_date}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Bill To:</b> {client_name}, {client_address}", styles["Normal"]))
    elements.append(Spacer(1, 8 * mm))

    # --- Line items table ---
    table_data = [["Description", "Qty", "Unit Price", "Line Total"]]
    subtotal = 0.0

    for item in items:
        line_total = item["qty"] * item["unit_price"]
        subtotal += line_total
        table_data.append([
            item["description"],
            str(item["qty"]),
            f"${item['unit_price']:.2f}",
            f"${line_total:.2f}",
        ])

    tax_amount = subtotal * (tax_percent / 100)
    grand_total = subtotal + tax_amount

    table_data.append(["", "", "Subtotal", f"${subtotal:.2f}"])
    table_data.append(["", "", f"Tax ({tax_percent}%)", f"${tax_amount:.2f}"])
    table_data.append(["", "", "Total", f"${grand_total:.2f}"])

    items_table = Table(table_data, colWidths=[80 * mm, 20 * mm, 35 * mm, 35 * mm])
    items_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2b2b2b")),  # header row
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -4), 0.5, colors.grey),                 # grid only over item rows
        ("FONTNAME", (2, -1), (-1, -1), "Helvetica-Bold"),            # bold the grand total row
        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ]))

    elements.append(items_table)

    doc.build(elements)
    return output_path
import math
import fitz  
from utils.file_handler import new_output_path


def watermark_pdf(input_path: str, text: str) -> str:
    with fitz.open(input_path) as doc:
        for page in doc:
            rect = page.rect
            center = fitz.Point(rect.width / 2, rect.height / 2)

            # insert_textbox only allows 90-degree rotation steps, so for a true
            # diagonal (45-degree) watermark we build our own rotation matrix
            # and apply it via the "morph" parameter (pivot point + matrix).
            angle_radians = math.radians(45)
            rotation_matrix = fitz.Matrix(math.cos(angle_radians), math.sin(angle_radians),
                                           -math.sin(angle_radians), math.cos(angle_radians),
                                           0, 0)

            page.insert_text(
                (center.x - 100, center.y),   # rough starting point, offset to visually center
                text,
                fontsize=40,
                fontname="helv",
                color=(0.5, 0.5, 0.5),
                fill_opacity=0.3,             # semi-transparent so it doesn't block content
                morph=(center, rotation_matrix),  # rotates the text around the page center
            )

        output_path = new_output_path(suffix=".pdf")
        doc.save(output_path)

    return output_path
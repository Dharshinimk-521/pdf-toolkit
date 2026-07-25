import fitz  # PyMuPDF
from utils.file_handler import new_output_path

# Max width/height (in pixels) we allow embedded images to keep - bigger ones get downsampled
MAX_IMAGE_DIMENSION = 1200


def _downsample_images(doc: "fitz.Document") -> None:
    # Walks every page, finds oversized embedded images, and shrinks them in place
    for page_index in range(doc.page_count):
        page = doc[page_index]
        for img in page.get_images(full=True):
            xref = img[0]
            base_image = doc.extract_image(xref)
            width, height = base_image["width"], base_image["height"]

            if width > MAX_IMAGE_DIMENSION or height > MAX_IMAGE_DIMENSION:
                pix = fitz.Pixmap(doc, xref)
                # Scale factor to bring the longest side down to MAX_IMAGE_DIMENSION
                scale = MAX_IMAGE_DIMENSION / max(width, height)
                small_pix = fitz.Pixmap(pix, 0) if pix.alpha else pix
                matrix = fitz.Matrix(scale, scale)
                resized = fitz.Pixmap(small_pix, matrix)
                doc.update_stream(xref, resized.tobytes("jpeg"))


def compress_pdf(input_path: str) -> str:
    with fitz.open(input_path) as doc:
        _downsample_images(doc)

        output_path = new_output_path(suffix=".pdf")
        # garbage=4 strips unused/duplicate objects, deflate compresses streams
        doc.save(output_path, garbage=4, deflate=True, clean=True)

    return output_path
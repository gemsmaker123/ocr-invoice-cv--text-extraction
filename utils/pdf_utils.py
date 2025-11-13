from pdf2image import convert_from_path
import tempfile
import sys

if sys.platform.startswith("win"):
    POPPLER_PATH = r"C:\Users\mahmo\Downloads\Release-25.07.0-0\poppler-25.07.0\Library\bin"
else:
    POPPLER_PATH = None

def convert_pdf_to_image(pdf_path: str) -> list[str]:
    images = convert_from_path(pdf_path, dpi=300, poppler_path=POPPLER_PATH)
    image_paths = []
    for i, img in enumerate(images):
        temp_img = tempfile.NamedTemporaryFile(delete=False, suffix=f"_{i}.jpg")
        img.save(temp_img.name, "JPEG", quality=95)
        image_paths.append(temp_img.name)
    return image_paths

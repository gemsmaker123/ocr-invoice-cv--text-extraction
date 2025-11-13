from fastapi import APIRouter, UploadFile, File
import tempfile, json
from utils.pdf_utils import convert_pdf_to_image
from utils.encode_utils import encode_image_to_base64
from services.groq_client import call_groq_vlm

router = APIRouter(prefix="/extract")

@router.post("/{file_type}")
async def extract_data(file_type: str, file: UploadFile = File(...)):
    try:
        suffix = f".{file.filename.split('.')[-1]}"
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
        tmp.write(await file.read())
        tmp.close()

        if file.filename.lower().endswith(".pdf"):
            image_paths = convert_pdf_to_image(tmp.name)
            image_path = image_paths[0]
        else:
            image_path = tmp.name

        image_b64 = encode_image_to_base64(image_path)

        # بناء الـ Prompt
        if file_type == "cv":
            prompt = "Extract CV data as valid JSON."
        elif file_type == "invoice":
            prompt = """Extract invoice as JSON (do not translate Arabic)."""
        else:
            return {"status": "error", "details": "Invalid file type."}

        result_text = call_groq_vlm(image_b64, prompt)

        try:
            result_json = json.loads(result_text)
            return {"status": "success", "result": result_json}
        except json.JSONDecodeError:
            return {"status": "error", "details": "Invalid JSON output"}

    except Exception as e:
        return {"status": "error", "details": str(e)}

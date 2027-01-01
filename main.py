"""
Vibe hairstyle transformation API scaffold.

This endpoint validates/uploads the image and defines the provider boundary.
Implement transform_with_provider() with an image-editing AI provider before
production. Keep all provider API keys in server environment variables.
"""
import os
import uuid
from pathlib import Path
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Vibe Hair AI API", version="0.1.0")
OUTPUT_DIR = Path(os.getenv("VIBE_OUTPUT_DIR", "generated"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/generated", StaticFiles(directory=str(OUTPUT_DIR)), name="generated")

ALLOWED = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 10 * 1024 * 1024

@app.get("/health")
async def health():
    return {"status": "ok"}

async def transform_with_provider(image_bytes: bytes, style: str) -> bytes:
    """
    TODO: Call your chosen image-editing model here.
    Requirements:
    - preserve the subject's face/identity and scene;
    - modify hair only, following the requested style;
    - return generated image bytes;
    - do not log or retain uploaded portraits unnecessarily.
    """
    raise NotImplementedError("Configure an image-editing AI provider.")

@app.post("/v1/hairstyle/transform")
async def transform(photo: UploadFile = File(...), style: str = Form(...)):
    if photo.content_type not in ALLOWED:
        raise HTTPException(415, "Upload a JPG, PNG, or WebP image.")
    data = await photo.read()
    if not data or len(data) > MAX_BYTES:
        raise HTTPException(413, "Photo must be under 10 MB.")
    allowed_styles = {
            "Long straight hair", "Short hair", "Curtain bangs", "Wavy hair",
            "Hair color change", "Curly hair", "Bob cut", "Layered haircut",
            "Asymmetrical cut"
        }
    if style not in allowed_styles:
        raise HTTPException(400, "Unsupported hairstyle.")
    try:
        output = await transform_with_provider(data, style)
    except NotImplementedError:
        raise HTTPException(503, "AI provider is not configured yet.")
    filename = f"{uuid.uuid4().hex}.jpg"
    (OUTPUT_DIR / filename).write_bytes(output)
    base = os.getenv("PUBLIC_BASE_URL", "").rstrip("/")
    if not base:
        raise HTTPException(500, "Set PUBLIC_BASE_URL on the server.")
    return {"status": "success", "imageUrl": f"{base}/generated/{filename}"}

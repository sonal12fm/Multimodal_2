from pathlib import Path
from typing import Dict, Any
from PIL import Image
import io
import base64
from .gcloud_client import generate_text, generate_image, interpret_image
import logging

logger = logging.getLogger(__name__)

def pil_image_to_base64(img: Image.Image, fmt='PNG') -> str:
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    encoded = base64.b64encode(buf.getvalue()).decode('utf-8')
    return encoded

def base64_to_pil_image(b64: str) -> Image.Image:
    data = base64.b64decode(b64)
    return Image.open(io.BytesIO(data))

def handle_image_input(image_path: str, instructions: str = 'Describe the image and extract useful facts.') -> Dict[str, Any]:
    """Load an image from disk, send to the multimodal model for interpretation, and return structured result."""
    p = Path(image_path)
    if not p.exists():
        raise FileNotFoundError('Image not found: %s' % image_path)
    img = Image.open(p).convert('RGB')
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    img_bytes = buf.getvalue()
    # Call multimodal API (placeholder)
    result = interpret_image(img_bytes, instructions)
    return {'interpretation': result, 'image_path': image_path}

def generate_visual_and_text(prompt: str, image_style: str = 'photorealistic') -> Dict[str, Any]:
    """Ask the model to generate both an image and a complementary text response."""
    # Generate text answer first (contextual)
    text_resp = generate_text(prompt)
    # Then ask an image model to generate an image prompt + image
    image_prompt = f"{prompt} -- style: {image_style}"
    img_resp = generate_image(image_prompt)
    return {'text': text_resp, 'image': img_resp}

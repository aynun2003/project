import requests
import os
from dotenv import load_dotenv

load_dotenv()

HF_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
HF_API_KEY = os.getenv("HF_API")

def generate_image(prompt: str):
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    response = requests.post(
        HF_URL,
        headers=headers,
        json={"inputs": prompt},
        timeout=120
    )
    return response.content

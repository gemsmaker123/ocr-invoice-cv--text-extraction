import requests
import json
from config import GROQ_API_KEY

def call_groq_vlm(image_b64: str, prompt_text: str):
    payload = {
        "model": "meta-llama/llama-4-scout-17b-16e-instruct",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"{prompt_text}\nReturn ONLY JSON."},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}},
                ],
            }
        ],
        "temperature": 0.3,
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload,
    )

    if response.status_code != 200:
        return f"[ERROR]: {response.text}"

    data = response.json()
    content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
    start, end = content.find("{"), content.rfind("}") + 1
    return content[start:end] if start != -1 else content

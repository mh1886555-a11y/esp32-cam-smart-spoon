
import os
import base64
from openai import OpenAI

token = os.getenv("HF_TOKEN")

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=token
)

with open("phone_photo.jpg", "rb") as image:
    photo = base64.b64encode(image.read()).decode("utf-8")

print("Sending food image to AI...")

result = client.chat.completions.create(
    model="Qwen/Qwen2.5-VL-3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Describe the food in this image in Egyptian Arabic. Identify visible ingredients and their approximate positions. Do not guess if uncertain."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "data:image/jpeg;base64," + photo
                    }
                }
            ]
        }
    ],
    max_tokens=300
)

print("\nAI RESULT:")
print(result.choices[0].message.content)

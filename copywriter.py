import requests

from dotenv import load_dotenv
import os

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def generate_copy(product_name, platform, tone):
    url = "https://openrouter.ai/api/v1/chat/completions"

    prompt = f"""
    Write a {tone} {platform} caption about {product_name}.
    Return ONLY the caption.
    Keep it under 30 words.
    """

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek/deepseek-chat-v3-0324",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        return f"Error {response.status_code}: {response.text}"


print("✏️ AI COPYWRITER")

product = input("Product: ")

print("\nChoose Platform:")
print("1. Instagram")
print("2. LinkedIn")
print("3. X (Twitter)")
print("4. Facebook")

choice = input("Enter option (1-4): ")

platforms = {
    "1": "Instagram",
    "2": "LinkedIn",
    "3": "X (Twitter)",
    "4": "Facebook"
}

platform = platforms.get(choice, "Instagram")

tone = input("Tone (funny/professional/casual): ")

result = generate_copy(product, platform, tone)

print("\n" + "=" * 50)
print(result)
print("=" * 50)
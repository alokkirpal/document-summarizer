import os
from dotenv import load_dotenv
import openai

load_dotenv()
client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Test API call
try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Say hello!"}],
        max_tokens=10
    )
    print("✅ API key works!")
    print("Response:", response.choices[0].message.content)
except Exception as e:
    print("❌ API key issue:", e)
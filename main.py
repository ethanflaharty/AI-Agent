import os
from dotenv import load_dotenv
from google import genai

client = genai.Client(api_key="GEMINI_API_KEY")

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
print("API key from env:", repr(api_key))
if not api_key:
    raise RuntimeError("GEMINI_API_KEY environment variable not set")

response = client.models.generate_content(
    model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
)
print(response.text)

def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()

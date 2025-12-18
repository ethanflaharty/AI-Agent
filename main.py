import os
from dotenv import load_dotenv
from google import genai

client = genai.Client(api_key="Gemini_API_Key")

load_dotenv()
api_key = os.environ.get("Gemini_API_Key")
if api_key == None:
    raise RuntimeError("API_Key wasn't found")

response = client.models.generate_content(
    model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
)
print(response.text)

def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()

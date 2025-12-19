import os
from dotenv import load_dotenv
from google import genai

client = genai.Client(api_key="AIzaSyBcptPb47uMst25UKgAA9i4YMOXUlKoMsA")

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY environment variable not set")

response = client.models.generate_content(
    model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
)
if not response.usage_metadata:
    raise RuntimeError("Gemini API response appears to be malformed")
print("Promopt tokens:", response.usage_metadata.prompt_token_count)
print("Response tokens:", response.usage_metadata.candidates_token_count)
print(response.text)

def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()

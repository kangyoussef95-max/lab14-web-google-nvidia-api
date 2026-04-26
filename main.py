from google import genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# The client gets the API key from the environment variable `GOOGLE_API_KEY`.
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)


# Generate content with the Gemini 3 Flash Preview model.
response = client.models.generate_content(
    model="gemini-3-flash-preview",
  	contents="Imagine a dialog between a human and a snarky AI - 5 interactions. Innteractions are 3 sentences maximum."
)


print(response.text)

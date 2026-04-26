import os

# We are importing Google's GenAI module, which is a locally installed python library.
# That library is what will connect your application to their genai web api on their servers. 
# It provides higher level function and utilities.
# Documentation:
# https://googleapis.github.io/python-genai/
from google import genai

# Helper library to load environment variables from a .env file into the process's environment.
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# The client gets the API key from the environment variable `GOOGLE_API_KEY`.
api_key = os.getenv("GOOGLE_API_KEY")

# We create a client object that will be used to interact with the GenAI API.
client = genai.Client(api_key=api_key)


# Generate content with the Gemini 3 Flash Preview model.
response = client.models.generate_content(
    model="gemini-3-flash-preview",
  	contents="Imagine a dialog between a human and a snarky AI - 5 interactions. Innteractions are 3 sentences maximum."
)

# The response is a Python object that contains the generated content and metadata.
print(response.text)

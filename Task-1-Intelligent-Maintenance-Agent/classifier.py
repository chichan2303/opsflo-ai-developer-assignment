
import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompt import create_classification_prompt
from models import ClassificationResult


# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")


# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def classify_complaint(complaint):

    prompt = create_classification_prompt(complaint)

    # Retry Gemini request up to 3 times
    for attempt in range(3):

        try:
            print(f"Gemini API attempt {attempt + 1}/3...")

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

            # Check whether Gemini returned a response
            if not response.text:
                raise ValueError("Gemini returned an empty response")

            # Convert JSON response into Python dictionary
            result = json.loads(response.text)

            # Normalize category and priority
            result["category"] = result["category"].capitalize()
            result["priority"] = result["priority"].capitalize()

            # Validate response using Pydantic
            validated_result = ClassificationResult(**result)

            return validated_result

        except Exception as e:

            print(f"Classification attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                print("Retrying after 3 seconds...")
                time.sleep(3)

            else:
                print("All Gemini attempts failed.")
                return None

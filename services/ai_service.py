import json
import mimetypes
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from services.prompt import PRODUCT_EXTRACTION_PROMPT

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# -----------------------------
# Analyze Product Image
# -----------------------------
def analyze_product(image_path: str):
    """
    Analyze a product image using Gemini Vision
    and return structured JSON.
    """

    # Detect image MIME type automatically
    mime_type = mimetypes.guess_type(image_path)[0]

    if mime_type is None:
        mime_type = "image/jpeg"

    # Read image bytes
    with open(image_path, "rb") as image_file:
        image_bytes = image_file.read()

    # Send prompt + image to Gemini
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=[
            PRODUCT_EXTRACTION_PROMPT,
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type,
            ),
        ],
    )

    # Extract response text
    text = response.text.strip()

    # Remove Markdown if Gemini returns it
    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    # Extract only JSON
    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise Exception(
            f"Gemini did not return valid JSON.\n\nResponse:\n{text}"
        )

    json_text = text[start:end + 1]

    # Convert JSON string to Python dictionary
    return json.loads(json_text)
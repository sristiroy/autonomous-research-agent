
import os
import json
import time
from dotenv import load_dotenv
from google import genai

# Load private environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. "
        "Please configure your .env file."
    )

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_text(prompt, system_prompt=None, retries=2):
    """
    Generate text using Gemini Interactions API.
    """

    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    if system_prompt is None:
        system_prompt = (
            "You are an intelligent research assistant. "
            "Follow instructions carefully and provide "
            "accurate, structured responses."
        )

    last_error = None

    for attempt in range(retries + 1):
        try:
            response = client.interactions.create(
                model=MODEL_NAME,
                input=prompt,
                system_instruction=system_prompt
            )

            output = response.output_text

            if not output:
                raise RuntimeError("Gemini returned an empty response.")

            return output.strip()

        except Exception as error:
            last_error = error
            print(
                f"Gemini request failed "
                f"(attempt {attempt + 1}/{retries + 1}): {error}"
            )

            if attempt < retries:
                time.sleep(3 * (attempt + 1))

    raise RuntimeError(
        f"Gemini request unsuccessful: {last_error}"
    )


def generate_json(prompt, system_prompt=None):
    """
    Generate and parse a JSON response.
    """

    instruction = (
        "Return only valid JSON. "
        "Do not include Markdown code fences. "
        "Follow the requested JSON structure exactly."
    )

    if system_prompt:
        instruction += " " + system_prompt

    response = generate_text(
        prompt=prompt,
        system_prompt=instruction
    )

    # Parse JSON
    try:
        return json.loads(response)

    except json.JSONDecodeError:
        # Try extracting a JSON object
        start = response.find("{")
        end = response.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(
                "Gemini did not return a JSON object."
            )

        return json.loads(response[start:end + 1])


def test_connection():
    """
    Test the Gemini connection.
    """

    print("Testing Gemini connection...")
    print("Selected model:", MODEL_NAME)

    result = generate_text(
        "Reply with exactly: Gemini connection successful."
    )

    print("\nGemini response:")
    print(result)

    return result


if __name__ == "__main__":
    test_connection()

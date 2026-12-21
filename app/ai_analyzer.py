import os
import json
from google import genai


def analyze_anomalies(data):

    if not data["anomalies"]:
        return "No infrastructure anomalies detected."

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("Gemini API key is missing")

    prompt = f"""
    You are a cloud infrastructure monitoring assistant.

    Analyze these detected infrastructure anomalies:

    {json.dumps(data, indent=2)}

    Provide:
    1. A summary of the problems.
    2. Possible causes.
    3. Recommended troubleshooting steps.
    4. Priority of each issue.

    Do not invent information.
    Clearly distinguish observations from possible causes.
    Recommend safe diagnostic steps before making changes.
    Keep the response concise.
    """

    with genai.Client(api_key=api_key) as client:

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("AI returned no analysis")

        return response.text
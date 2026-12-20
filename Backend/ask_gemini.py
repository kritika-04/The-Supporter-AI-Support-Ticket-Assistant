import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
import os
import time

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

load_dotenv(dotenv_path=env_path)

def ask_gemini(prompt, system_instruction):
    try:
        client = genai.Client(api_key=API_KEY)
        start_time=time.perf_counter()
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",  # Force pure JSON output
                temperature=0.1,  # Low temperature for deterministic classification
            ),
        )
        # latency = time.perf_counter() - start_time

        # # Calculate cost from usage metadata
        # usage = response.usage_metadata
        # cost = (usage.prompt_token_count * (0.075 / 1_000_000)) + (
        # usage.candidates_token_count * (0.30 / 1_000_000)
        # )

        # return {
        # "text": response.text,
        # "latency": round(latency, 3),
        # "cost_usd": round(cost, 6),
        # }
        return response.text
    except Exception as e:
        print("Gemini API error:", str(e))
        return None




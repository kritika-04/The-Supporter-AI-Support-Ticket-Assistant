import glob
import json
import os
import time
from google import genai
from google.genai import types
import ask_gemini
# 1. Initialize Gemini Client (reads GEMINI_API_KEY from environment)
client = genai.Client()


# 2. Function to load all module text files directly
def load_all_module_docs(modules_dir="data/modules"):
    module_docs = {}
    filepaths = glob.glob(os.path.join(modules_dir, "*.txt"))

    for filepath in filepaths:
        module_name = os.path.basename(filepath).replace(".txt", "")
        with open(filepath, "r", encoding="utf-8") as f:
            module_docs[module_name] = f.read().strip()

    return module_docs


# 3. Classifier function passing raw docs into system prompt
def classify_ticket(ticket_subject, ticket_description):
    start_time = time.perf_counter()

    # Load raw module content
    module_docs = load_all_module_docs()

    # Format all raw module contents directly into text block
    raw_modules_text = "\n\n".join(
        [
            f"=== MODULE: {name.upper()} ===\n{content}"
            for name, content in module_docs.items()
        ]
    )

    # Build system prompt with full module context
    system_instruction = f"""
You are an expert ERP Support Assistant.
Analyze the incoming ticket and classify it into JSON format.

MODULE REFERENCE DOCUMENTS (Use these to identify the module):
{raw_modules_text}

EVALUATION RULES:
- module (string): Must be exactly one of ["finance", "inventory", "sales", "procurement", "hr_payroll"].
- If you cannot confidently determine the module, set module to "others".
OUTPUT FORMAT:
Return ONLY a valid JSON object with no markdown backticks, no extra text:
{{
  "module": "string" ("finance" | "inventory" | "sales" | "procurement" | "hr_payroll" | "others")
}}
"""

    prompt = f"Subject: {ticket_subject}\nDescription: {ticket_description}"

    # Call Gemini 1.5 Flash with native JSON output mode
    # response = client.models.generate_content(
    #     model="gemini-1.5-flash",
    #     contents=prompt,
    #     config=types.GenerateContentConfig(
    #         system_instruction=system_instruction,
    #         response_mime_type="application/json",
    #         temperature=0.1,  # Low temperature for consistent classification
    #     ),
    # )
    # response,latency,cost=ask_gemini.ask_gemini(prompt, system_instruction)
    response = ask_gemini.ask_gemini(prompt, system_instruction)
    # if result:
    #     response = result["text"]
    #     latency = result["latency"]
    #     cost = result["cost_usd"]
    # print(type(response))
    response_json = json.loads(response)
    latency = time.perf_counter() - start_time
    return response_json


# sample_subject = "Tax calculation failing on posting invoice"
# sample_description = (
#         "When posting invoice #9021 in Finance, tax computes 5% instead of 18%"
#     )

# result_json = classify_ticket(
#         sample_subject, sample_description
#     )

# # print(f"⏱️ Execution Latency: {processing_time:.3f} seconds\n")
# print("🤖 Output JSON:")
# print(result_json)

# print(load_all_module_docs())
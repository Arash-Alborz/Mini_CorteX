from openai import OpenAI
from dotenv import load_dotenv
import os

# env vari
load_dotenv()

client = OpenAI()

# promp
PROMPT_TEMPLATE = """
You are an AI assistant helping factory floor managers understand inspection results.

Inspection Result:
{inspection_result}

Write a short, clear explanation in plain English describing:
- what was detected
- the defect type
- what action should be taken based on the confidence.

Write it as a single concise paragraph (not bullet points).
Avoid technical jargon.
"""


def generate_insight(inspection_result: dict) -> str:
    try:
        prompt = PROMPT_TEMPLATE.format(inspection_result=inspection_result)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You explain inspection results to factory managers."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return "Insight unavailable due to a system issue. Please review the inspection result manually."
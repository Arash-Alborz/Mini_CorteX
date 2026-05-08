import time
import os
import base64
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

# env var
load_dotenv()

client = OpenAI()

# json schema
JSON_SCHEMA = """
Return ONLY valid JSON.
Do not include any explanation, text, or formatting outside the JSON.

The JSON must follow this exact structure:
{
  "filename": "string",
  "status": "defect_detected" or "no_defect",
  "confidence": float between 0 and 1,
  "defect_type": "string",
  "recommendation": "string"
}
"""

# promopt
PROMPT_TEMPLATE = """
You are an AI visual inspection system for industrial manufacturing.

Analyze the given image and determine if there is any visible defect.

A defect may include:
- cracks
- surface irregularities
- scratches
- porosity
- discoloration
- deformation

Tasks:
1. Determine if a defect is present
2. Classify the defect type (if any)
3. Estimate a confidence score (0 to 1)
4. Provide a short, actionable recommendation

IMPORTANT:
- Be conservative with confidence.
- Confidence should reflect visual certainty only.
- If the defect is unclear or ambiguous, use a low confidence (0.3–0.6).
- Only assign high confidence (>0.7) if the defect is clearly visible.
- Do NOT guess or hallucinate defects.

{schema}

Be concise and realistic. Do not hallucinate defects if none are visible.
"""


def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def inspect_image(image_path: str) -> dict:
    start_time = time.time()

    # error handl
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"File not found: {image_path}")

    try:
        base64_image = encode_image(image_path)

        prompt = PROMPT_TEMPLATE.format(schema=JSON_SCHEMA)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a precise industrial inspection AI."
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            temperature=0.2,
            timeout=20
        )

        raw_output = response.choices[0].message.content.strip()
        print("RAW LLM OUTPUT:", raw_output)

        match = re.search(r"\{.*\}", raw_output, re.DOTALL)

        if match:
            json_str = match.group(0)
            parsed = json.loads(json_str)
        else:
            raise ValueError("No valid JSON found in LLM response")

    except FileNotFoundError:
        raise

    except Exception:
        parsed = {
            "filename": os.path.basename(image_path),
            "status": "no_defect",
            "confidence": 0.0,
            "defect_type": "unknown",
            "recommendation": "Inspection failed. Please review manually."
        }

    # time
    end_time = time.time()
    processing_time_ms = (end_time - start_time) * 1000

    # result
    result = {
        "filename": parsed.get("filename", os.path.basename(image_path)),
        "status": parsed.get("status", "no_defect"),
        "confidence": round(float(parsed.get("confidence", 0.0)), 2),
        "defect_type": parsed.get("defect_type", "unknown"),
        "recommendation": parsed.get("recommendation", "No recommendation available"),
        "processing_time_ms": round(processing_time_ms, 2)
    }

    # save json for check
    output_path = os.path.join(os.getcwd(), "inspection_result.json")

    with open(output_path, "w") as f:
        json.dump(result, f, indent=4)

    return result
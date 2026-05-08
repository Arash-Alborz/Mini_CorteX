from fastapi import FastAPI, UploadFile, File
import shutil
import os

from inspector import inspect_image
from llm_insight import generate_insight

app = FastAPI()


@app.post("/inspect")
async def inspect(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Run inspection
        result = inspect_image(temp_path)

        # Generate insight
        insight = generate_insight(result)

        return {
            "inspection": result,
            "insight": insight
        }

    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
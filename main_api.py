import json 
from datetime import datetime
from openai import OpenAI


def load_data(file_path):
    with open(file_path, 'r') as f:
        data=json.load(f)
    return data


def clean_data(data):
    cleaned = []

    for row in data:
        r = row.copy()

        try:
            r["timestamp"] = datetime.fromisoformat(r["timestamp"].strip())
        except:
            r["timestamp"] = None

        if not isinstance(r.get("defects"), list):
            r["defects"] = []

        r["status"] = r.get("status", "").upper()

        cleaned.append(r)

    return cleaned


def defect_rate_per_machine(data):
    stats = {}

    for row in data:
        machine = row["machine_id"]

        if machine not in stats:
            stats[machine] = {"total": 0, "defects": 0}

        stats[machine]["total"] += 1

        if row["status"] == "NOK":
            stats[machine]["defects"] += 1

    rates = {}
    for machine, values in stats.items():
        rates[machine] = values["defects"] / values["total"]

    return rates

def defect_type_counts(data):
    counts = {}

    for row in data:
        for defect in row["defects"]:
            counts[defect] = counts.get(defect, 0) + 1

    return counts

def generate_insights(rates, counts):
    insights = []

    # 1. Machine with highest defect rate
    if rates:
        worst_machine = max(rates, key=rates.get)
        worst_rate = rates[worst_machine]

    insights.append(
        f"Machine {worst_machine} has the highest defect rate ({worst_rate:.2%})."
    )

    # 2. Most common defect
    if counts:
        top_defect = max(counts, key=counts.get)
        insights.append(
            f"The most common defect type is '{top_defect}' with {counts[top_defect]} occurrences."
        )

    return " ".join(insights)


client = OpenAI()


def ask_cortex_llm(question, data, rates, counts):
    # Prepare context for the model
    context = {
        "rates": rates,
        "defect_counts": counts
    }

    prompt = f"""
You are an AI assistant for a manufacturing quality control system.

Here is the production data summary:
{context}

Answer the following question clearly and concisely:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You help factory operators understand defect data."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    data = load_data("data.json")
    cleaned_data = clean_data(data)

    rates = defect_rate_per_machine(cleaned_data)
    counts = defect_type_counts(cleaned_data)

    print("\n--- LLM Assistant ---")

    while True:
        question = input("\nAsk a question (or type 'exit'): ")
        if question.lower() == "exit":
            break

        answer = ask_cortex_llm(question, cleaned_data, rates, counts)
        print(answer)
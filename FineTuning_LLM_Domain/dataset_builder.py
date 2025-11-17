# dataset_builder.py
# Create a synthetic clinical Q&A dataset for fine-tuning Mistral

import json

examples = [
    {
        "instruction": "Use formal clinical terminology. Provide structured sections (Summary, Assessment, Plan, Disclaimer).",
        "input": "A 60-year-old female with long-standing hypertension asks about long-term risks.",
        "output": "Summary: ...\nAssessment: ...\nPlan: ...\nDisclaimer: This is not medical advice."
    },
    {
        "instruction": "Provide a short 4-6 sentence triage-style response focusing on red flags.",
        "input": "A 45-year-old man with hypertension reports sudden severe headache.",
        "output": "A sudden severe headache in someone with hypertension can indicate ...\nThis requires urgent evaluation.\n..."
    }
]

with open("clinical_qa_mistral.jsonl", "w") as f:
    for ex in examples:
        f.write(json.dumps(ex) + "\n")

print("Dataset written to clinical_qa_mistral.jsonl")

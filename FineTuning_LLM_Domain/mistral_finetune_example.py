# mistral_finetune_example.py
# Conceptual script (non-runnable) showing how to fine-tune Mistral with synthetic clinical Q&A

from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments
from datasets import load_dataset

def build_mistral_prompt(example):
    system_msg = (
        "You are a clinical assistant. Use clinical terminology. "
        "Avoid giving medication doses and always include a safety disclaimer."
    )

    user_block = (
        f"{system_msg}\n\n"
        f"Instruction: {example['instruction']}\n\n"
        f"Patient question/context: {example['input']}"
    )

    return f"<s>[INST] {user_block} [/INST] {example['output']}</s>"

def tokenize(example, tokenizer):
    text = build_mistral_prompt(example)
    out = tokenizer(
        text,
        truncation=True,
        max_length=1024,
        padding='max_length'
    )
    out['labels'] = out['input_ids'].copy()
    return out

def main():
    model_name = "mistralai/Mistral-7B-Instruct-v0.2"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, device_map='auto')

    dataset = load_dataset("json", data_files={"train": "clinical_qa_mistral.jsonl"})
    tokenized = dataset["train"].map(lambda x: tokenize(x, tokenizer))

    training_args = TrainingArguments(
        output_dir="./mistral-clinical-sft",
        per_device_train_batch_size=1,
        gradient_accumulation_steps=16,
        learning_rate=2e-5,
        num_train_epochs=3,
        warmup_ratio=0.03,
        fp16=True,
        save_steps=500
    )

    trainer = Trainer(model=model, args=training_args, train_dataset=tokenized, tokenizer=tokenizer)
    trainer.train()
    trainer.save_model("./mistral-clinical-sft-final")
    tokenizer.save_pretrained("./mistral-clinical-sft-final")

if __name__ == "__main__":
    main()

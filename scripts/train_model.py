import argparse
import json
from pathlib import Path

import torch
from torch.utils.data import Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, DataCollatorForLanguageModeling, Trainer, TrainingArguments


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = ROOT / "data" / "empathetic_dialogues.jsonl"
DEFAULT_OUTPUT = ROOT / "models" / "mental_health_chatbot"


class EmpathyDataset(Dataset):
    def __init__(self, data_path: Path, tokenizer, max_length: int):
        self.examples = []
        with data_path.open("r", encoding="utf-8") as handle:
            for line in handle:
                row = json.loads(line)
                text = f"User: {row['input']}\nSupportive reply: {row['response']}{tokenizer.eos_token}"
                encoded = tokenizer(text, truncation=True, max_length=max_length)
                self.examples.append(encoded)

    def __len__(self):
        return len(self.examples)

    def __getitem__(self, index):
        item = self.examples[index]
        return {key: torch.tensor(value) for key, value in item.items()}


def parse_args():
    parser = argparse.ArgumentParser(description="Fine-tune DialoGPT for supportive mental-health chat.")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--model-name", default="microsoft/DialoGPT-small")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--max-length", type=int, default=160)
    return parser.parse_args()


def main():
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    model = AutoModelForCausalLM.from_pretrained(args.model_name)

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
        model.config.pad_token_id = tokenizer.eos_token_id

    dataset = EmpathyDataset(args.data, tokenizer, args.max_length)
    collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

    training_args = TrainingArguments(
        output_dir=str(args.output),
        overwrite_output_dir=True,
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        save_steps=50,
        save_total_limit=2,
        logging_steps=5,
        learning_rate=5e-5,
        report_to=[],
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        data_collator=collator,
        train_dataset=dataset,
    )
    trainer.train()
    trainer.save_model(str(args.output))
    tokenizer.save_pretrained(str(args.output))
    print(f"Saved fine-tuned model to {args.output}")


if __name__ == "__main__":
    main()

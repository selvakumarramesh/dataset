from datasets import Dataset
from huggingface_hub import login

# 🔑 Login (safer to run `huggingface-cli login` once in terminal, then skip token here)
login("")  # or just login() if you already did CLI login

# Load your JSONL file into a Hugging Face Dataset
dataset = Dataset.from_json("thirumurukaatrupadai_modified.jsonl")

# Push to Hub
dataset.push_to_hub(
    repo_id="selvakumarramesh/Thirumurukaatrupadai",
    private=True   # change to False if you want public
)

print("✅ Dataset pushed to Hugging Face Hub!")

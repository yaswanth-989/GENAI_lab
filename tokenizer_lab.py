import tiktoken
from transformers import AutoTokenizer

samples = {
    "English": "Hello, how are you?",
    "Telugu": "నమస్కారం, మీరు ఎలా ఉన్నారు?",
    "Hindi": "नमस्ते, आप कैसे हैं?",
}

bpe_o200k = tiktoken.get_encoding("o200k_base")
bpe_gpt2 = AutoTokenizer.from_pretrained("gpt2")
wordpiece = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
sentencepiece = AutoTokenizer.from_pretrained("google/mt5-small")

for lang, text in samples.items():
    print(lang)
    print("  BPE (o200k):", len(bpe_o200k.encode(text)))
    print("  BPE (GPT-2):", len(bpe_gpt2.encode(text, add_special_tokens=False)))
    print("  WordPiece (BERT):", len(wordpiece.encode(text, add_special_tokens=False)))
    print("  SentencePiece (mT5):", len(sentencepiece.encode(text, add_special_tokens=False)))
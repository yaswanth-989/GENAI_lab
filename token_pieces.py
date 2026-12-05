import tiktoken

enc = tiktoken.get_encoding("o200k_base")
for text in ["hello", "Hello", "HELLO", " hello", "12345", "1234567890"]:
    pieces = [enc.decode([t]) for t in enc.encode(text)]
    print(repr(text), len(pieces), pieces)
import hashlib

def embed_text(text: str) -> list[float]:
    """
    Simple mock embedding generator using hashing.
    """
    h = hashlib.sha256(text.encode()).hexdigest()
    return [int(h[i:i+4], 16) % 1000 / 1000.0 for i in range(0, 64, 4)]

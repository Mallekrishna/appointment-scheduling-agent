
from typing import List
import math


def simple_embed(text: str) -> List[float]:
   
    text = text.lower()
    vec = [0.0] * 26
    for ch in text:
        if "a" <= ch <= "z":
            vec[ord(ch) - ord("a")] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def embed_texts(texts: List[str]) -> List[List[float]]:
    return [simple_embed(t) for t in texts]

"""NLP-001 Text Preprocessing Pipeline: starter module (pure Python).

Milestone 1: compare this regex tokenizer with NLTK and spaCy.
Milestone 2: add stemming (nltk.stem.PorterStemmer) and lemmatisation (spaCy) as options.
"""
import re
from collections import Counter

STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "if", "of", "to", "in", "on", "for", "with", "is", "are", "was", "were",
    "be", "been", "it", "this", "that", "as", "at", "by", "from", "i", "you", "he", "she", "we", "they", "not",
}
URL_RE = re.compile(r"https?://\S+|www\.\S+")
TOKEN_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")


def tokenize(text: str) -> list[str]:
    """Lower-case, drop URLs, split into word tokens."""
    text = URL_RE.sub(" ", text.lower())
    return TOKEN_RE.findall(text)


def preprocess(text: str, remove_stopwords: bool = True, keep_numbers: bool = False) -> list[str]:
    tokens = tokenize(text)
    if not keep_numbers:
        tokens = [t for t in tokens if not t.isdigit()]
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOP_WORDS]
    return tokens


def ngrams(tokens: list[str], n: int = 2) -> list[tuple[str, ...]]:
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def top_words(texts: list[str], k: int = 10) -> list[tuple[str, int]]:
    counts = Counter()
    for t in texts:
        counts.update(preprocess(t))
    return counts.most_common(k)


if __name__ == "__main__":
    sample = "The CNN didn't overfit! See https://example.com for 2 results; the results are good."
    print(preprocess(sample))
    print(ngrams(preprocess(sample)))

import re
import string

STOP_WORDS = {
    "a",
    "an",
    "the",
    "and",
    "or",
    "is",
    "are",
    "was",
    "were",
    "to",
    "of",
    "in",
    "on",
    "for",
    "with",
    "by",
    "at",
    "from",
    "i",
    "you",
    "he",
    "she",
    "it",
    "we",
    "they",
    "my",
    "your",
    "our"
}


def preprocess_text(text: str):
    
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove extra spaces, tabs and newlines
    text = re.sub(r"\s+", " ", text)

    # Remove leading/trailing spaces
    text = text.strip()

    return text

def tokenize(text:str):
    return text.split()

def remove_stop_words(tokens):
    return [token for token in tokens if token not in STOP_WORDS]

def clean_up_text(text:str):
    t = preprocess_text(text)
    tokens = tokenize(t)
    return remove_stop_words(tokens)

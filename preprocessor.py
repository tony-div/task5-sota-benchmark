import re

IDIOM_MAP = {
    "can't wait": "very excited",
    "cannot wait": "very excited",
    "not bad": "decent good",
    "not too bad": "decent good",
    "not terrible": "acceptable good",
    "not boring": "engaging fun",
    "not disappointed": "satisfied pleased",
    "didn't disappoint": "satisfied pleased",
    "not the worst": "acceptable",
    "nothing wrong": "everything fine",
    "no complaints": "fully satisfied",
    "no issues": "works perfectly",
    "no problems": "works perfectly",
    "not recommended": "dislike avoid bad",
}

NEGATION_WORDS = {
    "not", "no", "never", "neither", "nobody", "nothing",
    "nor", "dont", "don't", "doesn't", "doesnt", "didn't",
    "didnt", "can't", "cant", "cannot", "won't", "wont",
    "wouldn't", "wouldnt", "isn't", "isnt", "aren't", "arent",
    "wasn't", "wasnt", "weren't", "werent", "haven't", "havent",
    "hasn't", "hasnt", "hardly", "barely", "scarcely"
}

def handle_double_negation(tokens):
    result = []
    i = 0
    while i < len(tokens):
        current = re.sub(r'[^\w]', '', tokens[i]).lower()
        if current in NEGATION_WORDS and i + 1 < len(tokens):
            found_double = False
            for j in range(i + 1, min(i + 4, len(tokens))):
                next_clean = re.sub(r'[^\w]', '', tokens[j]).lower()
                if next_clean in NEGATION_WORDS:
                    result.append("definitely")
                    i = j + 1
                    found_double = True
                    break
            if not found_double:
                result.append(tokens[i])
                i += 1
        else:
            result.append(tokens[i])
            i += 1
    return result

def tag_negation_scope(tokens):
    result = []
    in_negation = False
    for token in tokens:
        cleaned = re.sub(r'[^\w]', '', token).lower()
        if cleaned in NEGATION_WORDS:
            in_negation = True
            result.append(token)
        elif in_negation and len(cleaned) > 0:
            result.append(token + "_NEG")
            if cleaned in {'.', ',', '!', '?', ';'}:
                in_negation = False
        else:
            result.append(token)
            if cleaned in {'.', ',', '!', '?', ';'}:
                in_negation = False
    return result

def preprocess_text(text):
    processed = text.lower().strip()
    for phrase, replacement in sorted(IDIOM_MAP.items(), key=lambda x: -len(x[0])):
        processed = processed.replace(phrase, replacement)
    tokens = processed.split()
    tokens = handle_double_negation(tokens)
    tokens = tag_negation_scope(tokens)
    return " ".join(tokens)

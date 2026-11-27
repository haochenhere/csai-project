"""Guide section 2.7: a tiny ELIZA-style chatbot built only from pattern rules. Python 3, no packages.

    python3 examples/eliza_mini.py                  chat (type bye to stop)
    python3 examples/eliza_mini.py "I need help"    answer one sentence

The first rule whose pattern matches wins. Nothing here understands the sentence.
"""
import re
import sys

RULES = [   # (pattern, reply). {0} is replaced by the matched words, with pronouns swapped.
    (r"\bI need (.+)", "Why do you need {0}?"),
    (r"\bI am (.+)", "How long have you been {0}?"),
    (r"\bbecause\b", "Is that the real reason?"),
    (r"\b(mother|father|family)\b", "Tell me more about your family."),
]
DEFAULT = "Please go on."
SWAP = {"i": "you", "me": "you", "my": "your", "am": "are", "you": "I", "your": "my"}


def reflect(words):
    return " ".join(SWAP.get(w.lower(), w) for w in words.split())


def reply(sentence):
    sentence = sentence.strip().rstrip(".!?")
    for pattern, template in RULES:
        match = re.search(pattern, sentence, re.IGNORECASE)
        if match:
            return template.format(*(reflect(g) for g in match.groups()))
    return DEFAULT


if __name__ == "__main__":
    if sys.argv[1:]:
        for s in sys.argv[1:]:
            print("You:  " + s); print("Bot:  " + reply(s))
    else:
        print("Bot:  Hello. What is on your mind?")
        while True:
            s = input("You:  ")
            if s.strip().lower() in ("bye", "quit"):
                print("Bot:  Goodbye."); break
            print("Bot:  " + reply(s))

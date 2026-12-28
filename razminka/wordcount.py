from collections import Counter
import string


def chastota(filename):
    with open(filename, encoding="utf-8") as f:
        words = [w.strip(string.punctuation + "«»–").lower()
                 for w in f.read().split()]
    return dict(Counter(w for w in words if w))

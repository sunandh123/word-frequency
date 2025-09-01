import string
from collections import Counter

def word_frequency_finder():
    text = input("Enter a paragraph of text:\n")
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    word_count = Counter(words)

    print("\nWord Frequency:\n")
    for word, freq in word_count.items():
        print(f"{word}: {freq}")

    most_common = word_count.most_common(1)
    if most_common:
        print(f"\nMost frequent word → '{most_common[0][0]}' ({most_common[0][1]} times)")

word_frequency_finder()
"""Create a simple word-frequency report from a UTF-8 text file."""

import string
import sys
from collections import Counter


def create_report(filename):
    """Read a file and print its line count, word count and five common words."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return

    words = []
    for line in lines:
        for word in line.split():
            cleaned = word.lower().strip(string.punctuation)
            if cleaned:
                words.append(cleaned)

    print(f"File: {filename}")
    print(f"Line count: {len(lines)}")
    print(f"Word count: {len(words)}")
    print("Five most common words:")
    for word, count in Counter(words).most_common(5):
        print(f"{word}: {count}")


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "notes.txt"
    create_report(filename)

"""Read a text file and turn it into a list of clean words."""


def read_words(file_path):
    """Read a .txt file, lowercase it, remove punctuation, and return words."""
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    text = text.lower()

    # Replace punctuation with spaces so words on either side do not join.
    punctuation = ".,!?;:\"'()[]{}<>/\\-_—–"
    for mark in punctuation:
        text = text.replace(mark, " ")

    words = text.split()
    return words

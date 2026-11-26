# Automated Plagiarism and Document Similarity Checker

This is a small offline Python project for comparing two `.txt` files. It uses only built-in Python features: functions, strings, lists, sets, loops, and file handling. It has no extra libraries and no classes.

## The three files

- `text_processor.py` reads a file, makes the text lowercase, replaces punctuation with spaces, and returns a list of words.
- `similarity.py` looks for shared groups of three and five consecutive words, then estimates how much of the shorter document overlaps.
- `main.py` asks for two file paths, displays the result, and saves `plagiarism_report.txt`.

Each friend can take responsibility for one Python file. Keep the function names and return values agreed upon when combining your work.

## Run the program

Open a terminal in this folder and run:

```text
python3 main.py
```

Enter the paths to two `.txt` files when prompted. The report is saved in the current folder.

## How matching works

The program checks for shared 3-word and 5-word chunks. Longer chunks can still match when a few words were inserted elsewhere in a copied passage. It uses the larger shared-chunk count and compares that with the word count of the shorter file, so extra added text does not automatically make the score zero.

The result is an **estimated text overlap**, not proof of plagiarism. This simple approach can still miss matches if words are heavily changed, reordered, or broken up. It does not understand meaning.

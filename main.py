"""Terminal program for comparing two .txt files."""

from text_processor import read_words
from similarity import calculate_similarity


def main():
    print("Automated Plagiarism and Document Similarity Checker")
    print("This program compares text in two .txt files.\n")

    file_a = input("Enter the path to the first .txt file: ").strip()
    file_b = input("Enter the path to the second .txt file: ").strip()

    try:
        words_a = read_words(file_a)
        words_b = read_words(file_b)
    except FileNotFoundError as error:
        print("Error: One of the files could not be found.")
        print("Check the path and try again.")
        print("Details:", error)
        return
    except PermissionError:
        print("Error: Python does not have permission to read one of those files.")
        return
    except UnicodeDecodeError:
        print("Error: One of the files could not be read as a text file.")
        return

    percentage, shared_count, total_count = calculate_similarity(words_a, words_b)

    if total_count == 0:
        result = "No 3-word chunks were found, so similarity could not be calculated."
    else:
        result = f"Similarity: {percentage:.2f}%"

    report = (
        "Automated Plagiarism and Document Similarity Checker Report\n"
        "==========================================================\n"
        f"First file: {file_a}\n"
        f"Second file: {file_b}\n"
        f"Unique shared 3-word chunks: {shared_count}\n"
        f"Unique chunks in either file: {total_count}\n"
        f"{result}\n\n"
        "This percentage measures matching 3-word chunks only. It is a clue for review,\n"
        "not proof of plagiarism.\n"
    )

    print("\n" + result)
    print(f"Shared unique 3-word chunks: {shared_count} of {total_count}")

    try:
        with open("plagiarism_report.txt", "w", encoding="utf-8") as report_file:
            report_file.write(report)
        print("Report saved as plagiarism_report.txt")
    except OSError:
        print("The comparison finished, but the report could not be saved here.")


if __name__ == "__main__":
    main()

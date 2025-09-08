#!/usr/local/bin/python3

"""
This program counts all the palindromes in a simple text file whose pathname
 is passed as an argument.

The program uses `argparse` to provide information to the user and get the
 file path argument. A default file path is provided as per assignment
 requirements.

In the `main()` function, the `read_file()` function validates the file. If the
 file path is valid, a generator function reads each line of the text file
 sequentially and passes it to the `count_palindromes()` function. The
 advantage of using a generator is that it avoids loading the entire file into
 memory, preserving the state of the original file and adhering to functional
 programming principles.

The `count_palindromes()` function checks each line using the `is_palindrome()`
 function. If a valid palindrome is detected, an internal counter is
 incremented. Finally, the program prints the file path checked and the
 palindrome count.

Note: This code follows PEP 8 guidelines for code formatting, including using
 two blank lines between import statements and other code, and between each
 function.
"""

import sys
from typing import Generator


def is_palindrome(eval_word: str) -> bool:
    """
    Check if a string is a palindrome.

    Args:
        eval_word (str): The string to check.

    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    return eval_word == eval_word[::-1]

def read_file(file_path: str) -> Generator[str, None, None]:
    """
    Read the file line by line using a generator.

    Args:
        file_path (str): Path to the file.

    Yields:
        str: Each line of the file.
    """
    try:
        with open(file_path, "r") as file:
            for line in file:
                yield line.rstrip()
    except FileNotFoundError:
        print("Error: The specified file was not found.")
        sys.exit(1)
    except PermissionError:
        print("Error: You do not have permission to read the file.")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Error: The file is not a valid text file.")
        sys.exit(1)


def count_palindromes(lines: Generator[str, None, None]) -> int:
    """
    Count the number of palindromes in a generator of lines.

    Args:
        lines (Generator[str, None, None]): Lines to process.

    Returns:
        int: Number of palindromes.
    """
    return sum(1 for line in filter(is_palindrome, lines))


def main(file_path: str) -> None:
    """
    Main function to count palindromes in a file.

    Args:
        file_path (str): Path to the file.
    """
    lines = read_file(file_path)
    palindrome_count = count_palindromes(lines)
    print(f"Number of palindromes in {file_path} is: {palindrome_count}.")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Count palindromes in a text file."
    )
    parser.add_argument(
        "file_path",
        help="Path to the text file.",
        default='/users/abrick/resources/english',
        nargs='?',
    )
    args = parser.parse_args()

    main(args.file_path)

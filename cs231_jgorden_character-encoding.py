#!/usr/local/bin/python3

"""
Calculate the mean number of bytes per character in UTF-8 encoded text files.
"""

import sys
from typing import Generator


def read_file(file_path: str) -> Generator[str, None, None]:
    """
    Read the file line by line using a generator.

    Args:
        file_path (str): Path to the file.

    Yields:
        str: Each line of the file as a string.
    """
    try:
        with open(file_path, encoding="utf-8", mode="r") as file:
            for line in file:
                yield line
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied for file: {file_path}")
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"Error: The file is not UTF-8 encoded: {file_path}")
        sys.exit(1)


def mean_num_bytes_per_char(lines: Generator[str, None, None]) -> float:
    """
    Calculate the average number of bytes per character in a file.

    Args:
        lines (Generator[str, None, None]): Lines to process.
    """
    char_count = 0
    byte_total = 0

    for line in lines:
        char_count += len(line)
        byte_total += len(line.encode("utf-8"))

    if char_count == 0: # Avoid division by zero
       return 0

    return round(byte_total / char_count, 2)  # Round to two

def main(file_path: str) -> None:
    """
    Process a file and print the mean bytes per character.
    """
    mean_num_bytes_per_char(read_file(file_path))
    print(f"Mean number of bytes per char for file {file_path} was: "
          f"{mean_num_bytes_per_char(read_file(file_path))}.")


if __name__ == "__main__":
    import argparse
    import os.path

    parser = argparse.ArgumentParser(
        description="Calculate the mean number of bytes per character in "
                    "UTF-8 encoded files."
    )
    parser.add_argument(
        "file_paths",
        help="Paths to the text files.",
        nargs='*',
    )
    args = parser.parse_args()

    for file_path in args.file_paths:
        if os.path.isfile(file_path):
            main(file_path)
        else:
            print(f"Skipping invalid path: {file_path}")
#!/usr/local/bin/python3

"""
A CSV-to-JSON translator that converts each line of a CSV file into a
JSON object, supporting multiple files and various error handling.
"""

import sys
import csv
import json


def main(file_path: str) -> None:
    """
    Process a CSV file and encode it to JSON.
    """
    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            csv_reader = csv.DictReader(file) #Use lazy method to read file
            for line in csv_reader: #Get each line
                json_object = json.dumps(line, indent=4) # Create json object
                print(json_object) #Print the object

    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied for file: {file_path}")
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"Error: The file is not UTF-8 encoded: {file_path}")
        sys.exit(1)


if __name__ == "__main__":
    import argparse
    import os.path

    parser = argparse.ArgumentParser(
        description="A CSV-to-JSON translator that expects the path to a"
                    "CSV file as argument, and for each line in the file, "
                    "prints out a JSON object encapsulating that record."
    )
    parser.add_argument(
        "file_paths",
        help="Paths to the CSV file(s).",
        nargs='*',
    )
    args = parser.parse_args()

    for file_path in args.file_paths:
        if os.path.isfile(file_path):
            main(file_path)
        else:
            print(f"Skipping invalid path: {file_path}")
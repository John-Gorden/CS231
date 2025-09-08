#!/usr/local/bin/python3

"""
A program to read an ASCII PGM file, counting each pixel's level of grey,
 then print out a sixteen-bucket histogram from the results.
"""

import sys
from typing import Generator
import argparse
import os.path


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
                yield line.strip()
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied for file: {file_path}")
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"Error: The file is not UTF-8 encoded: {file_path}")
        sys.exit(1)


def parse_pgm_header(lines: Generator[str, None, None]) -> tuple[
    int, int, int]:
    """
    Parse the PGM header and return width, height, max_gray_level.
    """
    try:
        # Read magic number
        line = next(lines).strip()
        if not line.startswith('P2'):
            raise ValueError("Not a PGM (portable gray map) file.")

        while True:
            line = next(lines).strip()
            if not line.startswith('#') and not line.isdigit():
                break

        width, height = map(int, line.split())

        while True:
            line = next(lines).strip()
            if not line.startswith('#'):
                break

        max_gray_level = int(line)

        return width, height, max_gray_level
    except StopIteration as e:
        raise ValueError("Unexpected end of file while reading header.") from e


def calculate_histogram(lines: Generator[str, None, None],
                        max_gray_level: int) -> list[int]:
    """
    Calculate the histogram for pixel values.
    """
    pixel_values = []
    try:
        # Iterate through each line in the input lines generator
        for line in lines:
            parts = line.strip().split() # Split the line into components
            if not parts:  # Skip empty lines
                continue
            pixel_values.extend(parts)

        # Convert to integers
        pixel_values = [int(p) for p in pixel_values]

    except ValueError as e:
        # Handle errors during integer conversion and exit gracefully
        print(f"Error converting to integers: {e}")
        sys.exit(1)

    # Check if max_gray_level is invalid (negative)
    if max_gray_level < 0:
        raise ValueError("Max gray level cannot be negative.")
    # Handle the special case where all pixels are zero
    elif max_gray_level == 0:
        # All pixels are zero
        return [len(pixel_values)] + ([0] * 15)

    # Calculate the size of each bucket for distributing pixel values
    bucket_size = (max_gray_level + 1) // 16
    if bucket_size == 0:
        bucket_size = 1  # Avoid division by zero

    histogram = [0] * 16

    # Validate each pixel value and count occurrences in the histogram
    for value in pixel_values:
        if not (0 <= value <= max_gray_level):
            print(f"Invalid pixel value {value} found.")
            sys.exit(1)

        # Determine which bucket the pixel value falls into
        bucket = value // bucket_size
        if bucket >= 16:
            bucket = 15  # Cap the bucket index at 15 (0-15 inclusive)

        # Increment the count for the selected bucket
        histogram[bucket] += 1

    return histogram


def main(file_path: str) -> None:
    """
    Main function that parses a PGM file and prints out a sixteen-bucket
     histogram.
    """
    lines_gen = read_file(file_path)

    try:
        width, height, max_gray_level = parse_pgm_header(lines_gen)
        histogram = calculate_histogram(lines_gen, max_gray_level)

        print(f"PGM Image Dimensions: {width} x {height}")
        print(f"Max Gray Level: {max_gray_level}")

        for i in range(16):
            print(f"Bin {i} count: {histogram[i]}")

        print("Histogram:")

        max_count = max(histogram)
        if max_count == 0:
            print("All pixel counts are zero. Histogram is empty.")
        else:
            scaled_heights = [(h * 16.0) / max_count for h in histogram]

            for level in range(16, -1, -1):
                count_at_level = int((level * max_count) // 16)

                if level % 5 == 0 or level == 0:
                    y_label = f"{count_at_level:5d}"
                else:
                    y_label = "  |  "

                line = y_label

                for i in range(16):
                    if scaled_heights[i] >= level - 1e-9:
                        line += "█ "
                    else:
                        line += "  "

                print(line)

            x_axis = "     "
            for i in range(16):
                x_axis += f"{i:2d}"
            print(x_axis)

    except ValueError as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="A program that expects as argument the path to a "
                    "greyscale ASCII PGM file, and prints a sixteen-bucket"
                    " histogram counting the pixels at each level of grey."
    )
    parser.add_argument(
        'file_paths',
        help='Paths to ASCII PGM files.',
        nargs='*'
    )

    args = parser.parse_args()

    for file_path in args.file_paths:
        if os.path.isfile(file_path):
            main(file_path)
        else:
            print(f"Skipping invalid path: {file_path}")
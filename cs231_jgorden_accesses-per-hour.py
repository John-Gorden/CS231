#!/usr/local/bin/python3

"""
Write a program that demonstrates a generator yielding the number of accesses
 made in each hour from the beginning of /etc/httpd/logs/access_log.

The `main()` function calls the function `print_access_per_hour()` with the
 file_path argument.

The `print_access_per_hour()` counts the number of entries per hour and then
 prints that relevant date and hour along with the count.

Note: This code follows PEP 8 guidelines for code formatting, including using
 two blank lines between import statements and other code, and between each
 function, and a hard-wrap of 79 chars.
"""


import sys
from typing import Generator
from datetime import datetime, timezone, timedelta

def read_file(file_path: str) -> Generator[str, None, None]:
    """
    Read the file line by line using a generator.

    Args:
        file_path (str): Path to the file.

    Yields:
        str: Each line of the file as a string.
    """
    try:
        with open(file_path, "r") as file:
            for line in file:
                yield line
    except FileNotFoundError:
        print("Error: The specified file was not found.")
        sys.exit(1)
    except PermissionError:
        print("Error: You do not have permission to read the file.")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Error: The file is not a valid text file.")
        sys.exit(1)


def print_accesses_per_hour(lines: Generator[str, None, None]) -> None:
    """
    Counts the number of accesses per hour from a generator feeding strings.For
     each log line, this function creates a datetime object (`item`) by parsing
     the timestamp and converting it to UTC using the `astimezone()` method. It
     then compares the hour component of `item` with the previous
     `current_hour` value. If they are different, the function prints the
     access count for the previous hour and resets the count for the new hour.
     This process continues until all log lines have been processed. The final
     access count is printed after the loop finishes.

    Args:
        lines (Generator[str, None, None]): Lines to process.
    """
    # Initialize formatted_date with a value extracted from the first line
    first_line = next(lines)
    item = datetime.strptime(first_line.split('[')[1].split(']')[0],
        '%d/%b/%Y:%H:%M:%S %z').astimezone(timezone.utc)
    formatted_date = item.strftime("%B %d, %Y")
    current_date = item.date()
    current_hour = item.hour
    access_count = 1

    for line in lines:
        # Strip-out useful information from log
        item = datetime.strptime(line.split('[')[1].split(']')[0],
            '%d/%b/%Y:%H:%M:%S %z').astimezone(timezone.utc)

        # Compare the current hour, print count if different
        if item.date() != current_date or item.hour != current_hour:
            # Check for missing hours between current_date and item.date()
            while (current_date, current_hour) < (item.date(), item.hour):
                print(f"On {formatted_date} in hour {current_hour:2} "
                      f"there were {access_count:3} accesses.")
                access_count = 0
                # Increment the current_hour and handle date rollover
                current_hour += 1
                if current_hour == 24:
                    current_date += timedelta(days=1)
                    current_hour = 0
                    formatted_date = item.strftime("%B %d, %Y")
            # Reset the access count for each new hour
            access_count = 1
        else:
            access_count += 1


        current_hour = item.hour

    # Print the last hour's counts
    print(f"On {formatted_date} in hour {item.hour:2} "
          f"there were {access_count:3} accesses.")


def main(file_path: str) -> None:
    """
    Main function calls ``read_file()` with a path argument to generate a
     sequence of log lines which are then processed by
     `print_accesses_per_hour()`.
    """
    print_accesses_per_hour(read_file(file_path))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Write a program that demonstrates a generator yielding "
                    "the number of accesses made in each hour, from the "
                    "beginning of /etc/httpd/logs/access_log."
    )
    parser.add_argument(
        "file_path",
        help="Path to the text file.",
        default='/etc/httpd/logs/access_log',
        nargs='?',
    )
    args = parser.parse_args()

    main(args.file_path)
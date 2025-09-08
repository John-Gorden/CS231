# Advanced Python for Analytics - Portfolio of Assignments

This repository contains code completed as part of the Advanced Python for Analytics course at City College of San Francisco (CCSF). It serves as a portfolio demonstrating my understanding of advanced Python concepts and techniques relevant to data analysis.

## Overview

This collection includes thirteen assignments, each exploring a different aspect of Python programming for analytical tasks. Assignments cover topics such as functional programming, generators, data manipulation, web services, database interaction, and visualization.  All files are located at the root level of this repository.

**Please note:** This portfolio is intended to showcase my coding style and problem-solving approach. Code may not be directly runnable without a suitable environment configured for the original course assignments.

## Assignment Mapping

Here’s how the filenames from the provided directory listing correspond to each assignment:

| Iteration | Assignment Title                       | Filename                      | Description                                                                 |
|----------|----------------------------------------|-------------------------------|-----------------------------------------------------------------------------|
| 1        | Palindrome Counter                      | `cs231_jgorden_palindromes.py` | Prints the number of palindromes in `/users/abrick/resources/english` using only implicit iteration.      |
| 2        | Functional Waveform Display             | `cs231_jgorden_waveforms.py`   | Displays a sinusoid, square, or sawtooth waveform on the terminal using a functional-style program.       |
| 3        | Leibniz Pi Estimator Generator         | `cs231_jgorden_pi.py`          | Demonstrates a generator that uses the Leibniz formula to yield progressively more accurate estimates of pi.|
| 4        | Access Log Hour Counter                 | `cs231_jgorden_accesses-per-hour.py` | Yields the number of accesses made in each hour from `/etc/httpd/logs/access_log`.                        |
| 5        | Monte Carlo vs. Leibniz Profiling       | `cs231_jgorden_profiling.py`   | Indicates how often the Monte Carlo method is faster than the Leibniz formula at converging to pi.       |
| 6        | Date & Timedelta Unit Tests             | `cs231_jgorden_testing.py`     | Confirms that addition and subtraction of date and timedelta objects produce correct results using unittest.|
| 7        | UTF-8 File Byte/Character Ratio         | `cs231_jgorden_character-encoding.py` | Indicates the mean number of bytes per character in the content of UTF-8 encoded files.                   |
| 8        | CSV to JSON Translator                  | `cs231_jgorden_data_encoding.py`  | Translates a CSV file into JSON format, printing each record as a JSON object.                          |
| 9        | Greyscale PGM Histogram                | `cs231_jgorden_feature_extraction.py` | Prints a sixteen-bucket histogram counting pixels at each level of grey in a greyscale ASCII PGM file.    |
| 10       | HTTP Date Server                        | `cs231_jgorden_web-services.py`  | Serves the output of the `date -R` command on an available high port number via http.server.              |
| 11       | Ansiplot Histogram                      | `cs231_jgorden_containerization-packages.py` | Displays a histogram showing the distribution of 1000 random numbers using the ansiplot library.          |
| 12       | SQLite Art Database Query               | `cs231_jgorden_SQLite.py`      | Prints a chronological list of civic artwork on the CCSF Ocean Campus from the `art.db` database.        |
| 13       | PGM Histogram with Contrast Enhancement | `cs231_jgorden_translation.py` | Modifies the PGM histogram program to increase contrast and displays both original & enhanced histograms.|


## Code Style & Conventions

This code generally follows PEP 8 style guidelines for readability and maintainability. I have prioritized clear variable names, consistent indentation, and meaningful comments throughout the codebase.

## Disclaimer

This code was developed for educational purposes as part of a course at CCSF and may not be suitable for production use without further testing and refinement.

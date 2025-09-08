#!/usr/local/bin/python3

"""
This program generates and displays different waveforms, sinusoid,
 square, and sawtooth on the terminal. It uses functional programming
 principles to define and apply waveform functions.

The program defines lambda functions for each type of waveform: sinusoid,
 square, and sawtooth. These functions take frequency, amplitude, and time as
 arguments to generate the waveform values. Note: I had trouble making the
 graphs look good with odd values, therefore I did not enable command line
 arguments for this version.

A dictionary `waveforms` maps waveform type strings to their corresponding
 lambda functions. The `graph_waveform` function takes waveform parameters and
 prints the waveform on the terminal as a series of asterisks
 ('*') representing different amplitude levels.

The `main()` function demonstrates the usage of `graph_waveform` by printing
 examples of each waveform type.

Note: This code follows PEP 8 guidelines for code formatting, including using
 two blank lines between import statements and other code, and between each
 function.
"""

import math

# Define lambda functions for different waveforms
sinusoid = lambda frequency, amplitude, t: (
    amplitude * math.sin(2 * math.pi * frequency * t))
square = lambda frequency, amplitude, t: (
    amplitude if math.sin(2 * math.pi * frequency * t) > 0 else -amplitude)
sawtooth = lambda frequency, amplitude, t: (
    (t * frequency % 1) * 2 * amplitude - amplitude)

# Map waveform type strings to their corresponding functions
waveforms = {
    'sinusoid': sinusoid,
    'square': square,
    'sawtooth': sawtooth
}


def graph_waveform(waveform_type: str, frequency: float, amplitude: float,
                   duration: float, sample_rate: int) -> None:
    """
    Generate and print a waveform on the terminal.

    Args:
        waveform_type (str): Type of waveform.
        frequency (float): Frequency of the waveform.
        amplitude (float): Amplitude of the waveform.
        duration (float): Duration in seconds to generate the waveform.
        sample_rate (int): Number of samples per second.
    """
    print('\n'.join([
        ''.join(['*' if y == int(((waveforms[waveform_type](
            frequency, amplitude, t) + amplitude)
                / (2 * amplitude)) * 19)
        else ' ' for y in range(20)])
            for t in map(lambda x: x / sample_rate,
                range(int(sample_rate * duration)))
        ]))


def main() -> None:
    """
    Main function to demonstrate the usage of the `graph_waveform` function.

    It prints examples of sinusoid, square, and sawtooth waveforms on the
     terminal.
    """
    print('Sinusoid Waveform:')
    graph_waveform('sinusoid', 4, 1, 1, 40)
    print('Square Waveform:')
    graph_waveform('square', 4, 1, 1, 40)
    print('Sawtooth Waveform:')
    graph_waveform('sawtooth', 4, 1, 1, 40)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="A functional-style program that displays a sinusoid, "
                    "square, and a sawtooth waveform "
                    "on the terminal & peer review, "
    )

    args = parser.parse_args()

    main()
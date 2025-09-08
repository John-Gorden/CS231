#!/usr/local/bin/python3

"""
This program creates a virtual environment, installs the `ansiplot` library,
 generates a histogram displaying the distribution of 1000 randomly generated
 numbers using the `ansiplot` library, and then destroys the virtual
 environment folders and files.
"""

import os
import subprocess
import sys
import shutil


def create_virtual_environment(env_name):
    """
    Create a virtual environment.
    """
    print(f"Creating virtual environment {env_name}...")
    subprocess.check_call([sys.executable, '-m', 'venv', env_name])


def install_package(env_name, package_name):
    """
    Install a package in the virtual environment.
    """
    pip_executable = os.path.join(env_name, 'bin', 'pip')
    print(f"Installing {package_name}...")
    subprocess.check_call([pip_executable, 'install', package_name])


def run_script(env_name):
    """
    Run the ansiplot script in the virtual environment.
    """
    script_content = """
import ansiplot
import random

random_numbers = [random.uniform(0, 1000) for _ in range(1000)]
num_bins = 10
max_value = 1000
min_value = 0
bin_width = 100

# Create bins and count occurrences
bins = [0] * num_bins
for value in random_numbers:
    bin_index = int((value - min_value) / bin_width)
    if bin_index == num_bins:  # Handle the case where value is the max
        bin_index -= 1
    bins[bin_index] += 1

# Create a canvas
canvas = ansiplot.Scaled(40, 20)

# Plot the bars
for i in range(num_bins):
    # Calculate the position of the bar
    x_position = i + 0.5  # Center the bar in the bin
    y_value = bins[i]
    canvas.bar(x_position, y_value)

# Show the histogram
print("Histogram of Random Numbers")
canvas.show()
"""
    # Run the script in the virtual environment
    script_path = os.path.join(env_name, 'ansiplot_script.py')
    with open(script_path, 'w') as f:
        f.write(script_content)

    python_executable = os.path.join(env_name, 'bin', 'python') \
        if os.name != 'nt' else os.path.join(env_name, 'Scripts', 'python')
    print(f"Running script in {env_name}...")
    subprocess.check_call([python_executable, script_path])


def destroy_virtual_environment(env_name):
    """
    Destroy the virtual environment.
    """
    print(f"Destroying virtual environment {env_name}...")
    if os.path.isdir(env_name):
        shutil.rmtree(env_name)
        print(f"Virtual environment {env_name} destroyed.")
    else:
        print(f"Virtual environment {env_name} does not exist.")


def main():
    env_name = f'venv_{os.getpid()}'
    package_name = 'ansiplot'

    # Create virtual environment
    create_virtual_environment(env_name)

    # Install ansiplot
    install_package(env_name, package_name)

    # Run the ansiplot script
    run_script(env_name)

    # Destroy the virtual environment
    destroy_virtual_environment(env_name)

if __name__ == '__main__':
    main()
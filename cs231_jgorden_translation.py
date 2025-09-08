#!/usr/local/bin/python3

"""
Modify the PGM histogram program to write a second PGM file with increased
 contrast, and prove it by displaying two histograms that show the change.
"""

import argparse
import os
import os.path
import subprocess
import shutil
import sys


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
    os.path.join(env_name, 'Scripts', 'pip')
    print(f"Installing {package_name}...")
    subprocess.check_call([pip_executable, 'install', package_name])


def run_script(env_name, file_path):
    """
    Copy and run the script in the virtual environment.
    """

    # Define the program to make altered image and plot histograms
    script_content =f"""
from PIL import Image, ImageEnhance


def plot_hist(original_histogram, plot_title):
    # Plots a 16-bin histogram from the given 256-bin histogram data.

    # Reduce to 16 bins by summing each group of 16 consecutive values
    reduced = [sum(original_histogram[i * 16: (i + 1) * 16]) for i in
               range(16)]

    max_count = max(reduced)
    if max_count == 0:
        print("All pixel counts are zero. Histogram is empty.")
        return

    scaled_heights = [(h * 16.0) / max_count for h in reduced]

    print("Histogram Plot for " + plot_title + ":")
    for level in range(16, -1, -1):
        count_at_level = int((level * max_count) // 16)

        if level % 5 == 0 or level == 0:
            y_label = str(count_at_level).rjust(5)
        else:
            y_label = "  |  "

        line = y_label

        for i in range(16):
            if scaled_heights[i] >= level - 1e-9:
                line += "█ "
            else:
                line += "  "

        print(line)

    # Print the x-axis
    x_axis = "    "
    for i in range(16):
        x_axis += str(i).zfill(2)
    print(x_axis)


def main(file_path) -> None:

    # Use pillow to open the file
    pre_img = Image.open(file_path)

    # Create a contrast enhancer
    enhancer = ImageEnhance.Contrast(pre_img)

    # Adjust the contrast (1.0 no change, <1.0 decreases  >1.0 increases)
    # Increase contrast by 50%
    img_contrasted = enhancer.enhance(1.5)

    # Save the adjusted image
    img_contrasted.save("{env_name}/contrasted_image.pgm")
    # Open the saved image
    post_img = Image.open("{env_name}/contrasted_image.pgm")

    # Plot each histogram
    plot_hist(pre_img.histogram(), "{file_path} initial contrast")
    plot_hist(post_img.histogram(), "{file_path} after contrast added")
    
if __name__ == '__main__':
# Single quotes enclose the dynamic file path for passing to main()
    main('{file_path}')

"""
    # Setup variables for script translation_script.py
    script_path = os.path.join(env_name, 'translation_script.py')
    file_name = os.path.basename(file_path)
    dest_path = os.path.join(env_name, file_name)

    # Skip copy translation_script.py file if it exists
    if not os.path.exists(script_path):
        shutil.copy2(file_path, dest_path)

    # Run the script in the virtual environment
    with open(script_path, 'w') as f:
        f.write(script_content)

    python_executable = os.path.join(env_name, 'bin', 'python') \
        if os.name != 'nt' else os.path.join(env_name, 'Scripts', 'python')
    print(f"Running script in {env_name}...")
    subprocess.check_call([python_executable, script_path, dest_path])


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
    """
    Main function to process PGM image files.

    This section handles command-line arguments, creates a virtual environment,
    installs Pillow, processes each provided file path, and cleans up the
    virtual environment.
    """

    env_name = f'venv_{os.getpid()}'
    package_name = 'Pillow'

    # Create virtual environment
    create_virtual_environment(env_name)

    # Install Pillow
    install_package(env_name, package_name)

    parser = argparse.ArgumentParser(description="Process PGM image files")
    parser.add_argument('file_paths',
                        help='Paths to PGM image files.', nargs='+')
    args = parser.parse_args()

    for file_path in args.file_paths:
        if os.path.isfile(file_path):
            run_script(env_name, file_path)
        else:
            print(f"Skipping invalid path: {file_path}")

    # Destroy the virtual environment
    destroy_virtual_environment(env_name)

if __name__ == '__main__':
    main()
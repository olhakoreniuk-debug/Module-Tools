import glob
import os
import sys


arguments = sys.argv[1:]
one_per_line = "-1" in arguments
show_all = "-a" in arguments

paths = [argument for argument in arguments if argument not in ("-1", "-a")]

if not paths:
    paths = ["."]

expanded_paths = []

for path in paths:
    matches = glob.glob(path)

    if matches:
        expanded_paths.extend(matches)
    else:
        expanded_paths.append(path)


def directory_entries(directory):
    entries = sorted(os.listdir(directory))

    if show_all:
        return [".", "..", *entries]

    return [entry for entry in entries if not entry.startswith(".")]


def print_entries(entries):
    separator = "\n" if one_per_line else "  "
    print(separator.join(entries))


files = [path for path in expanded_paths if not os.path.isdir(path)]
directories = [path for path in expanded_paths if os.path.isdir(path)]

if files:
    print_entries(files)

for index, directory in enumerate(directories):
    show_heading = len(expanded_paths) > 1

    if files or index > 0:
        print()

    if show_heading:
        print(f"{directory}:")

    print_entries(directory_entries(directory))
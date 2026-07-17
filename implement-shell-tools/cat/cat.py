import glob
import sys


arguments = sys.argv[1:]
flag = None

if arguments and arguments[0] in ("-n", "-b"):
    flag = arguments.pop(0)

file_paths = []

for argument in arguments:
    matches = glob.glob(argument)

    if matches:
        file_paths.extend(matches)
    else:
        file_paths.append(argument)

line_number = 1

for file_path in file_paths:
    with open(file_path, encoding="utf-8", newline="") as file:
        contents = file.read()

    if flag is None:
        sys.stdout.write(contents)
        continue

    for line in contents.splitlines(keepends=True):
        is_empty = line in ("\n", "\r\n", "\r")

        if flag == "-b" and is_empty:
            sys.stdout.write(line)
            continue

        sys.stdout.write(f"{line_number:6}\t{line}")
        line_number += 1
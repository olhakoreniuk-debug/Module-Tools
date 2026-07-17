import glob
import sys


arguments = sys.argv[1:]
flags = [argument for argument in arguments if argument in ("-l", "-w", "-c")]
path_arguments = [argument for argument in arguments if argument not in flags]

if not flags:
    flags = ["-l", "-w", "-c"]

file_paths = []

for path_argument in path_arguments:
    matches = glob.glob(path_argument)

    if matches:
        file_paths.extend(matches)
    else:
        file_paths.append(path_argument)


def count_file(file_path):
    with open(file_path, "rb") as file:
        data = file.read()

    text = data.decode("utf-8")

    return {
        "-l": data.count(b"\n"),
        "-w": len(text.split()),
        "-c": len(data),
    }


results = [(file_path, count_file(file_path)) for file_path in file_paths]

totals = {
    flag: sum(counts[flag] for _, counts in results)
    for flag in flags
}

largest_number = max(totals.values(), default=0)
width = len(str(largest_number))


def print_result(name, counts):
    numbers = [
        str(counts[flag]).rjust(width)
        for flag in ("-l", "-w", "-c")
        if flag in flags
    ]

    print(" ".join(numbers), name)


for file_path, counts in results:
    print_result(file_path, counts)

if len(results) > 1:
    print_result("total", totals)
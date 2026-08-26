from datetime import datetime
from sys import argv
from os import (
    makedirs,
    getcwd
)

from os.path import (
    join,
    exists
)


def write_to_file(path_to_file):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    data = []

    while True:
        line = input('Enter content line: ')
        if line.lower() == 'stop':
            break
        data.append(line)

    if exists(path_to_file):
        mode = 'a'
    else:
        mode = 'w'

    with open(path_to_file, mode) as f:
        if mode == 'a':
            f.write('\n')
        f.write(timestamp + '\n')
        for num, line in enumerate(data, start=1):
            f.write(f'{num} {line}\n')


def main():
    working_dir = getcwd()
    filename = None
    f_index = None

    if '-f' in argv:
        f_index = argv.index('-f')
        filename = argv[f_index + 1]

    if '-d' in argv:
        d_index = argv.index('-d')
        dirs = argv[d_index + 1: f_index if f_index is not None else len(argv)]
        working_dir = join(working_dir, *dirs)
        makedirs(working_dir, exist_ok=True)

    if filename is not None:
        path_to_file = join(working_dir, filename)
        write_to_file(path_to_file)


if __name__ == '__main__':
    main()

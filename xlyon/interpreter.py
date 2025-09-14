import sys
import argparse
from xlyon.parser import XlyonParser
from xlyon.runtime import XlyonRuntime

def run_file(filename):
    with open(filename, 'r') as f:
        code = f.read()
    parser = XlyonParser()
    tree = parser.parse(code)
    runtime = XlyonRuntime()
    runtime.execute(tree)

def repl():
    parser = XlyonParser()
    runtime = XlyonRuntime()
    print("Xlyon REPL. Type 'exit' to quit.")
    while True:
        src = input(">>> ")
        if src.strip() == "exit":
            break
        tree = parser.parse(src)
        result = runtime.execute(tree)
        print(result)

def main():
    parser = argparse.ArgumentParser(description="Xlyon Interpreter")
    parser.add_argument('file', nargs='?', help='Xlyon source file')
    args = parser.parse_args()
    if args.file:
        run_file(args.file)
    else:
        repl()

if __name__ == "__main__":
    main()
# usage:
#   python main.py          (all data structures)
#   python main.py heap     (one data structure)
import importlib
import sys

from structures import STRUCTURES


def run(name):
    print("=" * 60)
    print(f" {name.upper().replace('_', ' ')}")
    print("=" * 60)
    importlib.import_module(f"structures.{name}").demo()
    print()


def main():
    chosen = sys.argv[1:] or STRUCTURES
    for name in chosen:
        if name not in STRUCTURES:
            print(f"Unknown data structure '{name}'. Choose from: {', '.join(STRUCTURES)}")
            sys.exit(1)
        run(name)


if __name__ == "__main__":
    main()

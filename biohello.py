import sys


def hello(name: str) -> str:
    return f"hi {name}"


def main() -> None:
    if len(sys.argv) != 2:
        print("Użycie: biohello IMIĘ", file=sys.stderr)
        sys.exit(1)

    name = sys.argv[1]
    print(hello(name))


if __name__ == "__main__":
    main()

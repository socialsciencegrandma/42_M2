import sys


def display_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    if content and content[-1] != "\n":
        print()
    print("\n---")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")
    try:
        archive = open(file_name, encoding="utf-8", newline="")
        try:
            content = archive.read()
        finally:
            archive.close()
    except (OSError, ValueError) as error:
        print(f"Error opening file '{file_name}': {error}")
        return

    display_content(content)
    print(f"File '{file_name}' closed.")


if __name__ == "__main__":
    main()

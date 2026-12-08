import sys


def display_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    if content and content[-1] != "\n":
        print()
    print("\n---")


def add_archive_markers(content: str) -> str:
    transformed = ""
    previous = "\n"
    for character in content:
        if character in "\r\n" and (character != "\n" or previous != "\r"):
            transformed += "#"
        transformed += character
        previous = character
    if previous not in "\r\n":
        transformed += "#"
    return transformed


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file_name}'", flush=True)
    try:
        archive = open(file_name, encoding="utf-8", newline="")
        try:
            content = archive.read()
        finally:
            archive.close()
    except (OSError, ValueError) as error:
        print(f"[STDERR] Error opening file '{file_name}': {error}",
              file=sys.stderr)
        return

    display_content(content)
    print(f"File '{file_name}' closed.")
    print("\nTransform data:")
    transformed = add_archive_markers(content)
    display_content(transformed)

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    try:
        destination = sys.stdin.readline()
    except (OSError, ValueError) as error:
        print(f"[STDERR] Error reading file name: {error}", file=sys.stderr)
        print("Data not saved.")
        return
    if not destination:
        print()
    if destination[-2:] == "\r\n":
        destination = destination[:-2]
    elif destination[-1:] == "\n":
        destination = destination[:-1]
    if not destination:
        print("Not saving data.")
        return

    print(f"Saving data to '{destination}'", flush=True)
    try:
        archive = open(destination, "w", encoding="utf-8", newline="")
        try:
            archive.write(transformed)
        finally:
            archive.close()
    except (OSError, ValueError) as error:
        print(f"[STDERR] Error opening file '{destination}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        return

    print(f"Data saved in file '{destination}'.")


if __name__ == "__main__":
    main()

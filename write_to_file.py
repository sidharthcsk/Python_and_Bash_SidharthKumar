"""Create a text file and write content to it."""

from pathlib import Path


def main() -> None:
    file_path = Path(__file__).with_name("student_content.txt")
    content = (
        "Python File Handling Assignment\n"
        "This file was created using open() and write().\n"
        "The content can then be read using file.read().\n"
    )

    with file_path.open("w", encoding="utf-8") as file:
        file.write(content)

    print(f"Content written to {file_path.name}")


if __name__ == "__main__":
    main()

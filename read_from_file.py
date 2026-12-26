"""Read and display content from a text file."""

from pathlib import Path


def main() -> None:
    file_path = Path(__file__).with_name("student_content.txt")
    try:
        with file_path.open("r", encoding="utf-8") as file:
            content = file.read()
        print(f"Content of {file_path.name}:")
        print(content, end="")
    except FileNotFoundError:
        print(f"{file_path.name} not found. Run write_to_file.py first.")


if __name__ == "__main__":
    main()

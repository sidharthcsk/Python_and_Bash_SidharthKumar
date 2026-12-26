"""Determine a letter grade from a score entered by the user."""


def get_grade(score: int) -> str:
    """Return the letter grade for a score from 0 to 100."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def main() -> None:
    try:
        score = int(input("Enter a score (0-100): "))
        if score < 0 or score > 100:
            print("Please enter a score between 0 and 100.")
            return
        print(f"Grade: {get_grade(score)}")
    except ValueError:
        print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()

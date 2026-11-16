
def calculate_average(file_path: str) -> float | None:
    """Read numbers from a file and return their average."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            numbers = [
                float(line.strip())
                for line in file
                if line.strip()
            ]
            print(numbers)
        if not numbers:
            print("File is empty.")
            return None

        if len(numbers) == 1:
            print("File contains only one number.")

        return sum(numbers) / len(numbers)

    except FileNotFoundError:
        print(f"File not found: {file_path}")

    except ValueError:
        print("File contains non-numeric data.")

    return None


def main() -> None:
    """Ask for a file path and print its average."""
    file_path = input("Enter file path: ")

    average = calculate_average(file_path)

    if average is not None:
        print(f"Arithmetic mean: {average}")


if __name__ == "__main__":
    main()

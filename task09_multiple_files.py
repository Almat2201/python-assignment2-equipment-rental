# Task 9 - Process multiple files safely


def show_file_summary(filename):
    """Show the number of nonempty lines and words in a file."""
    try:
        with open(filename, encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"{filename}: file not found")
    else:
        line_count = 0
        for line in text.splitlines():
            if line.strip() != "":
                line_count += 1
        word_count = len(text.split())
        print(f"{filename}: {line_count} nonempty lines, about {word_count} words")


# The missing file is in the middle to show that the loop continues.
for filename in ["records.txt", "missing_rentals.txt", "rental_rules.txt"]:
    show_file_summary(filename)

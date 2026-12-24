# Task 7 - Handle invalid numeric input


def ask_days():
    """Ask for the rental duration; return None if the user enters q."""
    while True:
        answer = input("Rental duration in days (q to cancel): ").strip()
        if answer.lower() == "q":
            return None
        try:
            days = int(answer)
        except ValueError:
            print("Please enter a whole number, for example 5.")
            continue
        if days < 0:
            print("The duration cannot be negative.")
            continue
        return days


name = input("Customer name: ").strip()
category = input("Category (tools/cameras): ").strip()
status = input("Status (returned/overdue): ").strip()
value = ask_days()

if value is None:
    print("Cancelled. No record was added.")
else:
    code = input("Rental code: ").strip()

    with open("records.txt", encoding="utf-8") as file:
        old_text = file.read()

    with open("records.txt", "a", encoding="utf-8") as file:
        if old_text != "" and not old_text.endswith("\n"):
            file.write("\n")
        file.write(f"{name};{category};{status};{value};{code}\n")

    print("The record was added to records.txt.")

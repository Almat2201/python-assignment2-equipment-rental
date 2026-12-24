# Task 12 - Refactored equipment rental program

import json

FILENAME = "records.json"


def load_records(filename):
    """Load records from JSON; return an empty list if the file is missing."""
    try:
        with open(filename, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(filename, records):
    """Save the list of records to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def ask_days():
    """Ask for a valid rental duration; return None if the user enters q."""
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


def collect_record():
    """Ask for a new record; return a dictionary or None if cancelled."""
    name = input("Customer name (q to cancel): ").strip()
    if name.lower() == "q":
        return None
    category = input("Category (tools/cameras): ").strip()
    status = input("Status (returned/overdue): ").strip()
    value = ask_days()
    if value is None:
        return None
    code = input("Rental code: ").strip()
    return {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code,
    }


def calculate_summary(records):
    """Return summary information, or None for an empty list."""
    if not records:
        return None
    values = [record["value"] for record in records]
    return {
        "count": len(values),
        "total": sum(values),
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values),
    }


def show_summary(summary):
    """Display the summary, or a message if there are no records."""
    if summary is None:
        print("No records available")
        return
    print("Equipment rental summary")
    print("Number of records:", summary["count"])
    print("Total duration:", summary["total"], "days")
    print(f"Average duration: {summary['average']:.2f} days")
    print("Shortest rental:", summary["minimum"], "days")
    print("Longest rental:", summary["maximum"], "days")


def main():
    """Load records, let the user add one, save it and show a summary."""
    records = load_records(FILENAME)
    print("Loaded records:", len(records))

    new_record = collect_record()
    if new_record is None:
        print("Cancelled. No record was added.")
    else:
        records.append(new_record)
        save_records(FILENAME, records)
        print("The record was saved.")

    show_summary(calculate_summary(records))


if __name__ == "__main__":
    main()

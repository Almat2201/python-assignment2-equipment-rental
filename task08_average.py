# Task 8 - Handle division by zero

from task03_records_list import read_records


def calculate_average(total, count):
    """Return the average duration, or None if there are no records."""
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


records = read_records("records.txt")
total = sum(record["value"] for record in records)
print(f"{total} days, {len(records)} records:", calculate_average(total, len(records)))
print("0 days, 0 records:", calculate_average(0, 0))

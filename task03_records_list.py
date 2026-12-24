# Task 3 - Keep data after closing the file


def read_records(filename):
    """Read a text file and return a list of rental dictionaries."""
    with open(filename, encoding="utf-8") as file:
        lines = file.readlines()

    # The file is closed here, but the lines are still in the list.
    records = []
    for line in lines:
        line = line.strip()
        if line == "":
            continue
        name, category, status, value, code = line.split(";")
        records.append({
            "name": name,
            "category": category,
            "status": status,
            "value": int(value),
            "code": code,
        })
    return records


# This part does not run when another task imports read_records.
if __name__ == "__main__":
    records = read_records("records.txt")
    print(records)

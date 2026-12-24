# Task 5 - Write a summary file

from task03_records_list import read_records

records = read_records("records.txt")
values = [record["value"] for record in records]

# write() does not add a new line itself, so \n is added to every line.
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Topic: Equipment rental\n")
    file.write("Unit: days\n")
    file.write(f"Number of records: {len(values)}\n")
    file.write(f"Total duration: {sum(values)} days\n")
    file.write(f"Shortest rental: {min(values)} days\n")
    file.write(f"Longest rental: {max(values)} days\n")

with open("summary.txt", encoding="utf-8") as file:
    print(file.read().rstrip())

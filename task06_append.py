# Task 6 - Append a new record

name = input("Customer name: ").strip()
category = input("Category (tools/cameras): ").strip()
status = input("Status (returned/overdue): ").strip()
value = input("Rental duration in days: ").strip()
code = input("Rental code: ").strip()

# If the last line has no newline, add one so the new record
# does not stick to the previous record.
with open("records.txt", encoding="utf-8") as file:
    old_text = file.read()

with open("records.txt", "a", encoding="utf-8") as file:
    if old_text != "" and not old_text.endswith("\n"):
        file.write("\n")
    file.write(f"{name};{category};{status};{value};{code}\n")

# Mode "w" would erase all old records first,
# and only the new record would be left in the file.
print("\nRecords after appending:")
with open("records.txt", encoding="utf-8") as file:
    print(file.read().rstrip())

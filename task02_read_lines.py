# Task 2 - Read line by line

# This approach is useful for large files because only one line
# is kept in memory at a time instead of the whole file.
print("Numbered rental records")
with open("records.txt", encoding="utf-8") as file:
    number = 1
    for line in file:
        print(f"{number}. {line.rstrip()}")
        number += 1

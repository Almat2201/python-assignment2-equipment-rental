# Task 1 - Read the entire file

# "with" closes the file automatically when the block ends,
# even if an error happens while we are reading it.
with open("records.txt", encoding="utf-8") as file:
    contents = file.read()

print("Equipment rental records")
print(contents.rstrip())

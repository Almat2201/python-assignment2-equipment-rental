# Task 4 - Search the file contents

term = input("Enter a customer name, category or code: ").strip().lower()

if term == "":
    print("The search term cannot be empty.")
else:
    found = False
    with open("records.txt", encoding="utf-8") as file:
        for line in file:
            if term in line.lower():
                print(line.strip())
                found = True
    if not found:
        print("No matching records")

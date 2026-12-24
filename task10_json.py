# Task 10 - Save and restore JSON data

import json

from task03_records_list import read_records

records = read_records("records.txt")

# Variables disappear when the program stops, but a JSON file stays
# on the disk, so the data can be loaded again in the next run.
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4, ensure_ascii=False)

with open("records.json", encoding="utf-8") as file:
    restored = json.load(file)

print("Restored records:")
for record in restored:
    print(record)

total = sum(record["value"] for record in restored)
print("Number of restored records:", len(restored))
print("Total duration:", total, "days")

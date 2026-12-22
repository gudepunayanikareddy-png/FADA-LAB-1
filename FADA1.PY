import csv
import json
from pathlib import Path

DATA_DIR = Path.cwd()
CSV_FILE = DATA_DIR / "students.csv"
JSON_FILE = DATA_DIR / "supplementary.json"
OUTPUT_FILE = DATA_DIR / "combined_results.json"

with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Python", "Java", "DBMS"])
    writer.writerows([
        ["Nayanika", 95, 96, 92],
        ["Jesmitha", 80, 85, 80],
        ["Namritha", 70, 75, 72],
        ["Mamatha", 60, 65, 68]
    ])

with open(JSON_FILE, "w") as f:
    json.dump({"College": "Malla Reddy Vishwavidyapeeth"}, f)

def calculate_grade(total):
    if total >= 270:
        return "A"
    elif total >= 240:
        return "B"
    elif total >= 210:
        return "C"
    else:
        return "D"

results = []

with open(CSV_FILE, "r") as f:
    for row in csv.DictReader(f):
        total = int(row["Python"]) + int(row["Java"]) + int(row["DBMS"])
        results.append({
            "Name": row["Name"],
            "Total": total,
            "Grade": calculate_grade(total)
        })

with open(JSON_FILE, "r") as f:
    supplementary = json.load(f)

print("STUDENT MARKS REPORT - NAYANIKA")
print("-" * 40)

for student in results:
    print(student["Name"], "Total:", student["Total"],
          "Grade:", student["Grade"])

print("-" * 40)
print("Supplementary data loaded:", supplementary["College"])

with open(OUTPUT_FILE, "w") as f:
    json.dump({"Students": results, "College": supplementary}, f, indent=4)

print("Saved combined JSON file:", OUTPUT_FILE.name)
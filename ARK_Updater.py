import csv
from pathlib import Path

database_path = Path(__file__).resolve().parent / "ARK_Database.csv"
temp_path = database_path.with_suffix(".tmp")

def mark_as_tamed(creature_id):
    rows = []
    found = False
    with open(database_path, 'r', encoding="utf-8-sig") as f:
        reader = csv.reader(f, delimiter=";")
        for row in reader:
            if row[0] == creature_id:
                found = True
                if row[6] == "Tamed":
                    print(f"You've already tamed the {row[1]}, survivor!")
                    return

                row[6] = "Tamed"
                print(row)

            rows.append(row)
    if not found:
        print("I couldn't find that creature, survivor!")
        return
    with open(temp_path, 'w', encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerows(rows)

    temp_path.replace(database_path)
    print("Congratulations, survivor! I've updated my records!")
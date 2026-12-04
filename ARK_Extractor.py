import csv

with open('ARK_Master_Zoologist_APP/ARK_Database.csv', 'r', encoding="utf-8-sig") as f:
    reader = csv.reader(f, delimiter=";")
    for row in reader:
        if row[1] == "Carcharodontosaurus":
            print(row)


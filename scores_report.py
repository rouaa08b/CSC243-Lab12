# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 21:29:51 2026

@author: User
"""
names = []
scores = []
records = []

try:
    with open("scores.txt") as file:
        for line in file:
            line = line.strip()
            if line != "":
                fields = line.split(",")
                name = fields[0]
            try:
                score = int(fields[1])
                records.append([name, score])
            except ValueError:
                is_valid = False
                
except FileNotFoundError:
    print("File not found.")


for row in records:
    if row[0] == "Karim":
        print(row[1])

print(len(records))


updated = []
for row in records:
    if row[0] != "Nour":
        if row[0] == "Maya":
            row[1] = 88
        updated.append(row)
    


with open("scores.txt", "w") as file:
    for row in updated:
        file.write(row[0] + "," + str(row[1]) + "\n")


with open("pass.txt", "w") as file:
    for row in updated:
        if row[1] >= 60:
            file.write(row[0] + "\n")

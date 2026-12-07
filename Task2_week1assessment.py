import json
import csv

employees = []

with open("employees.csv","r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        employees.append(row)

print("Rows read:", len(employees))

with open("employees.json","w") as file:
    json.dump(employees,file,indent=4)

with open("employees.json","r")as file:
    data = json.load(file)
    #print(data)
    #print("---------------------------------------------------------------------------------------------")

high = []

for emp in employees:
    if int(emp["salary"])>50000:
        high.append(emp)

with open("high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())

    writer.writeheader()
    writer.writerows(high)

print("Rows read:", len(employees),"High earners:", len(high))
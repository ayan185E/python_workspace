import csv 

name = input("whats the name")
city = input("whats the city")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name","city"])
    writer.writerow({"name" : name, "city" : city})
students = [
    {"name": "ayan","city":"rwp","age":"15" },
    {"name": "ali","city":"isl","age":"14"},
    {"name": "shaheer","city":"lhr","age":None},
]

for student in students:
    print(student["name"],student["city"],student["age"],sep=",,,")
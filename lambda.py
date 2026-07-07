def top_n(students,n,key):
    return sorted(students, key=key)[:n]

students = [
    {"name": "bob", "grade": 5, "age": 18},
    {"name": "kate", "grade": 4, "age": 19},
    {"name": "steve", "grade": 3, "age": 20},
    {"name": "ann", "grade": 5, "age": 17},
    {"name": "pete", "grade": 4, "age": 18}
]

sort = sorted(students, key=lambda x: (-x["grade"], x["age"]))
print(sort)

top = top_n(students, 3, key=lambda x: -x["grade"])
print(top)
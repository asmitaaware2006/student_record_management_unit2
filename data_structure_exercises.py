"""
Python Collections Practice for Unit 2.
Run this file to see examples of strings, lists, tuples, sets, and dictionaries.
"""

print("===== 1. STRING METHODS =====")
title = "  the great gatsby  "
print("Original:", repr(title))
print("strip():", title.strip())
print("title():", title.strip().title())
print("upper():", title.upper())
print("lower():", title.lower())
print("replace():", title.replace("great", "wonderful"))
print("split():", "Python,Java,C".split(","))
print("join():", " - ".join(["Python", "Java", "C"]))
print("find():", "library".find("brar"))
print("count():", "banana".count("a"))
print("startswith():", "1984".startswith("19"))
print("endswith():", "student.pdf".endswith(".pdf"))

print("\n===== 2. LIST METHODS =====")
subjects = ["Python", "Maths", "Physics"]
subjects.append("English")
subjects.insert(0, "C Programming")
subjects.extend(["Chemistry"])
print("After append/insert/extend:", subjects)
print("count Python:", subjects.count("Python"))
print("index Maths:", subjects.index("Maths"))
subjects.remove("English")
removed = subjects.pop()
print("After remove/pop:", subjects, "| popped:", removed)
subjects.sort()
print("sort():", subjects)
subjects.reverse()
print("reverse():", subjects)
copy_subjects = subjects.copy()
copy_subjects.clear()
print("clear() on copied list:", copy_subjects)

print("\n===== 3. TUPLES =====")
student_identity = ("101", "REG2026", "15-08-2006")
roll, registration, dob = student_identity
print("Tuple:", student_identity)
print("Unpacked values:", roll, registration, dob)
print("count():", student_identity.count("101"))
print("index():", student_identity.index("REG2026"))
print("Tuples are immutable: their individual values cannot be changed.")

print("\n===== 4. SET OPERATIONS =====")
python_club = {"Asha", "Rahul", "Neha"}
coding_club = {"Rahul", "Amit"}
print("Union:", python_club | coding_club)
print("Intersection:", python_club & coding_club)
print("Difference:", python_club - coding_club)
categories = ["CSE", "AIML", "CSE", "IT"]
print("Duplicate removal:", set(categories))
python_club.add("Kiran")
python_club.discard("Asha")
print("After add/discard:", python_club)

print("\n===== 5. DICTIONARY METHODS =====")
student = {"roll": "101", "name": "Rahul", "department": "CSE"}
print("keys():", list(student.keys()))
print("values():", list(student.values()))
print("items():", list(student.items()))
print("get():", student.get("email", "Not provided"))
student.update({"department": "AIML"})
print("update():", student)
removed_value = student.pop("department")
print("pop():", removed_value, student)
student["year"] = 2
print("popitem():", student.popitem())
student.clear()
print("clear():", student)

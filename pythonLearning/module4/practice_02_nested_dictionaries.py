def main():
    students = {
        "student1": {"name": "Saam", "age": 22},
        "student2": {"name": "Maya", "age": 20},
    }

    students["student3"] = {"name": "arpita", "age": 24}
    print(students["student3"]["name"])
    students["student2"]["age"] = 30

    for key, value in students.items():
        print(f"{key}: {value['name']}, age {value['age']}")

    student = {
        "name": "saam",
        "subjects": ["phy", "math", "bio", "eng"],
    }
    student["subjects"].append("science")

    for subject in student["subjects"]:
        print(subject)


if __name__ == "__main__":
    main()
